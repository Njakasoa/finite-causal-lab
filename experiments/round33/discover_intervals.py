from fractions import Fraction as F
import signal
signal.alarm(470)

def case(m,T,r,q):
 l=m-r;k,h=divmod(T*r,m);c=m-h;a=c*q+r*(k+1-T)
 f=F((T-k)*a,T*l)%1;g=F(k*a,T*r)%1
 N=T*(l*f*(1-f)+r*g*(1-g));D=F(0);lo=hi=F(0);rows=[]
 for j,b in [(k,c),(k+1,h)]:
  if not b:continue
  mu=(T-j)*f+j*g;d=int(mu);tau=mu-d;x=(T-j)*f
  L0=max(0,d-j);U0=min(T-j,d);L1=max(0,d+1-j);U1=min(T-j,d+1)
  vl=max(tau*L1,x-(1-tau)*U0);vh=min(tau*U1,x-(1-tau)*L0)
  lo+=b*(vl-x*tau);hi+=b*(vh-x*tau);D+=b*tau*(1-tau)
  rows.append((j,b,vl<=vh))
 target=T*l*f*(1-f)*D/N if N else F(0)
 return dict(params=[m,T,r,q],fractions=[str(f),str(g)],rep=(r*g).denominator==1,bounds=[str(lo),str(target),str(hi)],AC=all(z[2]for z in rows)and lo<=target<=hi,energy=str(N*N/(T*N-D))if N else '0')
for p in [(8,3,5,19),(22,3,8,29),(14,3,5,93),(7,3,3,5),(8,5,3,53),(5,3,2,4)]:print(case(*p))
for T in range(3,9):
 found=None
 for m in range(3,25):
  for r in range(1,m):
   for q in range(1,50):
    z=case(m,T,r,q)
    if z['rep']and not z['AC']:found=z;break
   if found:break
  if found:break
 print('first_failure',T,found)
