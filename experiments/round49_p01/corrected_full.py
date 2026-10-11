"""Motivated 3/2 quadratic line11 correction on two failed p01 charts."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,time
from mass_model import source,plus,scaled,ROOT
from polynomial_exact import divide_linear
from certificate_tools import chart_certificate

def main():
 signal.alarm(540);start=time.monotonic();rows=[];domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
 for triangle in ('low','high'):
  d=next(d for d in domains if d['s']==-1 and d['triangle']==triangle and d['event']=='p01' and d['ordering']=='A<B');m=source(-1,triangle)
  raw=plus(m['critical'],scaled(m['correctors']['line11'],F(3,2)));poly,rem=divide_linear(raw,2,3);assert not rem
  for j in range(len(d['simplices'])):
   vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]];cert=chart_certificate(poly,vs,F(1,3),F(1),False)
   rows.append(dict(s=-1,triangle=triangle,simplex=j,corrector='-NX mass11_numerator',coefficient='3/2',certificate=cert));print(triangle,j,cert['strict_for_positive_sizes_and_strict_ratio'],cert['negative_count'],flush=True)
   Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Construction-only corrected full domains; critical plus a physically nonpositive quadratic mass constraint.',records=rows,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
