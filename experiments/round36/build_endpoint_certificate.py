"""Exact two-orientation certificate for the single m13 target."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys
from outer_candidate import matrix,solve

def encode(x):
 if isinstance(x,F):return str(x)
 if isinstance(x,list)or isinstance(x,tuple):return [encode(v)for v in x]
 if isinstance(x,dict):return {k:encode(v)for k,v in x.items()}
 return x

def build():
 cases=[]
 for pars,lo,hi in [((8,5,3,1,1),F(11,10),F(3,2)),((5,8,1,3,-1),F(9,20),F(4,5))]:
  ends=[]
  for tau in (lo,hi):
   M,b,cells=matrix(tau,pars);p=solve(M,b)
   ends.append(dict(tau=tau,M=M,b=b,p=p,cells=[dict(layer=k,counts=counts,weight=w)for k,counts,w in cells],phi=p[0]*p[1]+p[2]*p[3]))
  cases.append(dict(parameters=pars,interval=[lo,hi],endpoints=ends))
 return encode(dict(schema='finite-causal/outer-endpoint-exclusion/v1',scope='two orientations of one target; strict HO branches only, no global rationality claim',original_class=[13,3,5,39,60],cases=cases))
if __name__=='__main__':
 signal.alarm(470);p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('endpoint_certificate.json');p.write_text(json.dumps(build(),indent=2,sort_keys=True)+'\n')
