"""Finite exact search for nonnegative-multiplier sign certificates.

H=Pcrit+kappa D d0 (NU-NX). If H>0, D>0,d0>0 and NU<NX,
then Pcrit=0 is impossible. This is a finite-profile diagnostic only.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from stationarity import *
from analyze_profiles import hard_possible,soft_possible

def affine(p,a,b):
    out=[F(0)]*len(p)
    for j,c in enumerate(p):
        for i in range(j+1):out[i]+=c*comb(j,i)*a**(j-i)*(b-a)**i
    return trim(out)
def bern(p,n):return [sum(c*F(comb(i,j),comb(n,j)) for j,c in enumerate(p) if j<=i) for i in range(n+1)]
def interval(P,S,a,b):
    n=max(len(P),len(S))-1;pc=bern(affine(P,a,b),n);sc=bern(affine(S,a,b),n);lo=F(0);hi=None
    for c,s in zip(pc,sc):
        if s>0:lo=max(lo,-c/s)
        elif s<0:hi=min(hi,-c/s) if hi is not None else -c/s
        elif c<0:return None
    if hi is not None and lo>hi:return None
    k=lo if hi==lo else lo+1 if hi is None else (lo+hi)/2
    coeff=[c+k*s for c,s in zip(pc,sc)];assert k>=0 and min(coeff)>=0
    if not any(coeff):return None
    return {'interval':[a,b],'kappa':k,'degree':n,'positive_count':sum(c>0 for c in coeff),'zero_count':sum(c==0 for c in coeff),'minimum':min(coeff)}
def certify(P,S,a=F(0),b=F(1),depth=0):
    proof=interval(P,S,a,b)
    if proof:return [proof],[]
    if depth==8:return [],[[a,b]]
    mid=(a+b)/2;l,lf=certify(P,S,a,mid,depth+1);r,rf=certify(P,S,mid,b,depth+1)
    return l+r,lf+rf

def main():
    profiles=((3,4,1,3,-1),(10,9,1,7,-1),(15,25,2,23,1),(1000,1000,2,999,-1));rows=[]
    for pars in profiles:
        par=parameters(*pars);tri='low' if par['alpha']+par['rho_s']<=1 else 'high'
        for order in ('A<B','A>B'):
            for phase in range(0,13):
                doc=reduction(par,'1000',order,tri,phase)
                if not hard_possible(par,'1000') or not soft_possible(doc['soft']):continue
                assert min(bern(doc['d'][0],len(doc['d'][0])-1))>0,'d0 sign is not certified'
                S=mul(doc['D'],doc['d'][0],add(doc['NU'],scale(doc['NX'],-1)));proof,failed=certify(doc['critical'],S)
                # Endpoints of dyadic subintervals lie inside (0,1); check
                # strict H at every internal shared endpoint as well.
                boundary_failures=[]
                for chart in proof:
                    a,b=chart['interval'];H=add(doc['critical'],scale(S,chart['kappa']))
                    for x in (a,b):
                        if 0<x<1 and evaluate(H,x)<=0:boundary_failures.append(x)
                rows.append({'parameters':pars,'ordering':order,'triangle':tri,'phase':phase,'event':doc['soft']['events'][phase//2] if phase%2==0 else 'open','charts':proof,'unresolved_intervals':failed,'internal_boundary_failures':boundary_failures})
    result={'scope':'finite exact necessary-condition certificates only; no universal parameter exclusion','phase_count':len(rows),'covered_phases':sum(not r['unresolved_intervals'] and not r['internal_boundary_failures'] for r in rows),'rows':rows};Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='rows'},indent=2))
if __name__=='__main__':signal.alarm(470);main()
