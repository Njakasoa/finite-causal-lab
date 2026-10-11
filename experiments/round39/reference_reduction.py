"""Independent reference for soft phase Schur reduction using frozen CH38 matrix.

This imports the previously verified CH model, not the new TP39 constructor.
Root boxes/midpoint diagnostics are not algebraic saddle certificates.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round38_central import model as p

def affine_solve(matrix,rhs):
 a=[[F(x)for x in row]+[F(y)]for row,y in zip(matrix,rhs)];rows=len(a);cols=len(a[0])-1;k=0;pivots=[]
 for j in range(cols):
  i=next((i for i in range(k,rows)if a[i][j]),None)
  if i is None:continue
  a[k],a[i]=a[i],a[k];v=a[k][j];a[k]=[x/v for x in a[k]]
  for i in range(rows):
   if i!=k:
    v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[k])]
  pivots.append(j);k+=1
  if k==rows:break
 if any(not any(row[:cols])and row[-1]for row in a):return None
 solution=[F(0)]*cols
 for i,j in enumerate(pivots):solution[j]=a[i][-1]
 return solution

def phase(l,r,a,b,s,lam,nu,price):
 al,ro,als,rhs=F(a,l),F(b,r),F(a-s,l),F(b+s,r)
 jk=[(0,0),(1,0),(0,1)]if al+rhs<=1 else[(1,0),(0,1),(1,1)]
 cols=[];words=[]
 for j,k in jk:
  candidates=[0]if price<lam*(j+k)else[1]if price>lam*(j+k)else[0,1]
  for i in candidates:
   cols.append([1,0,i,j,k,0]);words.append((2+i,j,6+k))
 y=1-lam*nu
 for k in (0,1):
  costs=[lam*lam*(n==2)+lam*y*n+lam*nu*n*k-price*n for n in range(3)];value=min(costs)
  for n in range(3):
   if costs[n]==value:
    cols.append([0,1,n,0,0,k]);words.append(tuple([3]*n+[2]*(2-n)+[4+k]))
 weights=affine_solve(list(zip(*cols)),[F(2),F(1),4*ro,2*al,2*rhs,als])
 return words,weights

def reduction(pars,words,weights):
 l,r,a,b,s=pars;M,b5,cells=p.matrices(*pars)
 raw=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),(0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
 for layer,counts,weight,row in cells:
  if layer==2:
   for i,j in product(range(5),repeat=2):M[i][j]+=weight*row[i]*row[j]
 for word,weight in zip(words,weights):
  row=[sum(raw[k][i]for k in word)for i in range(5)];weight*=F(2*r-l,3)
  for i,j in product(range(5),repeat=2):M[i][j]-=weight*row[i]*row[j]
 R=[[F(1)],[F(1)],[F(0),F(1)],[F(0)],[F(1)]]
 T=[[F(0)],[F(0),F(-1)],[F(0)],[F(1)],[F(0)]]
 def form(u,v):return p.add(*[p.scale(p.mul(u[i],v[j]),M[i][j])for i,j in product(range(5),repeat=2)])
 k11,k12,k22=form(R,R),form(R,T),form(T,T)
 b1=p.add(*[p.scale(R[i],b5[i])for i in range(5)]);b2=p.add(*[p.scale(T[i],b5[i])for i in range(5)])
 det=p.add(p.mul(k11,k22),p.scale(p.mul(k12,k12),-1))
 numerator=p.add(p.mul(b1,b1,k22),p.scale(p.mul(b1,b2,k12),-2),p.mul(b2,b2,k11))
 critical=p.add(p.mul(p.derivative(numerator),det),p.scale(p.mul(numerator,p.derivative(det)),-1))
 assert len(critical)<=7
 xn=p.add(p.mul(k22,b1),p.scale(p.mul(k12,b2),-1));un=p.add(p.mul(k11,b2),p.scale(p.mul(k12,b1),-1))
 return dict(matrix=M,linear=b5,K=[k11,k12,k22],b=[b1,b2],D=det,N=numerator,critical=critical,X_numerator=xn,U_numerator=un)

def run(pars):
 rows=[]
 for lam,nu in ((F(1,3),F(2,3)),(F(2,3),F(1,3))):
  y=1-lam*nu;events=sorted({F(0),lam,2*lam,lam*y,lam*(y+lam),lam*(y+nu),lam*(y+nu+lam)})
  probes=[('event',q)for q in events]+[('open',(q+t)/2)for q,t in zip(events,events[1:])]
  for kind,price in probes:
   words,weights=phase(*pars,lam,nu,price)
   row=dict(reference=[lam,nu],kind=kind,price=price,words=words)
   if weights is None:row['status']='margin_inconsistent'
   else:
    row.update(status='rational_affine_representative',weights=weights,negative_representative=any(w<0 for w in weights),reduction=reduction(pars,words,weights))
   rows.append(row)
 return dict(parameters=pars,scope='reference rational Schur reduction only; representative may be signed; not a saddle or universal exclusion',rows=rows)
if __name__=='__main__':
 signal.alarm(470);pars=tuple(map(int,sys.argv[2:]))if len(sys.argv)>2 else(15,25,2,23,1)
 doc=run(pars);Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');print('phase records',len(doc['rows']),'consistent',sum(r['status']=='rational_affine_representative'for r in doc['rows']))
