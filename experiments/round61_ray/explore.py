"""Exact LP discovery of stationarity intervals along the CT29 exposing ray."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json,signal
from experiments.round21_escape.search import LinearProgram
from experiments.round19.analyze_obstruction import solve
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def main():
 signal.alarm(540)
 d=json.loads((ROOT/'experiments/round29_canonical/certificate.json').read_text())['obstruction']
 h=[F(x)/8 for x in d['projected_potential']];n=[4,1,1,3,3,2,2,2];K=[v*(2 if i<4 else 1) for i,v in enumerate(n)]
 layers=[];bounds=[[F(0),F(0)] for _ in range(4)]
 for j in (1,2):
  cols=[a+b for a in product(range(3),repeat=4) if sum(a)==2 for b in product(range(2),repeat=4) if sum(b)==1 and a[2]+a[3]+b[2]+b[3]==j]
  margins=[F(K[i])*(u if j==1 else 1-u) for i in range(8) for u in [F(4,5) if i%4<2 else F(1,2)]]
  A=list(map(list,zip(*cols)));cost=[dot(c,h)**2 for c in cols];lp=LinearProgram(A,margins);weights,value,_=lp.maximize([-c for c in cost]);dual=solve([list(map(F,cols[i])) for i in lp.last_basis],[cost[i] for i in lp.last_basis])
  slacks=[c-dot(v,dual) for c,v in zip(cost,cols)];assert min(slacks)>=0;tight=[i for i,s in enumerate(slacks) if not s]
  small=LinearProgram([[row[i] for i in tight] for row in A],margins)
  extrema=[];certificates=[]
  for q,i in enumerate((0,2,4,6)):
   coefficients=[F(c[i+1],K[i+1])*(dot(c,h)-h[i+1])-F(c[i],K[i])*(dot(c,h)-h[i]) for c in cols]
   records=[]
   for sign in (1,-1):
    objective=[sign*coefficients[t] for t in tight]
    witness,maximum_signed,_=small.maximize(objective)
    bound_dual=solve([list(map(F,cols[tight[v]])) for v in small.last_basis],[objective[v] for v in small.last_basis])
    assert all(dot(cols[t],bound_dual)>=objective[a] for a,t in enumerate(tight))
    assert dot(margins,bound_dual)==maximum_signed
    records.append(dict(sign=sign,weights=witness,dual=bound_dual,maximum_signed=maximum_signed))
   maximum=records[0]['maximum_signed'];minimum=-records[1]['maximum_signed']
   certificates.append(dict(contrast_category=i,coefficients=coefficients,extrema=records))
   bounds[q][0]+=minimum;bounds[q][1]+=maximum;extrema.append([minimum,maximum])
  layers.append(dict(layer=j,columns=cols,margins=margins,dual=dual,slacks=slacks,tight=tight,extrema=extrema,bound_certificates=certificates,optimal_weights=weights))
 intervals=[]
 for i,(lo,hi) in zip((0,2,4,6),bounds):
  g=h[i+1]-h[i];amin=2*g-hi;amax=2*g-lo
  assert amin>0
  intervals.append([1/amax,1/amin])
 out=dict(status='EXACT_LP_DISCOVERY_NEEDS_INDEPENDENT_CERTIFICATE',potential=h,layers=layers,scale_intervals=intervals,empty_intersection=max(x[0] for x in intervals)>min(x[1] for x in intervals))
 def serial(v):
  if isinstance(v,F):return str(v)
  raise TypeError(type(v))
 (HERE/'discovery.json').write_text(json.dumps(out,default=serial,indent=2)+'\n');print(json.dumps({'intervals':intervals,'empty':out['empty_intersection']},default=serial))
if __name__=='__main__':main()
