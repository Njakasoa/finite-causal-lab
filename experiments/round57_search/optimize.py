"""Bounded floating pairwise conditional-gradient discovery for both IG layers.
No floating output is a certificate. Standard library only.
"""
from pathlib import Path
from itertools import product
from math import factorial,comb
import json,time,signal,argparse
from experiments.round56_stationarity.probe import lp
from experiments.round56_exposure_search.search import solve,dot
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent

def main():
 signal.alarm(540);started=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--iterations',type=int,default=4000);args=parser.parse_args()
 n=[1,3,2,3,2,2,1,4];K=[2*x for x in n];delta=[-5/8,3/8,-7/10,3/10]*2;charge=[a*b for a,b in zip(K,delta)]
 comps=[c for c in product(range(3),repeat=4) if sum(c)==2]
 cells=[];layer_indices=[];B0=[];rows=[0,1,2,3,4,6]
 for layer,mass in ((2,7),(3,2)):
  indices=[]
  for a in comps:
   for b in comps:
    c=a+b
    if c[2]+c[3]+c[6]+c[7]!=layer:continue
    indices.append(len(cells));cells.append(c);mult=1
    for g in(0,4):
     m=factorial(2)
     for z in c[g:g+4]:m//=factorial(z)
     mult*=m
    for i in range(8):mult*=n[i]**c[i]
    B0.append(mass*mult/(comb(4,layer)*5**layer*4**(4-layer)))
  layer_indices.append(indices)
 margins=[[sum(B0[j]*cells[j][i] for j in indices) for i in rows] for indices in layer_indices]
 P=[[0.0]*6 for _ in range(8)]
 for a,i in enumerate((1,2,3,5,6,7)):
  P[i][a]=1.0;anchor=0 if i<4 else 4;P[anchor][a]=-n[i]/n[anchor]
 pcells=[[sum(P[i][a]*c[i] for i in range(8)) for a in range(6)] for c in cells]
 rhs=[sum(P[i][a]*charge[i] for i in range(8)) for a in range(6)]
 diagonal=[[4*sum(K[i]*P[i][a]*P[i][b] for i in range(8)) for b in range(6)] for a in range(6)]
 def matrix(beta):return [[diagonal[a][b]-sum(w*c[a]*c[b] for w,c in zip(beta,pcells)) for b in range(6)] for a in range(6)]
 def oracle(h):
  beta=[0.0]*len(cells)
  for indices,b in zip(layer_indices,margins):
   basis,weights,_=lp([[cells[i][r] for i in indices] for r in rows],b,[dot(cells[i],h)**2 for i in indices])
   for i,w in zip(basis,weights):beta[indices[i]]=max(0.0,w)
  return beta
 vertices=[B0];matrices=[matrix(B0)];weights=[1.0];history=[];gap=None
 for iteration in range(args.iterations):
  M=[[sum(w*A[a][b] for w,A in zip(weights,matrices)) for b in range(6)] for a in range(6)]
  x=solve(M,rhs);h=[dot(row,x) for row in P];energy=dot(rhs,x);fresh=oracle(h);newM=matrix(fresh)
  scores=[-dot(x,[dot(row,x) for row in A]) for A in matrices];newscore=-dot(x,[dot(row,x) for row in newM]);gap=sum(w*s for w,s in zip(weights,scores))-newscore
  if iteration%100==0 or gap<1e-10:history.append(dict(iteration=iteration,energy=energy,duality_gap=gap,active_vertices=sum(w>1e-14 for w in weights),elapsed_seconds=time.monotonic()-started))
  if gap<1e-10:break
  worst=max((i for i,w in enumerate(weights) if w>1e-14),key=lambda i:scores[i])
  key=tuple(round(v,10) for v in fresh);existing=next((i for i,b in enumerate(vertices) if tuple(round(v,10) for v in b)==key),None)
  if existing is None:existing=len(vertices);vertices.append(fresh);matrices.append(newM);weights.append(0.0)
  assert existing!=worst
  D=[[newM[a][b]-matrices[worst][a][b] for b in range(6)] for a in range(6)];upper=weights[worst]
  def derivative(s):
   y=solve([[M[a][b]+s*D[a][b] for b in range(6)] for a in range(6)],rhs)
   return -dot(y,[dot(row,y) for row in D])
  try:at_upper=derivative(upper)
  except ValueError:at_upper=float('inf')
  if at_upper<=0:step=upper
  else:
   lo=0.0;hi=upper
   for _ in range(45):
    mid=(lo+hi)/2
    try:d=derivative(mid)
    except ValueError:d=float('inf')
    if d>0:hi=mid
    else:lo=mid
   step=(lo+hi)/2
  weights[worst]-=step;weights[existing]+=step
  if time.monotonic()-started>510:break
 beta=[sum(w*b[j] for w,b in zip(weights,vertices)) for j in range(len(cells))]
 M=matrix(beta);x=solve(M,rhs);potential=[dot(row,x) for row in P];energy=dot(rhs,x)
 fresh=oracle(potential);costs=[dot(c,potential)**2 for c in cells];gap=dot(beta,costs)-dot(fresh,costs)
 out=dict(status='FLOAT_DISCOVERY_ONLY',profile='m9_T4_r5_q6mod40',iterations=iteration+1,iteration_limit=args.iterations,duality_gap=gap,energy=energy,potential=potential,positive_orbits=[dict(layer=2 if i in layer_indices[0] else 3,column=c,weight=beta[i]) for i,c in enumerate(cells) if beta[i]>1e-9],all_weights=beta,cells=cells,history=history,elapsed_seconds=time.monotonic()-started)
 (HERE/'result.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('all_weights','cells','history')}))
if __name__=='__main__':main()
