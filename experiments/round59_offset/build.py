"""Exact reconstruction on a numerically suggested linear potential subspace."""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,signal,time
from experiments.round57_exact.build import rref
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def affine(A,b,hints=None):
 N=len(A[0]);rr,pp=rref([list(row)+[v] for row,v in zip(A,b)])
 assert all(not any(row[:N]) and row[-1]==0 for row in rr[len(pp):])
 free=[j for j in range(N) if j not in pp];x=[F(0)]*N
 for j in free:x[j]=F(str(hints[j])).limit_denominator(10**6) if hints else F(0)
 for i,j in enumerate(pp):x[j]=rr[i][-1]-sum(rr[i][k]*x[k] for k in free)
 assert all(sum(a*v for a,v in zip(row,x))==v for row,v in zip(A,b))
 return x

def main():
 signal.alarm(540);start=time.monotonic();d=json.loads((ROOT/'experiments/round59_search/refined_m29_T5_q287.json').read_text());n=[2,4,3,20,3,3,2,21];groups=[3,2];K=[groups[i//4]*v for i,v in enumerate(n)];delta=[-F(3,5),F(2,5),-F(102,115),F(13,115)]*2
 chosen=[e for e in d['positive_orbits'] if e['weight']>1e-6];cols=[e['column'] for e in chosen];layers=[e['layer'] for e in chosen];hints=[e['weight'] for e in chosen];N=len(cols)
 marg={3:[K[i]*(F(1,15) if i%4<2 else F(3,115)) for i in range(8)]};marg[4]=[K[i]-marg[3][i] for i in range(8)]
 A=[[F(c[i]) if j==layer else F(0) for c,j in zip(cols,layers)] for layer in(3,4) for i in range(8)];b=[v for layer in(3,4) for v in marg[layer]]
 beta=affine(A,b,hints);assert min(beta)>0
 # raw potential (0,x,v+x-u,v+x-u+z;0,u,v,v+z), centered in each mode.
 raw=[[F(0)]*4 for _ in range(8)];raw[1][0]=1;raw[5][1]=1
 for i in(2,3,6,7):raw[i][2]=1
 for i in(3,7):raw[i][3]=1
 for i in(2,3):raw[i][0]=1;raw[i][1]=-1
 P=[[raw[i][a]-sum(n[j]*raw[j][a] for j in range(4*(i//4),4*(i//4)+4))/29 for a in range(4)] for i in range(8)]
 pc=[[sum(c[i]*P[i][a] for i in range(8)) for a in range(4)] for c in cols]
 M=[[5*sum(K[i]*P[i][a]*P[i][b] for i in range(8))-sum(w*c[a]*c[b] for w,c in zip(beta,pc)) for b in range(4)] for a in range(4)]
 rhs=[sum(K[i]*delta[i]*P[i][a] for i in range(8)) for a in range(4)];x=affine(M,rhs);h=[sum(row[a]*x[a] for a in range(4)) for row in P]
 for i in range(8):A.append([c[i]*sum(c[j]*h[j] for j in range(8)) for c in cols]);b.append(K[i]*(5*h[i]-delta[i]))
 beta=affine(A,b,hints);assert min(beta)>0
 while True:
  live=[i for i,w in enumerate(beta) if w>0];rr,pp=rref([[row[i] for i in live]+[0] for row in A]);free=next((i for i in range(len(live)) if i not in pp),None)
  if free is None:break
  direction=[F(0)]*len(live);direction[free]=1
  for i,j in enumerate(pp):direction[j]=-rr[i][free]
  step=min(beta[j]/v for j,v in zip(live,direction) if v>0)
  for j,v in zip(live,direction):beta[j]-=step*v
 assert min(beta)>=0
 duals={};slacks={}
 for layer in(3,4):
  selected=[c for c,j in zip(cols,layers) if j==layer];duals[layer]=affine(selected,[sum(c[i]*h[i] for i in range(8))**2 for c in selected])
  ca=[c for c in product(range(4),repeat=4) if sum(c)==3];cb=[c for c in product(range(3),repeat=4) if sum(c)==2]
  omega=[a+b for a in ca for b in cb if a[2]+a[3]+b[2]+b[3]==layer]
  slack=[sum(c[i]*h[i] for i in range(8))**2-sum(c[i]*duals[layer][i] for i in range(8)) for c in omega];assert min(slack)>=0
  slacks[layer]=dict(orbits=len(omega),tight=sum(v==0 for v in slack),min_positive=str(min(v for v in slack if v>0)))
 E=sum(K[i]*delta[i]*h[i] for i in range(8));out=dict(status='EXACT_CONSTRUCTION_REQUIRES_INDEPENDENT_CHECK',profile=d['profile'],potential=list(map(str,h)),energy=str(E),intergroup_offset=str(h[2]-h[0]-h[6]+h[4]),duals={str(j):list(map(str,v)) for j,v in duals.items()},positive_orbits=[dict(layer=j,column=c,weight=str(w)) for j,c,w in zip(layers,cols,beta) if w>0],slack_summary=slacks,non_scalar_exact=any(h[i]*delta[0]!=h[0]*delta[i] for i in range(1,8)),elapsed_seconds=time.monotonic()-start)
 (HERE/'certificate.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in('positive_orbits','duals')}))
if __name__=='__main__':main()
