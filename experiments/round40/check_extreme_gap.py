"""Independent pair model and direct combinatorial Bernstein check of gap."""
from pathlib import Path
from fractions import Fraction as F
from math import comb,factorial
from hashlib import sha256
from itertools import product
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,scaled
from bernstein_exact import affine_integer,integer_to_bernstein
from extreme_gap_cut import interval_substitute
from check_domains import audit

def direct_bernstein(power,n,m):
 """b_beta,j = sum a_k,t (beta)_k/(n)_{|k|} C(j,t)/C(m,t)."""
 result={}
 for beta in product(range(n+1),repeat=4):
  if sum(beta)>n:continue
  for j in range(m+1):
   value=F(0)
   for k,a in power.items():
    if k[4]>j or any(x>y for x,y in zip(k[:4],beta)):continue
    numerator=factorial(n-sum(k[:4]));denominator=factorial(n)
    for x,y in zip(k[:4],beta):numerator*=factorial(y)//factorial(y-x)
    value+=F(a*numerator*comb(j,k[4]),denominator*comb(m,k[4]))
   if value:result[beta+(j,)]=value
 return result

def main():
 signal.alarm(550);parser=argparse.ArgumentParser();parser.add_argument('--output-dir',type=Path,default=ROOT/'experiments/round40');args=parser.parse_args();start=time.monotonic();records=[];rejected=[]
 domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains']
 for s in (-1,1):
  domain=next(d for d in domains if d['event']=='twoA' and d['s']==s);audit(domain)
  model=full_model(s,'high','A<B','twoA')
  gap=plus(model['NU'],scaled(model['NX'],-1))
  poly=interval_substitute(gap,F(1,4),F(1))
  n=max(sum(k[:4]) for k in poly);m=max(k[4] for k in poly);assert (n,m)==(7,3)
  vertices=[tuple(map(F,v)) for v in domain['vertices']]
  power,scale=affine_integer(poly,vertices,n);coeff,bs=integer_to_bernstein(power,n,m)
  independent=direct_bernstein(power,n,m)
  assert independent=={k:F(v,bs) for k,v in coeff.items()},'direct Bernstein identity'
  assert all(v>=0 for v in independent.values())
  finite=[i for i,v in enumerate(vertices) if v[2]+v[3]>0]
  for i in finite:
   beta=[0]*4
   if i:beta[i-1]=n
   assert all(independent.get(tuple(beta)+(j,),0)>0 for j in range(m+1)),'strict finite vertex, including interval endpoints'
  raw=json.dumps({'s':s,'lambda_interval':['1/4','1'],'degree':[n,m],'coefficients':[(k,str(v/scale)) for k,v in sorted(independent.items())]},sort_keys=True,separators=(',',':'))+'\n'
  (args.output_dir/f'gap_certificate_s{s}.json').write_text(raw)
  altered=dict(coeff);key=next(iter(altered));altered[key]+=1
  assert independent!={k:F(v,bs) for k,v in altered.items()};rejected.append(f'coefficient changed s{s}')
  assert independent!={k:F(v,bs+1) for k,v in coeff.items()};rejected.append(f'scale changed s{s}')
  records.append(dict(s=s,parameter_degree=n,lambda_degree=m,basis_count=comb(n+4,4)*(m+1),positive_count=len(independent),finite_vertices=finite,sha256=sha256(raw.encode()).hexdigest()))
  print(records[-1],flush=True)
 result=dict(status='PASS',scope='Strict NU-NX>0 for twoA support on lambda in[1/4,1], positive finite populations; model and domain independently reconstructed',records=records,mutations_rejected=rejected,elapsed_seconds=time.monotonic()-start)
 (args.output_dir/'extreme_gap_verification.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
