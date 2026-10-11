"""Construct rational saddle witnesses in the certified rare/rare regime."""
from fractions import Fraction as F
from pathlib import Path
import sys,json,signal
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'round36'))
from v_projection import projected
from outer_candidate import matrix

def encode(v):
 if isinstance(v,F):return str(v)
 if isinstance(v,(list,tuple)):return [encode(x)for x in v]
 if isinstance(v,dict):return {k:encode(x)for k,x in v.items()}
 return v

def gauge(v,l,r,a,b,s):
 x,y,z,u,w=v;m=l+r
 P=l*r*(y-a*x/l+b*z/r+(a-s)*u/l-(b+s)*w/r)/(3*m)
 A0=-(P+a*x)/l;H0=(P-b*z)/r;S0=(2*P-(a-s)*u)/l;R0=(-2*P-(b+s)*w)/r
 return [A0,A0+x,H0,H0+z,S0,S0+u,R0,R0+w]

def construct(parameters):
 l,r,a,b,s=map(F,parameters);m=l+r;c=2*l-r;h=2*r-l
 f=(a-s/3)/l;g=(b+s/3)/r
 assert c>0 and h>0 and 2*f+g<=1 and f+2*g<=1
 pop=[2*(l-a),2*a,2*(r-b),2*b,l-a+s,a-s,r-b-s,b+s];assert min(pop)==0 and sum(v==0 for v in pop)==1
 al,ro,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
 L1,U1=max(F(0),4*al+rhs-1),min(4*al,2-2*ro-2*als)
 L2,U2=max(F(0),4*ro+als-1),min(4*ro,2-2*al-2*rhs)
 M,bvec,_=matrix(U1,parameters);switch=U1+2*ro+2*als-2
 M[2][3]+=c*switch/3;M[3][2]+=c*switch/3
 vp=projected(parameters)[0]
 lo=sum(M[1][j]*vp[j]for j in range(5))-bvec[1]
 hi=lo+c*vp[0]*(U1-L1)/3+h*vp[2]*(U2-L2)/3
 assert all(sum(M[i][j]*vp[j]for j in range(5))==bvec[i]for i in (0,2,3,4))
 diag=dict(intervals=[[L1,U1],[L2,U2]],residual_range=[lo,hi])
 L1,U1=map(F,diag['intervals'][0]);L2,U2=map(F,diag['intervals'][1]);lo,hi=map(F,diag['residual_range'])
 assert lo<=0<=hi
 theta=-lo/(hi-lo)if hi!=lo else F(0)
 t=(1-theta)*U1+theta*L1;tp=(1-theta)*L2+theta*U2
 al,ro,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
 v,coeff=projected(parameters);p=gauge(v,l,r,a,b,s)
 cells=[]
 def add(layer,As,S,mass):
  counts=[0]*8
  for index in As:counts[index]+=1
  counts[4+S]+=1
  cells.append(dict(layer=layer,counts=counts,weight=mass*(c if layer==1 else h)/3))
 for As,S,mass in [([0,2],0,2-t-2*ro-2*als),([1,2],0,t),([0,3],0,2*ro),([0,2],1,2*als),([0,0],2,1-4*al+t-rhs),([1,0],2,4*al-t),([0,0],3,rhs)]:add(1,As,S,mass)
 for As,S,mass in [([0,2],2,2-2*al-tp-2*rhs),([1,2],2,2*al),([0,3],2,tp),([0,2],3,2*rhs),([2,2],0,1-4*ro+tp-als),([3,2],0,4*ro-tp),([2,2],1,als)]:add(2,As,S,mass)
 delta=[-f,1-f,-g,1-g,-f,1-f,-g,1-g]
 energy=sum(pop[i]*delta[i]*p[i]for i in range(8))
 formula=3*(l*f*(1-f)**2+r*g*(1-g)**2)/2+(s*(g-f)*coeff['C1']+3*l*r*(g-f)*(1-f-g)*coeff['C2'])/2
 assert energy==formula
 duals=[]
 for layer,B in [(1,p[0]+p[2]+p[4]),(2,p[0]+p[2]+p[6])]:
  gaps=[F(0),v[0],F(0),v[2],F(0),v[3],F(0),v[4]]
  duals.append([B*B/3+2*B*d+d*d for d in gaps])
 return dict(parameters=parameters,regime='rare',populations=pop,potential=p,contrasts=v,intervals=[[L1,U1],[L2,U2]],residuals=[lo,hi],theta=theta,tau=t,tau_prime=tp,cells=cells,duals=duals,energy=energy,energy_formula=formula)

def complement(case):
 l,r,a,b,s=case['parameters'];out=dict(case)
 perm=(1,0,3,2,5,4,7,6)
 out['parameters']=[l,r,l-a,r-b,-s];out['regime']='dense'
 out['populations']=[case['populations'][i]for i in perm]
 out['potential']=[-case['potential'][i]for i in perm]
 out['cells']=[dict(layer=row['layer'],counts=[row['counts'][i]for i in perm],weight=row['weight'])for row in case['cells']]
 out['duals']=[[v[i]for i in perm]for v in case['duals']]
 out['complement_of']=case['parameters']
 for name in ('contrasts','intervals','residuals','theta','tau','tau_prime','energy_formula'):out.pop(name)
 return out
if __name__=='__main__':
 signal.alarm(470)
 rare=[construct(p)for p in ([3,4,1,1,1],[5,3,1,1,-1])]
 cases=rare+[complement(rare[0])]
 doc=dict(schema='finite-causal/rare-boundary-witness/v1',scope='finite controls with one absent singleton category; universal boundary proof separate',cases=cases)
 dest=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('optimal_witness.json')
 dest.write_text(json.dumps(encode(doc),indent=2,sort_keys=True)+'\n')
 print(json.dumps(dict(status='PASS',energies=[str(x['energy'])for x in cases])))
