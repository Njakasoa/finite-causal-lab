"""Boundary-energy decomposition: a new monotonicity route, not a scan."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40'));sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,diff
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein
from extreme_gap_cut import interval_substitute
from gap_tail_attempt import zero_faces

def main():
 signal.alarm(550);start=time.monotonic();rows=[]
 domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains']
 for s in (-1,1):
  d=full_model(s,'high','A<B','twoA');K=d['K'];ds=plus(*d['d']);S=plus(K[0][0],scaled(K[0][1],2),K[1][1]);G=plus(d['NU'],scaled(d['NX'],-1));DS=times(d['D'],S)
  L=plus(scaled(times(diff(ds),S),2),scaled(times(ds,diff(S)),-1))
  assert times(d['N'],S)==plus(times(d['D'],ds,ds),times(G,G))
  rhs=plus(times(d['D'],d['D'],ds,L),scaled(times(G,diff(G),DS),2),scaled(times(G,G,diff(DS)),-1))
  assert times(d['critical'],S,S)==rhs
  polys={'minus_boundary_derivative':scaled(L,-1),'gap_derivative':diff(G),'DS_derivative':diff(DS),'D':d['D'],'S':S,'d_sum':ds}
  dom=next(x for x in domains if x['event']=='twoA' and x['s']==s);vertices=[tuple(map(F,v)) for v in dom['vertices']]
  for name,p in polys.items():
   p=interval_substitute(p,F(0),F(1,4));n=max(sum(k[:4]) for k in p);m=max(k[4] for k in p)
   power,scale=affine_integer(p,vertices,n);b,bs=integer_to_bernstein(power,n,m);assert integer_from_bernstein(b,n,m)==power
   neg=sum(v<0 for v in b.values());faces=zero_faces(b,n,vertices) if not neg else [];end=zero_faces(b,n,vertices,True) if not neg else []
   row=dict(s=s,polynomial=name,degree=[n,m],basis_count=comb(n+4,4)*(m+1),positive=sum(v>0 for v in b.values()),negative=neg,strict_candidate=not neg and all(f['excluded_by_strict_size_or_ratio'] for f in faces+end),zero_faces=faces,lower_endpoint_zero_faces=end);rows.append(row);print(s,name,row['positive'],neg,row['strict_candidate'],flush=True)
 result=dict(scope='Two generic energy identities and sufficient derivative sign attempts; negative Bernstein coefficients alone are inconclusive',lambda_interval=['0','1/4'],generic_identities=4,records=rows,elapsed_seconds=time.monotonic()-start)
 Path(__file__).with_suffix('.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
