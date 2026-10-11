"""Bounded floating probe of the EF56 segment with one fixed layer3 LP basis.
This is discovery only: failure here does not exclude the face globally.
"""
from pathlib import Path
from itertools import product
from fractions import Fraction as F
import json,time,signal,math
from experiments.round56_exposure_search.search import solve,dot
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def lp(A,b,c):
 n=len(c);r=len(b);AA=[row+[float(i==j) for j in range(r)] for i,row in enumerate(A)];basis=list(range(n,n+r))
 for phase in(1,2):
  cost=([0.0]*n+[1.0]*r) if phase==1 else c
  for _ in range(501):
   B=[[row[i] for i in basis] for row in AA];weights=solve(B,b);prices=solve(list(map(list,zip(*B))),[cost[i] for i in basis])
   reduced=[cost[i]-sum(AA[j][i]*prices[j] for j in range(r)) for i in range(len(cost))]
   candidates=[i for i in range(len(cost)) if i not in basis and reduced[i]<-1e-8]
   if not candidates:break
   e=min(candidates);direction=solve(B,[row[e] for row in AA]);ratios=[(weights[i]/d,i) for i,d in enumerate(direction) if d>1e-9]
   _,leave=min(ratios,key=lambda z:(round(z[0],9),basis[z[1]]));basis[leave]=e
  else:raise RuntimeError('simplex_iteration_bound')
  if phase==1:assert all(i<n for i in basis),'degenerate_artificial_basis'
 return basis,weights,min(reduced)

def main():
 signal.alarm(540);start=time.monotonic();data=json.loads((ROOT/'experiments/round56_exposure_search/candidate.json').read_text());cert=json.loads((ROOT/'experiments/round56_exposure_search/verification.json').read_text())
 n=[1,3,2,3,2,2,1,4];K=[2*x for x in n];delta=[-5/8,3/8,-7/10,3/10]*2;charge=[a*b for a,b in zip(K,delta)]
 cols2=data['columns'];weights2=list(map(lambda x:float(F(x)),cert['positive_weights']));direction=list(map(float,map(F,data['direction'])))
 comps=[x for x in product(range(3),repeat=4) if sum(x)==2];cells3=[a+b for a in comps for b in comps if a[2]+a[3]+b[2]+b[3]==3]
 rows=[0,1,2,3,4,6];marg2=[7*x/(4 if i%4<2 else 5) for i,x in enumerate(n)];marg3=[K[i]-marg2[i] for i in range(8)]
 t=(84-math.sqrt(5541))/303;exposer=[a+t*b for a,b in zip(data['h'],data['v'])]
 basis,w3,_=lp([[c[i] for c in cells3] for i in rows],[marg3[i] for i in rows],[dot(c,exposer)**2 for c in cells3]);cols3=[cells3[i] for i in basis]
 P=[[0.0]*6 for _ in range(8)]
 for a,i in enumerate((1,2,3,5,6,7)):
  P[i][a]=1.0;anchor=0 if i<4 else 4;P[anchor][a]=-n[i]/n[anchor]
 rhs=[sum(P[i][a]*charge[i] for i in range(8)) for a in range(6)]
 pcols=[[sum(P[i][a]*c[i] for i in range(8)) for a in range(6)] for c in cols2+cols3]
 fixed=[[4*sum(K[i]*P[i][a]*P[i][b] for i in range(8))-sum(w*c[a]*c[b] for w,c in zip(weights2+w3,pcols)) for b in range(6)] for a in range(6)]
 D=[[sum(d*c[a]*c[b] for d,c in zip(direction,pcols[:7])) for b in range(6)] for a in range(6)]
 def evaluate(s):
  x=solve([[fixed[a][b]-s*D[a][b] for b in range(6)] for a in range(6)],rhs);h=[dot(row,x) for row in P]
  return dot(rhs,x),dot(x,[dot(row,x) for row in D]),h
 lo,hi=-7/40,7/40
 if evaluate(lo)[1]>=0:s=lo
 elif evaluate(hi)[1]<=0:s=hi
 else:
  for _ in range(70):
   mid=(lo+hi)/2
   if evaluate(mid)[1]>0:hi=mid
   else:lo=mid
  s=(lo+hi)/2
 energy,derivative,potential=evaluate(s)
 gaps=[]
 for cells,margin,chosen,weights in (([a+b for a in comps for b in comps if a[2]+a[3]+b[2]+b[3]==2],marg2,cols2,[w+s*d for w,d in zip(weights2,direction)]),(cells3,marg3,cols3,w3)):
  newbasis,newweights,_=lp([[c[i] for c in cells] for i in rows],[margin[i] for i in rows],[dot(c,potential)**2 for c in cells])
  current=sum(w*dot(c,potential)**2 for w,c in zip(weights,chosen));opt=sum(w*dot(cells[i],potential)**2 for w,i in zip(newweights,newbasis));gaps.append(current-opt)
 out=dict(status='FLOAT_PROBE_ONLY',scope='One EF56 segment with the layer3 basis selected at its exposing potential; not an exclusion over other bases or CP profiles',layer3_columns=cols3,layer3_weights=w3,segment_parameter=s,segment_energy=energy,segment_derivative=derivative,LP_improvement_gaps=gaps,passes_numerical_global_dual=max(gaps)<1e-7,elapsed_seconds=time.monotonic()-start)
 (HERE/'result.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
if __name__=='__main__':main()
