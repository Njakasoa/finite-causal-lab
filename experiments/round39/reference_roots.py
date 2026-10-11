"""Exact isolating boxes followed by midpoint diagnostics, never certificates."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys
from reference_reduction import run,p

def price_bounds(words,lam,nu):
 y=1-lam*nu;low=[];high=[]
 for word in words:
  if word[-1]>=6:
   # One low A and one high A means cube; two high A means line.
   cube=any(i<2 for i in word[:2])
  else:cube=False
  if cube:
   i=next(k-2 for k in word[:2]if k>=2);j=next(k for k in word[:2]if k<2);k=word[-1]-6
   (low if i else high).append(lam*(j+k))
  else:
   n=sum(i==3 for i in word[:2]);k=word[-1]-4;t=lam*(y+nu*k)
   if n==0:high.append(t)
   elif n==1:low.append(t);high.append(t+lam*lam)
   else:low.append(t+lam*lam)
 return max(low,default=F(-100)),min(high,default=F(100))

def main(pars):
 rows=[];base=run(pars);l,r,a,b,s=pars;t1=F(2*l-r,3)
 M0,_,_=p.matrices(*pars);M1,_,_=p.matrices(*pars,theta=1);Me,_,_=p.matrices(*pars,eta=1)
 dt=[[M1[i][j]-M0[i][j]for j in range(5)]for i in range(5)];de=[[Me[i][j]-M0[i][j]for j in range(5)]for i in range(5)]
 for index,row in enumerate(base['rows']):
  if row['status']!='rational_affine_representative':continue
  red=row['reduction'];boxes=p.isolate(red['critical'],bits=36)
  if boxes is None:rows.append(dict(phase=index,status='identically_zero_critical'));continue
  for lo,hi in boxes:
   lam=(lo+hi)/2;D=p.evaluate(red['D'],lam);xn=p.evaluate(red['X_numerator'],lam);un=p.evaluate(red['U_numerator'],lam)
   if not D or not xn:rows.append(dict(phase=index,box=[lo,hi],status='singular_midpoint'));continue
   x=xn/D;nu=un/xn;v=[x,x*(1-lam*nu),lam*x,nu*x,x];M=red['matrix'];b5=red['linear']
   theta=(sum(M[1][j]*v[j]for j in range(5))-b5[1])/(t1*x)
   Mt=[[M[i][j]+theta*dt[i][j]for j in range(5)]for i in range(5)]
   eta=(b5[4]-sum(Mt[4][j]*v[j]for j in range(5)))/(t1*x)
   Mc=[[Mt[i][j]+eta*de[i][j]for j in range(5)]for i in range(5)]
   residual=[sum(Mc[i][j]*v[j]for j in range(5))-b5[i]for i in range(5)]
   _,_,cells=p.matrices(*pars,theta=theta,eta=eta)
   masses=[cell[2]for cell in cells if cell[0]==1]+[F(2*r-l,3)*w for w in row['weights']]
   price=price_bounds(row['words'],lam,nu)
   domain=0<lam<1 and 0<nu<1 and x>0
   good=domain and min(masses)>=0 and price[0]<=price[1] and x<=F(1,2)
   rows.append(dict(phase=index,box=[lo,hi],lambda_midpoint=lam,nu_midpoint=nu,x_midpoint=x,theta_midpoint=theta,eta_midpoint=eta,minimum_mass=min(masses),price_bounds=price,residual_midpoint=residual,midpoint_candidate=good,scope='midpoint diagnostics only'))
 return dict(parameters=pars,scope='root boxes and midpoint diagnostics only; no global algebraic certificate',roots=rows,candidate_count=sum(r.get('midpoint_candidate',False)for r in rows))
if __name__=='__main__':
 signal.alarm(470);pars=tuple(map(int,sys.argv[2:]))if len(sys.argv)>2 else(15,25,2,23,1);doc=main(pars);Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n');print('roots',len(doc['roots']),'midpoint candidates',doc['candidate_count'])
