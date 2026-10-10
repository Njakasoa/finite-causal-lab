"""Independent EP checker plus arithmetic, RP applicability and integer seeds."""
from fractions import Fraction as F
from pathlib import Path
from math import lcm
import json,sys
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT))
from experiments.round27.verify_exchangeable import verify as verify_ep

def verify(data):
 assert data['schema']=='finite-causal/global-replication-v1'
 ep=verify_ep(dict(schema='finite-causal/exchangeable-sectors-v1',cases=data['cases']));out=[]
 for rec in data['cases']:
  m,T,r=rec['parameters'];q=rec['cp_q'];l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T);dl=F((T-k)*a,T*l);dh=F(k*a,T*r);fl=dl%1;fh=dh%1
  assert 0<k<T-1 and fl!=fh and (k*a)%T==0 and (r*fh).denominator==(l*fl).denominator==1
  assert rec['marked']==[int(r*fh),int(l*fl)]
  delta=[[F(x)for x in row]for row in rec['delta']];assert len(delta)==T and all(len(row)==m for row in delta)and all(row==delta[0]for row in delta)
  for row in delta:
   assert sorted(row[:l])==sorted([1-fl]*int(l*fl)+[-fl]*int(l*(1-fl)))
   assert sorted(row[l:])==sorted([1-fh]*int(r*fh)+[-fh]*int(r*(1-fh)))
  N=T*(l*fl*(1-fl)+r*fh*(1-fh));D=F(0)
  for j,mass in [(k,m-h),(k+1,h)]:f=((T-j)*dl+j*dh)%1;D+=mass*f*(1-f)
  assert N==F(rec['N0']) and D==F(rec['D']) and F(rec['arithmetic_bound'])==N*N/(T*N-D)
  p=F(r,m);beta=F(h,m);c=T*p*(1-p)/(T*T*p*(1-p)-beta*(1-beta));E=F(rec['energy']);C=c*c*E/(2*m);assert C==F(rec['coefficient'])and E>=F(rec['arithmetic_bound'])
  period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator);assert period==rec['period']
  sq=rec['seed']['q'];assert sq>=2*m*T and(sq-q)%period==0
  aa=(m-h)*sq+r*(k+1-T);ddl=F((T-k)*aa,T*l);ddh=F(k*aa,T*r);allm=[[0]*m for _ in range(T)];lower=[[0]*m for _ in range(T)];seen=set()
  for e,w in rec['seed']['cells']:
   assert tuple(e)not in seen and isinstance(w,int)and w>0 and len(e)==T and all(0<=i<m for i in e);seen.add(tuple(e));j=sum(i>=l for i in e);assert j in(k,k+1)
   for t,i in enumerate(e):allm[t][i]+=w;lower[t][i]+=w*(j==k)
  for t in range(T):
   for i in range(m):assert allm[t][i]==sq+int(i>=l)and lower[t][i]-(ddh if i>=l else ddl)==delta[t][i]
  out.append(dict(parameters=[m,T,r,q],energy=str(E),coefficient=str(C),strictly_above_AC=E>F(rec['arithmetic_bound']),seed_q=sq))
 return dict(status='PASS',global_values_conditional_on_RP_proof=out,ep=ep)
if __name__=='__main__':print(json.dumps(verify(json.loads(Path(sys.argv[1]).read_text())),indent=2,sort_keys=True))
