"""Exact category compression witnesses; no quantifier elimination."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
from math import prod
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round22.build_balancing import swapped,inverse


def build(source):
 cases=[]
 for c in source['cases']:
  m,T,r=(c[n] for n in ('m','T','r'));l=m-r
  B={tuple(e):F(w) for e,w in c['initial_B']}
  for step in c['steps']:
   other=swapped(B,step['mode'],step['i'],step['j']);a=F(step['theta'])
   B={e:(1-a)*w+a*other[e] for e,w in B.items()}
  delta=list(map(F,c['final_delta']));cats=[];lookup={}
  for t in range(T):
   for high in (False,True):
    for value in sorted(set(delta[t*m+i] for i in range(m) if (i>=l)==high)):
     vertices=[t*m+i for i in range(m) if (i>=l)==high and delta[t*m+i]==value]
     idx=len(cats);cats.append(vertices);lookup.update({v:idx for v in vertices})
  W={}
  for e,w in B.items():
   orbit=tuple(lookup[t*m+i] for t,i in enumerate(e));W[orbit]=W.get(orbit,F(0))+w
  sym={}
  for orbit,w in W.items():
   for vertices in product(*(cats[j] for j in orbit)):
    sym[tuple(v%m for v in vertices)]=w/prod(len(cats[j]) for j in orbit)
  h,E=inverse(sym,m,T,delta);d=len(cats)
  Q=[[F(T*len(cats[i]) if i==j else 0) for j in range(d)] for i in range(d)]
  for e,w in W.items():
   for i in e:
    for j in e:Q[i][j]-=w
  f=[len(vs)*delta[vs[0]] for vs in cats];x=[h[vs[0]] for vs in cats]
  assert all(all(h[v]==x[i] for v in vs) for i,vs in enumerate(cats))
  assert all(sum(a*b for a,b in zip(row,x))==y for row,y in zip(Q,f))
  cases.append(dict(m=m,T=T,r=r,delta=delta,categories=cats,orbits=[[list(e),w] for e,w in sorted(W.items())],Q=Q,f=f,potential=x,energy=E,source_energy=c['steps'][-1]['energy'],source_B=[[list(e),w] for e,w in sorted(B.items())],source_potential=c['steps'][-1]['inverse']))
 return dict(kind='category_compression_v1',cases=cases)

if __name__=='__main__':
 signal.alarm(590);source=json.loads((ROOT/'experiments/round22/balancing.json').read_text())
 Path(sys.argv[1]).write_text(json.dumps(build(source),default=str,sort_keys=True,indent=2)+'\n')
