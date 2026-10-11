"""Exact finite exclusion on the archived 120 profiles; no uniform claim.

Bernstein subdivision proves either a nonzero critical polynomial or
D>0 and NU>NX, which violates the strict contrast order U<X. All feasible
cards additionally have D>0 on (0,1), so singular stationary cases cannot
be lost in this finite check. No numeric roots are used for certification.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse, hashlib, json, signal, time
from experiments.round52_cube.model import parameters, matrix, reduction
HERE = Path(__file__).resolve().parent


def bernstein(poly, lo=F(0), hi=F(1)):
    n = len(poly)-1
    power = [sum(poly[j]*comb(j,k)*lo**(j-k)*(hi-lo)**k
                 for j in range(k,n+1)) for k in range(n+1)]
    return [sum(power[j]*F(comb(k,j),comb(n,j))
                for j in range(k+1)) for k in range(n+1)]


def strict_sign(coefficients):
    # Every Bernstein basis function is strictly positive in the open interval.
    if all(x>=0 for x in coefficients) and any(x>0 for x in coefficients): return 1
    if all(x<=0 for x in coefficients) and any(x<0 for x in coefficients): return -1
    return 0


def mass_interval(base, shifted, layer):
    lower, upper = None, None
    for c,t in zip(base,shifted):
        if c['layer'] != layer: continue
        a, b = c['weight'], t['weight']-c['weight']
        if b>0: lower = max(lower,-a/b) if lower is not None else -a/b
        elif b<0: upper = min(upper,-a/b) if upper is not None else -a/b
        elif a<0: return None
    assert lower is not None and upper is not None
    return [lower,upper] if lower<=upper else None


def difference(left,right):
    n=max(len(left),len(right))
    return [(left[i] if i<len(left) else F(0))-(right[i] if i<len(right) else F(0)) for i in range(n)]


def exclude(doc,lo=F(0),hi=F(1),depth=0):
    c = bernstein(doc['critical'],lo,hi)
    if strict_sign(c): return [{'interval':[lo,hi],'reason':'critical_nonzero','coefficients':c}]
    d = bernstein(doc['D'],lo,hi)
    order = bernstein(difference(doc['NU'],doc['NX']),lo,hi)
    if strict_sign(d)==1 and strict_sign(order)==1:
        return [{'interval':[lo,hi],'reason':'U_greater_than_X','D':d,'NU_minus_NX':order}]
    assert depth<16, ('unresolved',lo,hi)
    mid=(lo+hi)/2
    # Open-interval Bernstein reasoning omits division points. Check them explicitly.
    values={key:sum(v*mid**i for i,v in enumerate(doc[key])) for key in ('critical','D','NX','NU')}
    assert values['critical'] != 0 or (values['D']>0 and values['NU']>values['NX'])
    return exclude(doc,lo,mid,depth+1)+[{'point':mid,'reason':'exact_split_point','values':values}]+exclude(doc,mid,hi,depth+1)


def main():
    signal.alarm(540)
    start=time.monotonic()
    source=HERE/'projected.json'; archived=json.loads(source.read_text())
    keys={(tuple(row['parameters']),row['index']) for row in archived['records']}
    profiles={key for key,index in keys}
    assert len(profiles)==120 and keys=={(key,index) for key in profiles for index in (78,79,218,219)}
    for row in archived['records']:
        l,r,a,b,s=row['parameters'];m=l+r;h=3*r-m;q=row['q']
        assert 0<h<m and min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)>0
        aq=(m-h)*q-r;f=F(2*aq,3*l)%1;g=F(aq,3*r)%1
        J=3*r*g;e=int(J%3);bb=int(J//3);aa=int(l*f+r*g)-bb
        assert e in (1,2)
        assert (a,b,s)==((aa,bb,1) if e==1 else (aa-1,bb+1,-1))
    feasible=[]; infeasible=0
    for row in archived['records']:
        pars=parameters(*row['parameters']); index=row['index']
        base=matrix(pars,index)[2]
        theta=mass_interval(base,matrix(pars,index,theta=F(1))[2],1)
        phi=mass_interval(base,matrix(pars,index,phi=F(1))[2],2)
        if theta is None or phi is None:
            infeasible+=1; continue
        doc=reduction(pars,index)
        d=bernstein(doc['D'])
        assert strict_sign(d)==1, ('singular_case_not_closed',row['parameters'],index)
        leaves=exclude(doc)
        feasible.append({'parameters':row['parameters'],'index':index,'theta_interval':theta,
                         'phi_interval':phi,'D_coefficients':d,'cover':leaves})
    assert len(archived['records'])==480 and len(feasible)==30 and infeasible==450
    output={'status':'PASS_EXACT_FINITE_ONLY','profiles':120,'cards':480,
            'margin_infeasible':infeasible,'regular_cards_excluded':len(feasible),
            'claim':'Only the archived finite profiles and four strict pure-cube cards; no uniform exclusion.',
            'source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),
            'cases':feasible,'elapsed_seconds':time.monotonic()-start}
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'finite_verification.json');args=parser.parse_args()
    args.output.write_text(json.dumps(output,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in output.items() if k!='cases'}))

if __name__=='__main__':main()
