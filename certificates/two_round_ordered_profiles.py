"""Full rational primal/dual validation; no constructor or solver imports."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,sys


def need(ok,msg):
 if not ok:raise ValueError(msg)


def verify(doc):
 need(doc['kind']=='two_round_ordered_profiles_v1','schema');cases=doc['cases'];need(len(cases)==16 and {(c['m'],c['r']) for c in cases}=={(2,1),(3,1),(3,2),(4,1),(4,2),(4,3),(5,1),(5,2),(5,3),(5,4),(6,2),(6,3),(6,4),(6,5)},'coverage');pooled=0;cells_checked=0
 for case in cases:
  m,r,q=(case[z] for z in ('m','r','q'));l=m-r;k,h=divmod(2*r,m);n=max(l,r);alpha=F(abs(l-r),n)
  d=[[F(x) for x in row] for row in case['delta']];B=[[F(x) for x in row] for row in case['B']];pot=[[F(x) for x in row] for row in case['full_potential']]
  need(len(d)==len(pot)==2 and len(B)==m and all(len(row)==m for row in d+pot+B),'shapes')
  need(all(sum(row)==0 for row in d+pot) and sum(row[i] for row in d for i in range(l,m))==0,'centering')
  a=(m-h)*q+r*(k-1);ds=[F((2-k)*a,2*l)]*l+[F(k*a,2*r)]*r;u=[F((2-k)*(m-h),2*l)]*l+[F(k*(m-h),2*r)]*r
  for row in d:
   for i,x in enumerate(row):need((ds[i]+x).denominator==1 and 0<=ds[i]+x<=q+(i>=l),'CP degrees')
  need(all(w>=0 for row in B for w in row),'positive design')
  for t in range(2):
   for i in range(m):
    get=lambda j:B[i][j] if t==0 else B[j][i]
    need(sum(get(j) for j in range(m))==1,'design margin')
    need(sum(get(j) for j in range(m) if (i>=l)+(j>=l)==k)==u[i],'design layer')
    need(pot[t][i]-sum(get(j)*pot[1-t][j] for j in range(m))==d[t][i],'full inverse')
  need(all(not B[i][j] or (i>=l)+(j>=l) in (k,k+1) for i in range(m) for j in range(m)),'central support')
  sol=case['solution'];E=F(sol['energy']);need(sum(x*y for row,hrow in zip(d,pot) for x,y in zip(row,hrow))==E,'energy')
  dual=list(map(F,case['global_dual']));need(len(dual)==4*m,'dual shape')
  rhs=[u[i] if layer==k else 1-u[i] for layer in (k,k+1) for t in range(2) for i in range(m)]
  need(sum(x*y for x,y in zip(dual,rhs))==E,'dual value')
  for i in range(m):
   for j in range(m):
    layer=(i>=l)+(j>=l)
    if layer not in (k,k+1):continue
    off=(layer-k)*2*m
    need(dual[off+i]+dual[off+m+j]>=(pot[0][i]-pot[1][j])**2,'global dual inequality');cells_checked+=1
  flex=list(range(l)) if r<l else list(range(l,m));other=[i for i in range(m) if i not in flex]
  need(all(row[i]==0 for row in d for i in other),'forced zero block')
  f=[x for row in d for i,x in enumerate(row) if i in flex];hp=list(map(F,sol['potential']));lam=list(map(F,sol['multipliers']))
  need(F(sol['alpha'])==alpha and list(map(F,sol['u']+sol['v']))==f,'reduced data')
  need(hp==[row[i] for row in pot for i in flex] and len(lam)==2*(n-1),'reduced potential')
  gradient=[hp[i]-alpha*hp[(1-i//n)*n+(n-1-i%n)]-f[i] for i in range(2*n)]
  for t in range(2):
   need(f[t*n:(t+1)*n]==sorted(f[t*n:(t+1)*n]),'profile order')
   for i in range(n-1):
    z=lam[t*(n-1)+i];gap=hp[t*n+i]-hp[t*n+i+1]
    need(z>=0 and gap<=0 and z*gap==0,'ordered KKT complementarity')
    gradient[t*n+i]+=z;gradient[t*n+i+1]-=z
  need(not any(gradient),'ordered KKT stationarity');pooled+=any(lam)
  C=[[F(x) for x in row] for row in sol['C']];need(len(C)==n and all(len(row)==n for row in C),'C shape')
  need(all(x>=0 for row in C for x in row) and all(sum(row)==1 for row in C) and all(sum(C[i][j] for i in range(n))==1 for j in range(n)),'C bistochastic')
  need(all(B[i][j]==alpha*C[ii][jj] for ii,i in enumerate(flex) for jj,j in enumerate(flex)),'C embedding')
  seed={}
  for e,w in case['seed']['cells']:
   need(len(e)==2 and all(type(i) is int and 0<=i<m for i in e),'seed indices');e=tuple(e);w=F(w)
   need(e not in seed and w>0 and w.denominator==1 and sum(i>=l for i in e) in (k,k+1),'integer seed');seed[e]=w
  for t in range(2):
   for i in range(m):
    need(sum(w for e,w in seed.items() if e[t]==i)==q+(i>=l),'seed margin')
    need(sum(w for e,w in seed.items() if e[t]==i and sum(j>=l for j in e)==k)==ds[i]+d[t][i],'seed profile')
 return dict(verified=True,cases=len(cases),pooled_cases=pooled,global_dual_cells=cells_checked)

if __name__=='__main__':signal.alarm(590);print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),sort_keys=True,indent=2))
