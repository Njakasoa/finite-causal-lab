"""Replay the exact failure of the auxiliary sign U>=X on one phase.

This also checks that the phase critical polynomial has no zero in[0,1].
The witness is therefore explicitly NOT a full stationary IG saddle.
"""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json,sys,signal
from reference_reduction import reduction,p
from reference_roots import price_bounds

def verify(doc):
    assert doc['status']=='FALSIFIED_PRELIMINARY_GAP_SIGN';w=doc['failure'];pars=tuple(w['parameters']);l,r,a,b,s=pars
    assert pars==(3,4,1,3,-1) and min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)>0
    words=[tuple(x) for x in w['words']];weights=list(map(F,w['soft_weights']));assert len(words)==len(weights)==6 and min(weights)>0
    margins=[F(0)]*6
    for word,mass in zip(words,weights):
        high=sum(i in (2,3) for i in word);assert len(word)==3 and high in (1,2)
        if high==1:
            I=sum(i==3 for i in word);J=sum(i==1 for i in word);K=sum(i==7 for i in word);col=[1,0,I,J,K,0]
        else:
            n=sum(i==3 for i in word);L=sum(i==5 for i in word);col=[0,1,n,0,0,L]
        margins=[x+mass*y for x,y in zip(margins,col)]
    assert margins==[F(2),F(1),F(4*b,r),F(2*a,l),F(2*(b+s),r),F(a-s,l)]
    red=reduction(pars,words,weights);lam=F(w['lambda_value']);D=p.evaluate(red['D'],lam);NX=p.evaluate(red['X_numerator'],lam);NU=p.evaluate(red['U_numerator'],lam)
    assert D>0 and 0<NU<NX and 0<lam<1
    assert NX/D==F(w['x_value']) and NU/NX==F(w['nu_value']) and (NU-NX)/D==F(w['gap_value'])
    gap=p.add(red['U_numerator'],p.scale(red['X_numerator'],-1));assert gap==list(map(F,w['gap_polynomial']))
    price=price_bounds(words,lam,NU/NX);assert price==tuple(map(F,w['price_bounds'])) and price[0]<=price[1]
    critical=red['critical'];n=len(critical)-1;bern=[sum(c*F(comb(i,j),comb(n,j)) for j,c in enumerate(critical) if j<=i) for i in range(n+1)]
    assert min(bern)>0
    return {'status':'PASS','parameters':pars,'lambda':lam,'nu':NU/NX,'X':NX/D,'U_minus_X':(NU-NX)/D,'soft_masses_strictly_positive':True,'phase_price_interval':price,'critical_bernstein_degree':n,'critical_coefficients_all_strictly_positive':True,'scope':'auxiliary gap-sign counterexample only; complete lambda stationarity is impossible on this phase'}
if __name__=='__main__':
    signal.alarm(60);result=verify(json.loads(Path(sys.argv[1]).read_text()));Path(sys.argv[2]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n');print(json.dumps(result,default=str,indent=2))
