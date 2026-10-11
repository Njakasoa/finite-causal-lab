"""Motivated scalar critical and ST-obstruction representations."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import sys,json,time,signal
from scalar_model import source,ROOT,plus,times,scaled,variable,constant
from polynomial_exact import divide_linear
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate

def exact_st(poly):
 p,q=variable(2),variable(3);T=plus(p,q);R=plus(p,scaled(q,4));degree=max(k[4] for k in poly);out={}
 def power(v,n):
  z=constant(1)
  for _ in range(n):z=times(z,v)
  return z
 for k,v in poly.items():
  for j in range(k[4]+1):
   part=times({k[:4]+(j,):v*comb(k[4],j)},power(T,k[4]-j),power(scaled(q,3),j),power(R,degree-k[4]));out=plus(out,part)
 return out

def main():
 signal.alarm(540);start=time.monotonic();rows=[]
 for d in json.loads((ROOT/'experiments/round50_collision/domains.json').read_text())['domains']:
  m=source(d['s']);vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][0]]
  for name,st in [('J',False),('C',True),('J',True)]:
   poly,rem=divide_linear(m[name],2,3);assert not rem
   if st:poly=exact_st(poly)
   cert=chart_certificate(poly,vs,F(0) if st else F(1,3),F(1),st)
   row=dict(s=d['s'],form=name,exact_st=st,certificate=cert);rows.append(row);print(d['s'],name,st,cert['strict_for_positive_sizes_and_strict_ratio'],cert['negative_count'],flush=True)
   Path(__file__).with_suffix('.json').write_text(json.dumps(dict(records=rows,elapsed_seconds=time.monotonic()-start,scope='Representative exact coefficient diagnostics; exact ST map includes lower endpoint lambda=T/(p+4q).'),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
