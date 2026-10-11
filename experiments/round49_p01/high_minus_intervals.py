"""Exact continuous coefficient intervals for the three residual high-minus charts."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from mass_model import source,ROOT
from terminal_correctors import interval
from polynomial_exact import divide_linear
from certificate_tools import interval_lambda
from bernstein_exact import affine_integer,integer_to_bernstein

def main():
 signal.alarm(540);start=time.monotonic();m=source(-1,'high');forms=[]
 for raw in [m['critical'],m['correctors']['line11']]:
  poly,rem=divide_linear(raw,2,3);assert not rem
  forms.append(interval_lambda(poly,F(1,3),F(1)))
 d=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='high' and d['event']=='p01' and d['ordering']=='A<B');rows=[]
 for j in [7,8,9]:
  vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]];converted=[]
  for poly in forms:
   power,a=affine_integer(poly,vs,17);coeff,b=integer_to_bernstein(power,17,7);converted.append((coeff,a*b))
  (c,cs),(h,hs)=converted;row=dict(simplex=j,interval=interval(c,h,cs,hs));rows.append(row);print(row,flush=True)
  Path(__file__).with_suffix('.json').write_text(json.dumps(dict(records=rows,elapsed_seconds=time.monotonic()-start,scope='Exact coefficient feasibility, not an independently checked certificate.'),indent=2)+'\n')
if __name__=='__main__':main()
