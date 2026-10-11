"""Attempt a Bernstein sign certificate for one exact pi=lambda simplex.

Failure is recorded, never interpreted as a stationary point or impossibility.
Each invocation computes a single chart and has a 570-second alarm.
"""
from fractions import Fraction as F
from math import comb,factorial
from pathlib import Path
from time import monotonic
import argparse,gzip,json,signal
from symbolic_reduction import *
from piA_polytope import domain
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def substitute_affine(poly,vertices):
    forms=[]
    for axis in range(4):
        row=constant(vertices[0][axis])
        for j in range(4):row=plus(row,scaled(variable(j),vertices[j+1][axis]-vertices[0][axis]))
        forms.append(row)
    def horner(p,axis):
        if not p:return {}
        if axis==4:return {ZERO[:4]+(k[4],):v for k,v in p.items()}
        groups={}
        for k,v in p.items():groups.setdefault(k[axis],{})[k]=v
        out={}
        for power in range(max(groups),-1,-1):
            out=times(out,forms[axis])
            if power in groups:out=plus(out,horner(groups[power],axis+1))
        return out
    return horner(poly,0)


def binomial_axis(p,axis,degree,inverse=False):
    groups={}
    for k,v in p.items():
        other=k[:axis]+k[axis+1:];groups.setdefault(other,{})[k[axis]]=v
    out={}
    for other,values in groups.items():
        # Last coordinate is the already transformed lambda index.
        limit=degree-sum(other[:3])
        for i in range(limit+1):
            value=sum(v*comb(i,j)*((-1)**(i-j) if inverse else 1) for j,v in values.items() if j<=i)
            if value:out[other[:axis]+(i,)+other[axis:]]=value
    return out


def to_bernstein(poly,degree,lambda_degree=6):
    out={}
    for k,v in poly.items():
        j=k[4];size=sum(k[:4]);factor=F(__import__('functools').reduce(lambda a,b:a*factorial(b),k[:4],1)*factorial(degree-size),factorial(degree))
        for i in range(j,lambda_degree+1):
            key=k[:4]+(i,);out[key]=out.get(key,0)+v*F(comb(i,j),comb(lambda_degree,j))*factor
    out={k:v for k,v in out.items() if v}
    for axis in range(4):out=binomial_axis(out,axis,degree)
    return out


def from_bernstein(poly,degree,lambda_degree=6):
    out=dict(poly)
    for axis in range(4):out=binomial_axis(out,axis,degree,inverse=True)
    scaled_out={}
    for k,v in out.items():
        size=sum(k[:4]);factor=F(factorial(degree),factorial(degree-size)*__import__('functools').reduce(lambda a,b:a*factorial(b),k[:4],1));scaled_out[k]=v*factor
    groups={}
    for k,v in scaled_out.items():groups.setdefault(k[:4],{})[k[4]]=v
    out={}
    for k,values in groups.items():
        for j in range(lambda_degree+1):
            value=comb(lambda_degree,j)*sum(v*comb(j,i)*(-1)**(j-i) for i,v in values.items() if i<=j)
            if value:out[k+(j,)]=value
    return out


def prepare(s,triangle):
    start=monotonic();chart=domain(s,triangle)
    doc=inverse_reduction(cleared('1000','A<B',triangle,4,s));poly=doc['critical'];factors=0
    while True:
        q,rem=divide_linear(poly,2,3)
        if rem:break
        poly=q;factors+=1
    return {'domain':chart,'polynomial':poly,'removed_factor':factors,'reduction':doc,'preparation_seconds':monotonic()-start}


def chart_certificate(prepared,index,combine=False):
    start=monotonic();chart=prepared['domain'];indices=chart['simplices'][index];vertices=[chart['vertices'][i] for i in indices]
    poly=prepared['polynomial'];S=None
    if combine:
        if 'multiplier_polynomial' not in prepared:
            doc=prepared['reduction'];Dn,rem=divide_linear(doc['D'],2,3);assert not rem
            S=times(Dn,doc['d'][0],plus(doc['NU'],scaled(doc['NX'],-1)))
            for _ in range(prepared['removed_factor']-1):S,rem=divide_linear(S,2,3);assert not rem
            prepared['multiplier_polynomial']=S
        S=prepared['multiplier_polynomial']
    degree=max(sum(k[:4]) for p in [poly]+([S] if S else []) for k in p)
    lambda_degree=max(k[4] for p in [poly]+([S] if S else []) for k in p)
    transformed,power_scale=affine_integer(poly,vertices,degree);substitution_seconds=monotonic()-start
    coefficients,basis_scale=integer_to_bernstein(transformed,degree,lambda_degree)
    assert integer_from_bernstein(coefficients,degree,lambda_degree)==transformed,'integer Bernstein round trip failed'
    normalization=power_scale*basis_scale
    negative=[k for k,v in coefficients.items() if v<0]
    initial_negative_count=len(negative)
    multiplier=F(0);multiplier_interval=None;combination_attempt=None
    if combine and negative:
        transformed_S,power_scale_S=affine_integer(S,vertices,degree)
        coefficients_S,basis_scale_S=integer_to_bernstein(transformed_S,degree,lambda_degree)
        assert basis_scale_S==basis_scale
        assert integer_from_bernstein(coefficients_S,degree,lambda_degree)==transformed_S
        common_scale=__import__('math').lcm(power_scale,power_scale_S)
        coefficients=scaled(coefficients,common_scale//power_scale);transformed=scaled(transformed,common_scale//power_scale)
        coefficients_S=scaled(coefficients_S,common_scale//power_scale_S);transformed_S=scaled(transformed_S,common_scale//power_scale_S)
        normalization=common_scale*basis_scale
        lo,hi=F(0),None;impossible=[]
        for key in set(coefficients)|set(coefficients_S):
            a,b=coefficients.get(key,F(0)),coefficients_S.get(key,F(0))
            if b>0:lo=max(lo,F(-a,b))
            elif b<0:hi=min(hi,F(-a,b)) if hi is not None else F(-a,b)
            elif a<0:impossible.append(key)
        multiplier_interval=[lo,hi];combination_attempt={'zero_slope_negative_count':len(impossible),'interval_nonempty':not impossible and (hi is None or lo<=hi)}
        if combination_attempt['interval_nonempty']:
            multiplier=(lo+hi)/2 if hi is not None else lo+1
            transformed=plus(scaled(transformed,multiplier.denominator),scaled(transformed_S,multiplier.numerator))
            coefficients=plus(scaled(coefficients,multiplier.denominator),scaled(coefficients_S,multiplier.numerator))
            normalization*=multiplier.denominator
            assert integer_from_bernstein(coefficients,degree,lambda_degree)==transformed
            negative=[k for k,v in coefficients.items() if v<0]
    finite_vertices=[i for i,v in enumerate(vertices) if v[2]+v[3]>0];strict_vertices=[]
    for i in finite_vertices:
        key=[0]*4
        if i:key[i-1]=degree
        if any(coefficients.get(tuple(key)+(j,),0)>0 for j in range(lambda_degree+1)):strict_vertices.append(i)
    summary={'status':'NONNEGATIVE_CHART_PENDING_INDEPENDENT_REVIEW' if not negative else 'NEGATIVE_BERNSTEIN_COEFFICIENTS_NO_SIGN_CERTIFICATE',
             's':chart['s'],'triangle':chart['triangle'],'simplex':index,'vertices':vertices,'vertex_indices':indices,'removed_factor_p_plus_q':prepared['removed_factor'],
             'parameter_degree':degree,'lambda_degree':lambda_degree,'power_terms':len(transformed),'basis_count':comb(degree+4,4)*(lambda_degree+1),
             'positive_count':sum(v>0 for v in coefficients.values()),'negative_count':len(negative),'initial_negative_count':initial_negative_count,'zero_count':comb(degree+4,4)*(lambda_degree+1)-len(coefficients),
             'finite_vertices':finite_vertices,'strict_vertices':strict_vertices,'strict_all_finite_vertices':finite_vertices==strict_vertices,
             'multiplier_kappa':multiplier,'multiplier_interval':multiplier_interval,'combination_attempt':combination_attempt,
             'negative_examples':[(list(k),str(F(coefficients[k],normalization))) for k in sorted(negative)[:12]],'substitution_seconds':substitution_seconds,'elapsed_seconds':monotonic()-start}
    return summary,{k:F(v,normalization) for k,v in coefficients.items()}


def main():
    signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('--s',type=int,choices=[-1,1],default=-1);parser.add_argument('--triangle',choices=['low','high'],default='high');parser.add_argument('--simplex',type=int,default=0);parser.add_argument('--output',type=Path);parser.add_argument('--combine',action='store_true');args=parser.parse_args();start=monotonic()
    prepared=prepare(args.s,args.triangle);summary,coefficients=chart_certificate(prepared,args.simplex,args.combine);summary['preparation_seconds']=prepared['preparation_seconds'];summary['total_seconds']=monotonic()-start
    path=args.output or Path(__file__).with_name('piA_attempt_s'+str(args.s)+'_'+args.triangle+'_'+str(args.simplex)+'.json')
    path.write_text(json.dumps(summary,default=str,indent=2,sort_keys=True)+'\n')
    raw=json.dumps({'summary':summary,'coefficients':[(list(k),str(v)) for k,v in sorted(coefficients.items())]},default=str,separators=(',',':'),sort_keys=True).encode();path.with_suffix('.json.gz').write_bytes(gzip.compress(raw,mtime=0))
    print(json.dumps({k:v for k,v in summary.items() if k not in ['vertices','negative_examples']},default=str,indent=2))


if __name__=='__main__':main()
