"""Exact bivariate Bernstein diagnostic of a necessary-condition combination.

A negative coefficient is not a negative polynomial value; either result
is bounded to the explicitly listed integer profiles and soft phases.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from stationarity import parameters,reduction
from analyze_profiles import hard_possible,soft_possible

def plus(*ps):
    out={}
    for p in ps:
        for k,v in p.items():out[k]=out.get(k,F(0))+v
    return {k:v for k,v in out.items() if v}
def scale(p,c):return {k:v*c for k,v in p.items() if v*c}
def times(*ps):
    out={(0,0):F(1)}
    for p in ps:
        tmp={}
        for (i,j),v in out.items():
            for (k,l),w in p.items():tmp[(i+k,j+l)]=tmp.get((i+k,j+l),F(0))+v*w
        out={k:v for k,v in tmp.items() if v}
    return out
def diff(p,axis):
    out={}
    for k,v in p.items():
        if k[axis]:q=list(k);q[axis]-=1;out[tuple(q)]=v*k[axis]
    return out
def embed(p):return {(i,0):v for i,v in enumerate(p) if v}
def bernstein(p):
    n=max(k[0] for k in p);m=max(k[1] for k in p)
    out={(i,j):sum(v*F(comb(i,k),comb(n,k))*F(comb(j,l),comb(m,l)) for (k,l),v in p.items() if k<=i and l<=j) for i in range(n+1) for j in range(m+1)}
    return (n,m),out
def evaluate(p,x,y):return sum(v*x**i*y**j for (i,j),v in p.items())

def diagnostic(pars,doc):
    K,d=doc['K'],doc['d'];L={(1,0):F(1)};V={(0,1):F(1)};one={(0,0):F(1)};omL=plus(one,scale(L,-1));omV=plus(one,scale(V,-1))
    A=plus(embed(K[0][0]),scale(times(V,embed(K[0][1])),2),times(V,V,embed(K[1][1])))
    B=plus(embed(d[0]),times(V,embed(d[1])))
    C=[plus(scale(times(diff(B,j),A),2),scale(times(B,diff(A,j)),-1)) for j in range(2)]
    l,r=pars[:2];D=plus(L,V,scale(omL,F(2*l-r,3*l)))
    Q=plus(scale(times(D,B),2),scale(A,-1))
    J=plus(times(L,C[0]),times(V,C[1]),scale(times(B,omL,omV,Q),-2))
    k=F(l+r,3*l);nu_lower={(0,0):k,(1,0):-k,(0,1):1-k,(1,1):k}
    restricted={}
    for (i,j),value in J.items():
        term={(i,0):value}
        for _ in range(j):term=times(term,nu_lower)
        restricted=plus(restricted,term)
    restricted_degree,restricted_coeff=bernstein(restricted)
    degree,coeff=bernstein(J);negative=[(k,v) for k,v in coeff.items() if v<0]
    samples=[]
    for x in (F(1,8),F(3,8),F(5,8),F(7,8)):
        for y in (F(1,8),F(3,8),F(5,8),F(7,8)):
            value=evaluate(J,x,y)
            if value<=0:samples.append({'lambda':x,'nu':y,'J':value,'note':'no phase/physical/stationary admissibility inferred'})
    return {'parameters':pars,'phase':doc['phase'],'ordering':doc['ordering'],'triangle':doc['triangle'],'degree':degree,'ST_lower_domain_degree':restricted_degree,'ST_lower_domain_negative_count':sum(v<0 for v in restricted_coeff.values()),'bernstein_negative_count':len(negative),'bernstein_positive_count':sum(v>0 for v in coeff.values()),'negative_examples':negative[:3],'nonpositive_samples':samples[:3]}
def main():
    rows=[]
    for pars in ((3,4,1,3,-1),(10,9,1,7,-1),(15,25,2,23,1),(1000,1000,2,999,-1)):
        par=parameters(*pars);tri='low' if par['alpha']+par['rho_s']<=1 else 'high'
        for order in ('A<B','A>B'):
            for phase in range(0,13):
                doc=reduction(par,'1000',order,tri,phase)
                if not hard_possible(par,'1000') or not soft_possible(doc['soft']):continue
                rows.append(diagnostic(pars,doc))
    result={'scope':'finite exact bivariate diagnostic; neither universal exclusion nor global saddle','rows':rows};Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps({'phases':len(rows),'nonnegative_bernstein_phases':sum(not r['bernstein_negative_count'] for r in rows),'ST_lower_nonnegative_phases':sum(not r['ST_lower_domain_negative_count'] for r in rows),'phases_with_nonpositive_square_samples':sum(bool(r['nonpositive_samples']) for r in rows)},indent=2))
if __name__=='__main__':signal.alarm(470);main()
