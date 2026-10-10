"""Exact ordered quadratic programs for admissible two-round profiles."""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,signal,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round19.analyze_obstruction import solve
from experiments.round21_escape.search import LinearProgram
from experiments.round21_escape.build_profiles import coefficients,threshold,construct_profile


def ordered_qp(u,v,alpha):
 n=len(u);u=sorted(u);v=sorted(v);f=u+v
 H=[[F(i==j)-alpha*int((i<n<=j or j<n<=i) and (i%n+j%n==n-1)) for j in range(2*n)] for i in range(2*n)]
 D=[]
 for t in range(2):
  for i in range(n-1):D.append([F(j==t*n+i)-F(j==t*n+i+1) for j in range(2*n)])
 for mask in range(1<<len(D)):
  ids=[j for j in range(len(D)) if mask>>j&1];A=[D[j] for j in ids];p=len(A)
  M=[row+[A[j][i] for j in range(p)] for i,row in enumerate(H)]+[row+[F(0)]*p for row in A]
  sol=solve(M,f+[F(0)]*p);h=sol[:2*n];mult=sol[2*n:]
  if any(x<0 for x in mult) or any(sum(a*b for a,b in zip(row,h))>0 for row in D):continue
  lam=[F(0)]*len(D)
  for j,z in zip(ids,mult):lam[j]=z
  break
 else:raise ValueError('no KKT face')
 x=h[:n];y=h[n:];E=sum(a*b for a,b in zip(f,h))
 if alpha:
  A=[];b=[]
  for i in range(n):A.append([F(j//n==i) for j in range(n*n)]);b.append(F(1))
  for i in range(n):A.append([F(j%n==i) for j in range(n*n)]);b.append(F(1))
  for i in range(n):A.append([y[j%n] if j//n==i else F(0) for j in range(n*n)]);b.append((x[i]-u[i])/alpha)
  for i in range(n):A.append([x[j//n] if j%n==i else F(0) for j in range(n*n)]);b.append((y[i]-v[i])/alpha)
  C,_,_=LinearProgram(A,b).maximize([F(0)]*(n*n))
 else:C=[F(i==j) for i in range(n) for j in range(n)]
 return dict(u=u,v=v,alpha=alpha,potential=h,multipliers=lam,energy=E,C=[C[i*n:(i+1)*n] for i in range(n)],active_mask=mask)


def build():
 cases=[]
 for m,r,s,amps in [(2,1,0,(0,0)),(3,1,1,(1,3)),(3,1,0,(0,2)),(3,2,1,(2,4)),(4,1,1,(1,3)),(4,1,2,(4,1)),(4,2,1,(0,1)),(4,3,1,(2,1)),(5,1,1,(2,5)),(5,2,4,(1,4)),(5,3,2,(3,1)),(5,4,3,(2,6)),(6,2,1,(1,5)),(6,3,1,(1,0)),(6,4,2,(2,3)),(6,5,1,(4,2))]:
  l,k,hh,slopes,offsets,P=coefficients(m,2,r);flex=list(range(l)) if r<l else list(range(l,m));n=len(flex);alpha=F(abs(l-r),n)
  dstar=slopes[flex[0]]*s+offsets[flex[0]];floor=dstar.numerator//dstar.denominator;count=int(n*(dstar-floor))
  rows=[]
  for amp in amps:
   vals=[F(floor)-dstar]*(n-count)+[F(floor+1)-dstar]*count
   vals[0]-=amp;vals[-1]+=amp;row=[F(0)]*m
   for i,z in zip(flex,vals):row[i]=z
   rows.append(row)
  # At commensurability the high coordinates must remain <=1.
  if r==l and any(z>1 for row in rows for z in row):raise ValueError('commensurate cap')
  qmin=threshold(m,2,r,rows);q=s+P*max(0,(qmin-s+P-1)//P)
  solution=ordered_qp([rows[0][i] for i in flex],[rows[1][i] for i in flex],alpha)
  C=solution['C'];B=[[F(0)]*m for _ in range(m)];hfull=[[F(0)]*m for _ in range(2)]
  for a,i in enumerate(flex):
   for b,j in enumerate(flex):B[i][j]=alpha*C[a][b]
   for t in range(2):hfull[t][i]=solution['potential'][t*n+a]
  for i in range(m):
   for j in range(m):
    if (i<l)!=(j<l):B[i][j]=F(1,n)
  cells=[(i,j) for i in range(m) for j in range(m) if (i>=l)+(j>=l) in (k,k+1)]
  A=[];b=[]
  for layer in (k,k+1):
   for t in range(2):
    for i in range(m):
     A.append([F(e[t]==i and sum(v>=l for v in e)==layer) for e in cells]);b.append(slopes[i] if layer==k else 1-slopes[i])
  cost=[(hfull[0][i]-hfull[1][j])**2 for i,j in cells]
  lp=LinearProgram(A,b);_,maximum,_=lp.maximize(cost);assert maximum==solution['energy']
  dual=solve([[row[j] for row in A] for j in lp.last_basis],[cost[j] for j in lp.last_basis])
  cases.append(dict(m=m,r=r,q=q,delta=rows,solution=solution,B=B,full_potential=hfull,global_dual=dual,seed=construct_profile(m,2,r,q,rows)))
 return dict(kind='two_round_ordered_profiles_v1',cases=cases)

if __name__=='__main__':
 signal.alarm(590);out=build();Path(sys.argv[1]).write_text(json.dumps(out,default=str,sort_keys=True,indent=2)+'\n')
 print(json.dumps(dict(cases=len(out['cases']),pooled=sum(any(F(z)>0 for z in c['solution']['multipliers']) for c in out['cases']))))
