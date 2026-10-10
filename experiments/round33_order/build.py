"""One analytically selected canonical counterexample, full rational KKT.

The candidate comes from a rank-two inversion on y=0.  Acceptance still
requires full transport duality and all eight stationarity equations.
"""
from pathlib import Path
from fractions import Fraction as F
import json
import signal
import sys
import time

ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
from experiments.round29_canonical.explore import build as canonical
from experiments.round21_escape.search import instance
from experiments.round29_canonical.build import solve_certificate,finish


def candidate(doc):
    m=doc['m']; r=doc['r']; l=m-r; hig=3*r-m
    fL=-doc['delta'][0]; fH=-doc['delta'][2]
    aL=doc['groups'][0][2][1][0]; aH=doc['groups'][0][2][3][0]
    bL=doc['groups'][1][2][1][0]; bH=doc['groups'][1][2][3][0]
    s=bH-aH; K=aL+aH; lam=3-F(hig*(m-hig),3*r*l)
    P=1-F(3*K,2*m)
    S=1-lam*(r*fL+l*fH)/(2*m)
    Q=lam*s/(6*r*l)
    determinant=P*S-Q*s
    delta_f=fH-fL
    rhsA=s*delta_f/2
    rhsB=F(3*r*l,2)*delta_f*(1-fL-fH)
    A=(rhsA*S-Q*rhsB)/determinant
    B=(P*rhsB-s*rhsA)/determinant
    invU=[F(1,4),F(1,4),F(-1,2),F(-1,2)]
    invV=[F(-r,2),F(l,2),F(-r,2),F(l,2)]
    gap0=[(1-fL)/2,(1-fH)/2]*2
    gaps=[g+F(2,m)*A*u+lam*B*v/(3*m*r*l)
          for g,u,v in zip(gap0,invU,invV)]
    raw=[F(0),gaps[0],F(0),gaps[1],F(0),gaps[2],F(0),gaps[3]]
    potential=raw[:]
    for group,(_,_,cats) in enumerate(doc['groups']):
        mean=sum(F(pop)*raw[4*group+i] for i,(pop,_,_) in enumerate(cats))/m
        for i in range(4): potential[4*group+i]-=mean
    z=[F(-r),F(-r),F(l),F(l)]*2
    zpart=sum(n*p*t for n,p,t in zip(doc['K'],potential,z))/sum(n*t*t for n,t in zip(doc['K'],z))
    potential=[p-zpart*t for p,t in zip(potential,z)]
    return potential,dict(P=P,S=S,Q=Q,determinant=determinant,A=A,B=B,
        sign=s,lambda_common=lam,gaps=gaps,raw_potential=raw,
        bracket=1-lam*(1-F(K,m))/2)


def build():
    parameters=(28,3,10,93)
    initial=canonical(*parameters)
    doc=instance(*parameters,sorted(initial['groups'],key=lambda g:-g[0]))
    potential,derivation=candidate(doc)
    case=finish(solve_certificate(doc,potential))
    raw=derivation['raw_potential']; dual={}
    for j in (1,2):
        shifts={sum(F(c)*(p-v) for c,p,v in zip(o['counts'],potential,raw))
                for o in doc['orbits'] if o['layer']==j}
        assert len(shifts)==1
        shift=shifts.pop()
        dual[str(j)]=[3*p*p-v*v-2*shift*v-shift*shift/3
                      for p,v in zip(potential,raw)]
    return dict(schema='finite-causal-lab/canonical-contrast-counterexample/v1',
        scope='PB canonical GLOBAL optimum; both weak contrast orders fail.',
        parameters=list(parameters),fractions=case['fractions'],
        groups=[dict(modes=g[0],populations=[c[0] for c in g[2]]) for g in doc['groups']],
        potential=potential,
        weights=[dict(layer=o['layer'],counts=o['counts'],mass=w)
                 for o,w in zip(doc['orbits'],case['weights']) if w],
        upper_duals=dual,
        energy=case['energy'],c=case['c'],coefficient=case['coefficient'],
        contrasts=dict(x=case['low_contrasts'][0],u=case['low_contrasts'][1],
                       z=case['high_contrasts'][0],w=case['high_contrasts'][1]),
        seed_q=case['seed_q'],degree_period=case['degree_period'],
        connected_tree=case['connected_tree'],rank_two_derivation=derivation)


def no_float(value):
    if isinstance(value,float): raise ValueError('float in exact certificate')
    if isinstance(value,dict):
        for item in value.values(): no_float(item)
    elif isinstance(value,(list,tuple)):
        for item in value: no_float(item)


if __name__=='__main__':
    signal.alarm(460); start=time.monotonic()
    try:
        result=build(); no_float(result)
    except (ValueError,AssertionError,ArithmeticError) as error:
        result=dict(status='certificate_failed',error=repr(error))
    Path(sys.argv[1]).write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(seconds=time.monotonic()-start,status=result.get('status','certified'),
        energy=str(result.get('energy')),contrasts={k:str(v) for k,v in result.get('contrasts',{}).items()},
        positive_orbits=len(result.get('weights',[])),error=result.get('error')),sort_keys=True))
