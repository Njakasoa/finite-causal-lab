"""Continuous interval Bernstein test for the physical gap NU-NX.

Every coefficient identity is inverted exactly. Domains are the frozen
necessary line-margin relaxations; independent coverage remains required.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,json,signal,time
from line_symbolic import full_model,plus,scaled
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def interval_lambda(poly,lower,upper):
    out={}
    for key,value in poly.items():
        degree=key[4]
        for j in range(degree+1):
            k=key[:4]+(j,)
            out[k]=out.get(k,F(0))+value*comb(degree,j)*lower**(degree-j)*(upper-lower)**j
    return {k:v for k,v in out.items() if v}


def zero_faces(bern,degree,vertices,endpoint=False):
    """All maximal simplex faces on which a nonnegative gap vanishes.

    Interior Z uses every strip index; Z=0 uses only strip index zero.
    A face is physically impossible if p,q,2p-q or2q-p is identically0.
    """
    supports=[]
    for key,value in bern.items():
        if not value or endpoint and key[4]:continue
        exponents=(degree-sum(key[:4]),)+key[:4]
        supports.append(sum(1<<i for i,v in enumerate(exponents) if v))
    zeros=[mask for mask in range(1,32) if not any(support&mask==support for support in supports)]
    maximal=[mask for mask in zeros if not any(mask!=other and mask&other==mask for other in zeros)]
    rows=[]
    for mask in maximal:
        ids=[i for i in range(5) if mask>>i&1];selected=[vertices[i] for i in ids]
        vanishes=[]
        for name,row in [('p',(0,0,1,0)),('q',(0,0,0,1)),('2p-q',(0,0,2,-1)),('2q-p',(0,0,-1,2))]:
            if all(sum(F(a)*v for a,v in zip(row,vertex))==0 for vertex in selected):vanishes.append(name)
        rows.append({'vertices':ids,'excluded_by_strict_size_or_ratio':vanishes,'barycenter':[sum(v[j] for v in selected)/len(ids) for j in range(4)]})
    return rows


def chart(poly,vertices,lower,upper):
    p=interval_lambda(poly,lower,upper)
    degree=max(sum(k[:4]) for k in p);ldegree=max(k[4] for k in p)
    power,a=affine_integer(p,vertices,degree);bern,b=integer_to_bernstein(power,degree,ldegree)
    assert integer_from_bernstein(bern,degree,ldegree)==power
    neg=[(k,v) for k,v in sorted(bern.items()) if v<0]
    finite=[];strict=[]
    for i,vertex in enumerate(vertices):
        if vertex[2]+vertex[3]>0:
            finite.append(i);key=[0]*4
            if i:key[i-1]=degree
            if all(bern.get(tuple(key)+(j,),0)>0 for j in range(ldegree+1)):strict.append(i)
    faces=zero_faces(bern,degree,vertices) if not neg else []
    endpoints=zero_faces(bern,degree,vertices,endpoint=True) if not neg else []
    return {'status':'STRICT_POSITIVE_GAP_CHART_PENDING_REVIEW' if not neg and finite==strict else 'NONNEGATIVE_GAP_STRICTNESS_UNRESOLVED' if not neg else 'NEGATIVE_COEFFICIENT_NO_GAP_CERTIFICATE',
            'parameter_degree':degree,'lambda_degree':ldegree,'basis_count':comb(degree+4,4)*(ldegree+1),'positive_count':sum(v>0 for v in bern.values()),'negative_count':len(neg),'negative_examples':neg[:5],'positive_scale':[a,b],
            'finite_vertices':finite,'strict_vertices':strict,'interior_zero_faces':faces,'lower_endpoint_zero_faces':endpoints,
            'strict_for_positive_sizes_and_strict_ratio':not neg and all(row['excluded_by_strict_size_or_ratio'] for row in faces+endpoints)}


def main():
    signal.alarm(570);p=argparse.ArgumentParser();p.add_argument('--all',action='store_true');p.add_argument('--p10-gt',action='store_true');p.add_argument('--lower',default='1/2');p.add_argument('--upper',default='1');p.add_argument('--s',type=int,default=-1);p.add_argument('--triangle',default='low');p.add_argument('--ordering',default='A>B');p.add_argument('--event',default='p10');args=p.parse_args();start=time.monotonic()
    root=Path(__file__).resolve().parents[2];domains=json.loads((root/'experiments/round39/line_domains.json').read_text())['domains']
    chosen=[d for d in domains if d['ordering']=='A>B' and d['event']=='p10'] if args.p10_gt else domains if args.all else [d for d in domains if all(d[k]==getattr(args,k) for k in ('s','triangle','ordering','event'))]
    rows=[];lo,hi=F(args.lower),F(args.upper);assert 0<=lo<hi<=1
    for domain in chosen:
        if domain['status']!='CLOSED_RELAXATION':
            rows.append({'domain':{k:domain[k] for k in ('s','triangle','ordering','event')},'status':domain['status']});continue
        doc=full_model(domain['s'],domain['triangle'],domain['ordering'],domain['event']);gap=plus(doc['NU'],scaled(doc['NX'],-1));charts=[]
        for i,indices in enumerate(domain['simplices']):
            vertices=[tuple(map(F,domain['vertices'][j])) for j in indices]
            if len(vertices)!=5:charts.append({'simplex':i,'status':'LOWER_DIMENSION_UNHANDLED'});continue
            result=chart(gap,vertices,lo,hi);result.update(simplex=i);charts.append(result)
        row={'s':domain['s'],'triangle':domain['triangle'],'ordering':domain['ordering'],'event':domain['event'],'charts':charts,'strict_chart_count':sum(c['status']=='STRICT_POSITIVE_GAP_CHART_PENDING_REVIEW' for c in charts),'chart_count':len(charts)}
        rows.append(row)
    result={'scope':'continuous gap certificate candidates, not stationary scans; pending independent domain/sign reconstruction','lambda_interval':[lo,hi],'domains':rows,'elapsed_seconds':time.monotonic()-start}
    path=Path(__file__).with_name('gap_tail_'+str(lo).replace('/','_')+'_'+str(hi).replace('/','_')+('_p10_gt_faces' if args.p10_gt else '_all_faces' if args.all else '_'+str(args.s)+'_'+args.triangle+'_'+args.event+'_faces')+'.json')
    path.write_text(json.dumps(result,default=str,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'scope':result['scope'],'lambda_interval':[lo,hi],'domains':[{k:v for k,v in row.items() if k!='charts'} for row in rows],'elapsed_seconds':result['elapsed_seconds']},default=str,sort_keys=True))

if __name__=='__main__':main()
