"""Exact Laplacian reconstruction independent of the certificate builder."""
from fractions import Fraction as F
from pathlib import Path
import json,sys

def solve(A,b):
 a=[list(row)+[v]for row,v in zip(A,b)];rank=0;pivots=[]
 for c in range(len(A)):
  p=next((i for i in range(rank,len(a))if a[i][c]),None)
  if p is None:continue
  a[rank],a[p]=a[p],a[rank];z=a[rank][c];a[rank]=[v/z for v in a[rank]]
  for i in range(len(a)):
   if i!=rank and a[i][c]:
    z=a[i][c];a[i]=[v-z*w for v,w in zip(a[i],a[rank])]
  pivots.append(c);rank+=1
 for row in a[rank:]:assert not any(row[:-1])and not row[-1]
 x=[F(0)]*len(A)
 for i,c in enumerate(pivots):x[c]=a[i][-1]
 assert all(sum(v*w for v,w in zip(row,x))==y for row,y in zip(A,b))
 return x,rank

def check_cells(cells,m,T,r):
 l=m-r;k,h=divmod(T*r,m);uL=F((T-k)*(m-h),T*l);uH=F(k*(m-h),T*r);marg={j:[[F(0)]*m for _ in range(T)]for j in(k,k+1)}
 for e,w in cells.items():
  assert len(e)==T and all(0<=i<m for i in e)and w>0;j=sum(i>=l for i in e);assert j in marg
  for t,i in enumerate(e):marg[j][t][i]+=w
 for t in range(T):
  for i in range(m):u=uH if i>=l else uL;assert marg[k][t][i]==u and marg[k+1][t][i]==1-u

def energy(cells,delta,m,T):
 size=m*T;A=[[F(T)if i==j else F(0)for j in range(size)]for i in range(size)]
 for e,w in cells.items():
  ids=[t*m+i for t,i in enumerate(e)]
  for i in ids:
   for j in ids:A[i][j]-=w
 b=sum(delta,[]);x,rank=solve(A,b);return sum(v*w for v,w in zip(x,b)),rank

def verify(rec):
 assert rec['schema']=='finite-causal/cyclic-replication-v1';m,T,r,q=rec['parameters'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r);fl=dl%1;fh=dh%1
 n=rec['integers'];assert len(n)==T and all(len(row)==m and all(isinstance(v,int)for v in row)for row in n)
 delta=[[F(v)-(fh if i>=l else fl)for i,v in enumerate(row)]for row in n];assert delta==[[F(v)for v in row]for row in rec['delta']]
 assert all(sum(row)==0 for row in delta)and sum(sum(row[l:])for row in delta)==0
 cells={tuple(e):F(w)for e,w in rec['cells']};assert len(cells)==len(rec['cells']);check_cells(cells,m,T,r);E,rank=energy(cells,delta,m,T)
 seed=rec['seed'];assert seed['q']==q and q>=2*m*T;allm=[[0]*m for _ in range(T)];lower=[[0]*m for _ in range(T)];seen=set()
 for e,w in seed['cells']:
  assert tuple(e)not in seen and isinstance(w,int)and w>0;seen.add(tuple(e));assert len(e)==T and all(0<=i<m for i in e);j=sum(i>=l for i in e);assert j in(k,k+1)
  for t,i in enumerate(e):allm[t][i]+=w;lower[t][i]+=w*(j==k)
 for t in range(T):
  for i in range(m):assert allm[t][i]==q+int(i>=l)and lower[t][i]-(dh if i>=l else dl)==delta[t][i]
 def idx(c,i):return c*l+i if i<l else T*l+c*r+i-l
 M=m*T;R=r*T;big=[[F(0)]*M for _ in range(T)];B={}
 for c in range(T):
  for t in range(T):
   for i in range(m):big[t][idx(c,i)]=delta[(t+c)%T][i]
  for e,w in cells.items():B[tuple(idx(c,e[(t+c)%T])for t in range(T))]=w
 check_cells(B,M,T,R);direct,direct_rank=energy(B,big,M,T);assert direct==T*E
 before=direct;energies=[]
 for step in rec['steps']:
  t=step['mode'];i,j=step['vertices'];theta=F(step['theta']);assert 0<=t<T and 0<=i<M and 0<=j<M and(i>=T*l)==(j>=T*l)
  gap=big[t][i]-big[t][j];assert gap>=2 and theta==1/gap
  perm={}
  for e,w in B.items():
   f=list(e);f[t]=j if e[t]==i else i if e[t]==j else e[t];f=tuple(f);perm[f]=perm.get(f,F(0))+w
  B={e:(1-theta)*B.get(e,F(0))+theta*perm.get(e,F(0))for e in B.keys()|perm.keys()}
  big[t][i]-=1;big[t][j]+=1;check_cells(B,M,T,R);after,_=energy(B,big,M,T);assert after<=before;energies.append(str(after));before=after
 final=[[big[t][i]+(fh if i>=T*l else fl)for i in range(M)]for t in range(T)];assert final==rec['final_integers'] and all(v in(0,1)for row in final for v in row)
 assert all(sum(row[T*l:])==T*r*fh and sum(row[:T*l])==T*l*fl for row in final)
 N=sum(v*v for row in delta for v in row);N0=T*(l*fl*(1-fl)+r*fh*(1-fh));assert N>N0 and sum(v*v for row in big for v in row)==T*N0
 reference=json.loads((Path(__file__).resolve().parents[2]/rec['optimal_energy_reference']).read_text())['cases'][0];assert reference['parameters']==[M,T,R]and F(rec['final_profile_optimal_energy'])==F(reference['energy'])<=before
 return dict(status='PASS',source_energy=str(E),direct_sum_energy=str(direct),original_rank=rank,direct_sum_rank=direct_rank,energies_after_transfers=energies,transfers=len(rec['steps']),source_norm_excess=str(N-N0),final_norm_excess='0',final_coupling_cells=len(B),final_profile_optimal_energy=rec['final_profile_optimal_energy'])
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
