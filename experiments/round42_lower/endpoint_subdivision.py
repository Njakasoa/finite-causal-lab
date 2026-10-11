"""Targeted exact midpoint subdivisions of the terminal polynomial only.

Coverage is fixed by binary edge bisection: each parent simplex is the
union of its two children. This is a continuous certificate attempt,
not a scan of kernels or integer profiles. All failures are preserved.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb
from pathlib import Path
import argparse, json, signal, sys, time
from endpoint_inspect import ROOT, endpoint, affine_divide

sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from certificate_tools import strip_positive_size, digest, polynomial_digest
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from polynomial_exact import evaluate


@lru_cache(None)
def compositions(n,count):
    if count==1:return ((n,),)
    return tuple((i,)+tail for i in range(n+1) for tail in compositions(n-i,count-1))


def key(beta):return tuple(beta[1:])+(0,)


def split_coefficients(coefficients,n,a,b):
    others=[i for i in range(5) if i not in (a,b)];groups={}
    for beta in compositions(n,5):
        other=tuple(beta[i] for i in others)
        if other not in groups:groups[other]=[0]*(n-sum(other)+1)
        groups[other][beta[b]]=coefficients.get(key(beta),0)
    left={};right={}
    for other,values in groups.items():
        if not any(values):continue
        m=len(values)-1
        for i in range(m+1):
            beta=[0]*5
            for j,v in zip(others,other):beta[j]=v
            beta[a]=m-i;beta[b]=i;k=key(beta)
            l=sum(comb(i,j)*values[j] for j in range(i+1))*(1<<(n-i))
            r=sum(comb(m-i,j-i)*values[j] for j in range(i,m+1))*(1<<(n-m+i))
            if l:left[k]=l
            if r:right[k]=r
    return left,right


def negative_vertex(coefficients,n):
    for i in range(5):
        beta=[0]*5;beta[i]=n
        if coefficients.get(key(beta),0)<0:return i
    return None


def solve(coefficients,n,vertices,poly,original,max_depth,max_nodes,state,depth=0):
    state['nodes']+=1
    neg=[(k,v) for k,v in coefficients.items() if v<0]
    data={'depth':depth,'coefficient_digest':digest([(list(k),v) for k,v in sorted(coefficients.items())]),
          'negative_count':len(neg)}
    if not neg:
        data['status']='NONNEGATIVE_LEAF';state['leaves']+=1;return data
    vi=negative_vertex(coefficients,n)
    if vi is not None:
        point=tuple(vertices[vi])+(F(1),)
        data.update(status='NEGATIVE_RESIDUAL_VERTEX',vertex=vi,point=list(map(str,point)),
                    residual_value=str(evaluate(poly,point)),original_endpoint_value=str(evaluate(original,point)))
        state['negative_vertices'].append(data.copy());return data
    if depth>=max_depth or state['nodes']>=max_nodes:
        data.update(status='RESOURCE_BOUND_UNRESOLVED',negative_examples=[(list(k),v) for k,v in neg[:4]])
        state['unresolved']+=1;return data
    worst=min(neg,key=lambda row:row[1])[0];beta=(n-sum(worst[:4]),)+worst[:4]
    support=[i for i,v in enumerate(beta) if v]
    a,b=max(((a,b) for a in support for b in support if a<b),
            key=lambda pair:beta[pair[0]]*beta[pair[1]]*sum((x-y)**2 for x,y in zip(vertices[pair[0]],vertices[pair[1]])))
    left,right=split_coefficients(coefficients,n,a,b)
    middle=tuple((x+y)/2 for x,y in zip(vertices[a],vertices[b]))
    vl=list(vertices);vr=list(vertices);vl[b]=middle;vr[a]=middle
    data.update(status='BISECTED',edge=[a,b],positive_scale_multiplier=1<<n,
                left=solve(left,n,vl,poly,original,max_depth,max_nodes,state,depth+1),
                right=solve(right,n,vr,poly,original,max_depth,max_nodes,state,depth+1))
    return data


def main():
    signal.alarm(530);p=argparse.ArgumentParser();p.add_argument('--event',choices=('zero','p00'),required=True)
    p.add_argument('--max-depth',type=int,default=8);p.add_argument('--max-nodes',type=int,default=128)
    p.add_argument('--limit',type=int);args=p.parse_args();start=time.monotonic();records=[]
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    path=Path(__file__).with_name('endpoint_subdivision_'+args.event+'.json')
    for domain in domains:
        if domain['event']!=args.event:continue
        s=domain['s'];model=full_model(s,'low','A<B',args.event)
        poly,removed=strip_positive_size(model['critical']);original=endpoint(poly);work=original;factors=[]
        if args.event=='zero':
            row=(1,-1,0,s,0)
            for _ in range(2):
                work,remainder=affine_divide(work,row);assert not remainder
            factors=[{'row':list(row),'power':2}]
        n=max(sum(k[:4]) for k in work);charts=[]
        for i,indices in enumerate(domain['simplices']):
            if args.limit is not None and i>=args.limit:break
            vertices=[tuple(map(F,domain['vertices'][j])) for j in indices]
            power,a=affine_integer(work,vertices,n);bern,b=integer_to_bernstein(power,n,0)
            assert integer_from_bernstein(bern,n,0)==power
            state={'nodes':0,'leaves':0,'unresolved':0,'negative_vertices':[]}
            tree=solve(bern,n,vertices,work,original,args.max_depth,args.max_nodes,state)
            record={'simplex':i,'vertex_indices':indices,'positive_scale':[a,b],'parameter_degree':n,
                    'status':'NONNEGATIVE_ENDPOINT_CERTIFICATE_PENDING_CHECK' if not state['unresolved'] and not state['negative_vertices'] else 'ENDPOINT_SIGN_NOT_CERTIFIED',
                    **state,'tree':tree}
            charts.append(record)
            print(json.dumps({k:v for k,v in record.items() if k!='tree'},sort_keys=True),flush=True)
            result={'scope':'terminal-only exact binary simplex partition; no stationary or CP witness inferred',
                    'parameters':vars(args),'records':records+[{'s':s,'event':args.event,'source_removed_size_factors':removed,
                    'endpoint_digest':polynomial_digest(original),'residual_digest':polynomial_digest(work),'factors':factors,'charts':charts}],
                    'elapsed_seconds':time.monotonic()-start}
            path.write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
        records.append(result['records'][-1])


if __name__=='__main__':main()
