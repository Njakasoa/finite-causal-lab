"""Independent reconstruction of p01 order gap and exhaustive zero-face check."""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
from hashlib import sha256
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round39_central'));sys.path.insert(0,str(ROOT/'experiments/round40'))
from symbolic_reduction import cleared,inverse_reduction
from polynomial_exact import plus,scaled,times,variable
from bernstein_exact import affine_integer,integer_to_bernstein
from extreme_gap_cut import interval_substitute
from check_extreme_gap import direct_bernstein

def check_zero_faces(coeff,n,vertices,endpoint):
 positive=[]
 for key,value in coeff.items():
  assert value>0
  if endpoint and key[4]:continue
  exponents=(n-sum(key[:4]),)+key[:4]
  positive.append({i for i,v in enumerate(exponents) if v})
 zero=[]
 for size in range(1,6):
  for ids in combinations(range(5),size):
   if any(support<=set(ids) for support in positive):continue
   excluded=[]
   for name,f in [('p',lambda v:v[2]),('q',lambda v:v[3]),('2p-q',lambda v:2*v[2]-v[3]),('2q-p',lambda v:2*v[3]-v[2])]:
    if all(f(vertices[i])==0 for i in ids):excluded.append(name)
   assert excluded,'physical zero face'
   zero.append(dict(vertices=list(ids),excluded=excluded))
 return [x for x in zero if not any(set(x['vertices'])<set(y['vertices']) for y in zero)]

def main():
 signal.alarm(550);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=ROOT/'experiments/round41/order_gap_verification.json');args=parser.parse_args();start=time.monotonic();rows=[]
 domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
 report=json.loads((ROOT/'experiments/round41_central/interval_order_gap_1_3_1_sNone_None_o1_limitNone.json').read_text())
 assert report['parameters']['lower']=='1/3' and report['parameters']['upper']=='1'
 assert report['parameters']['poly']=='order_gap' and report['parameters']['orientation']==1
 for domain in domains:
  if domain['event']!='p01' or domain['ordering']!='A>B':continue
  ref=next(d for d in report['domains'] if (d['s'],d['triangle'])==(domain['s'],domain['triangle']))
  model=inverse_reduction(cleared('1000','A>B',domain['triangle'],domain['phase'],domain['s']))
  gap=interval_substitute(plus(model['NU'],scaled(times(variable(4),model['NX']),-1)),F(1,3),F(1))
  n=max(sum(k[:4]) for k in gap);m=max(k[4] for k in gap);assert (n,m)==(7,4)
  for i,simplex in enumerate(domain['simplices']):
   vertices=[tuple(map(F,domain['vertices'][j])) for j in simplex]
   power,scale=affine_integer(gap,vertices,n);prod,bs=integer_to_bernstein(power,n,m)
   coeff=direct_bernstein(power,n,m);assert coeff=={k:F(v,bs) for k,v in prod.items()}
   assert all(v>0 for v in coeff.values())
   source=ref['charts'][i];assert source['simplex']==i and source['negative_count']==0 and source['positive_count']==len(coeff)
   faces=check_zero_faces(coeff,n,vertices,False);ends=check_zero_faces(coeff,n,vertices,True)
   for ours,theirs in ((faces,source['interior_zero_faces']),(ends,source['lower_endpoint_zero_faces'])):
    assert {tuple(x['vertices']):x['excluded'] for x in ours}=={tuple(x['vertices']):x['excluded_by_strict_size_or_ratio'] for x in theirs}
   digest=sha256(''.join(str(k)+':'+str(v/scale)+'\n' for k,v in sorted(coeff.items())).encode()).hexdigest()
   rows.append(dict(s=domain['s'],triangle=domain['triangle'],simplex=i,basis_count=1650,positive_count=len(coeff),coefficient_sha256=digest,interior_zero_faces=faces,lower_endpoint_zero_faces=ends))
  print(domain['s'],domain['triangle'],'PASS',len(domain['simplices']),flush=True)
 assert len(rows)==112
 result=dict(status='PASS',scope='Strict NU-lambda*NX>0 on p01/A>B for lambda in[1/3,1), finite sizes and c,h>0; includes singular stationarity obstruction',charts=rows,coefficients_checked=112*1650,elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
