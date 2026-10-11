"""Exact physical-gauge algebra; no exclusion follows from this checker alone."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def zero(value):assert not value.terms

def columns(layer,kind,cell):
 if kind=='cube':
  i,j,k=cell
  return (1,0,i,j,0,k) if layer==1 else (1,0,j,k,0,i)
 n,L=cell
 return (0,1,n,0,L,0) if layer==1 else (0,1,0,0,L,n)

def dual(layer,cells,eta,a,b,t):
 coeff=(eta,Poly(0),Poly(1),a,t,b) if layer==1 else (eta,2*eta,Poly(1),t,b,a)
 rows=[]
 for kind,cell in cells:
  col=columns(layer,kind,cell);form=sum((c*v for c,v in zip(col,coeff)),Poly(0))
  rows.append([list(map(F,col)),form*form])
 for j in range(6):
  pivot=next(i for i in range(j,len(rows)) if rows[i][0][j])
  rows[j],rows[pivot]=rows[pivot],rows[j];scale=1/rows[j][0][j]
  rows[j]=[[scale*v for v in rows[j][0]],scale*rows[j][1]]
  for i in range(len(rows)):
   if i==j:continue
   factor=rows[i][0][j]
   rows[i]=[[v-factor*w for v,w in zip(rows[i][0],rows[j][0])],rows[i][1]-factor*rows[j][1]]
 assert rows[6][0]==[F(0)]*6;zero(rows[6][1])
 return tuple(row[1] for row in rows[:6]),coeff

def mean(h,alpha,rho):return ((1-alpha)*h[0]+alpha*h[1],(1-rho)*h[2]+rho*h[3])
def Q(h):return h[0]*h[0]-h[1]*h[1]-h[2]*h[2]+h[3]*h[3]
def linear(h,fL,fH):return -fL*h[0]-(1-fL)*h[1]+fH*h[2]+(1-fH)*h[3]
def rnum(Z,h,s,p,q):
 return -9*p*q*Z+p*(2*(2*q-p)*(h[2]-h[5])+(2*p-q)*(s[2]-s[4]))+q*((2*q-p)*(h[4]-h[3])+2*(2*p-q)*(s[3]-s[5]))

def main():
 signal.alarm(540);started=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'pb_gauge_verification.json');args=ap.parse_args()
 alpha,rho,p,q,a,b=map(variable,range(6));S=p+q;L=3*q*S;source=json.loads((HERE/'remaining_cards.json').read_text());records=[];witness=None
 for row in source['cards']:
  eh,lh,order=row['context'];J,K=row['fiber'];epsilon,mark=row['pair'];t=(2*lh-1)*(J-eh+a*b-epsilon*a-mark*b);eta=eh+lh*t-a*b
  other=2*eh if eh==lh else (1 if order<0 else 2*lh)
  hard=[('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]+[('line',(eh,lh)),('line',(eh+1,lh)),('line',(other,1-lh))]
  hraw,hcoeff=dual(1,hard,eta,a,b,t);sraw,scoeff=dual(2,row['cells'],eta,a,b,t)
  for sign in (-1,1):
   als=alpha-sign*p;rhs=rho+sign*q;Ad=q*alpha+p*eta+p*rho*a;Sd=q*als*b+p*rhs*t
   T=S*(2*eta+2*rho*a+rhs*t)-2*Ad-Sd
   HA=(-3*q*Ad+p*T,L-3*q*Ad+p*T,L*eta-3*q*Ad-q*T,L*(eta+a)-3*q*Ad-q*T)
   HS=(-3*q*Sd+p*T,L*b-3*q*Sd+p*T,-3*q*Sd-q*T,L*t-3*q*Sd-q*T)
   ma=mean(HA,alpha,rho);ms=mean(HS,als,rhs)
   zero(q*ma[0]+p*ma[1]);zero(q*ms[0]+p*ms[1]);zero(2*(ma[1]-ma[0])+ms[1]-ms[0])
   fL=alpha-F(sign,3)*p;fH=rho+F(sign,3)*q;P=(1-fL)*(1-b)-eta+(1-fH)*(t-a)
   zero(linear(HS,fL,fH)-linear(HA,fL,fH)-L*P)
   gamma_h=-3*q*(2*Ad+Sd)+(2*p-q)*T;gamma_s=-3*q*(2*Ad+Sd)+(p-2*q)*T
   shifted=[]
   for raw,coeff,gamma,cells,layer in ((hraw,hcoeff,gamma_h,hard,1),(sraw,scoeff,gamma_s,row['cells'],2)):
    prices=tuple(L*L*v+2*L*gamma*c+(gamma*gamma if i<2 else 0) for i,(v,c) in enumerate(zip(raw,coeff)))
    for kind,cell in cells:
     col=columns(layer,kind,cell);rawform=sum((n*c for n,c in zip(col,coeff)),Poly(0))
     zero(sum((n*price for n,price in zip(col,prices)),Poly(0))-(L*rawform+gamma)**2)
    shifted.append(prices)
   Zraw=1-b*b+t*t-2*a*eta-a*a;Zphys=Q(HS)-Q(HA)
   raw=rnum(Zraw,hraw,sraw,p,q);physical=rnum(Zphys,shifted[0],shifted[1],p,q)
   correction=54*p*q**3*S*(Ad-Sd)*(1-a-2*t+2*b)+12*q*S**3*T*(-p*(1-b)+q*(t-a))
   zero(physical-L*L*raw-correction)
   records.append({'index':row['index'],'sign':sign,'physical_mode_gauges':2,'type_orthogonality':True,'charge_difference_invariant':True,'fourteen_shifted_dual_equalities':True,'correction_identity':True,'correction_identically_zero':not correction.terms})
   if row['index']==48 and sign==-1:
    point=(F(1,4),F(2,3),F(1,4),F(1,3),F(7,8),F(15,16));lv=L.evaluate(point);pv=point[2];qv=point[3]
    rv=raw.evaluate(point)/(3*pv*qv);ph=physical.evaluate(point)/(3*pv*qv*lv*lv);Pval=P.evaluate(point);X=F(2,5)
    witness={'profile_l_r_a0_b0_s':[4,3,1,2,-1],'angles':['7/8','15/16'],'X':'2/5','raw_R':str(rv),'physical_R':str(ph),'physical_minus_raw_R':str(ph-rv),'raw_D_S_minus_D_A':str(2*X*Pval+X*X*rv),'physical_D_S_minus_D_A':str(2*X*Pval+X*X*ph),'not_stationary_or_global_optimum':True}
    assert ph!=rv
 out={'status':'PASS_EXACT_PHYSICAL_GAUGE_IDENTITIES','signed_contexts':len(records),'identities':records,'illustrative_nonstationary_witness':witness,'scope':'Exact conversion algebra for a proposed use of historical PB inequality. No new support exclusion; no global theorem imported or Claude review received.','elapsed_seconds':time.monotonic()-started,'sha256':{'check_pb_gauges.py':sha256(Path(__file__).read_bytes()).hexdigest(),'remaining_cards.json':sha256((HERE/'remaining_cards.json').read_bytes()).hexdigest()}}
 args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':out['status'],'signed_contexts':len(records),'elapsed_seconds':out['elapsed_seconds'],'witness':witness},indent=2))
if __name__=='__main__':main()
