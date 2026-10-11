"""Motivated cube001 square-mass correction on remaining high charts."""
from fractions import Fraction as F
from pathlib import Path
import json,signal,time
from mass_model import source,ROOT,plus,scaled
from polynomial_exact import divide_linear
from certificate_tools import chart_certificate

def main():
 signal.alarm(540);start=time.monotonic();rows=[];domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
 for s,ids,kappa in [(-1,[7,8,9],F(4)),(1,list(range(4)),F(10))]:
  d=next(d for d in domains if d['s']==s and d['triangle']=='high' and d['event']=='p01' and d['ordering']=='A<B');m=source(s,'high');poly,rem=divide_linear(plus(m['critical'],scaled(m['correctors']['cube001'],kappa)),2,3);assert not rem
  for j in ids:
   vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]];cert=chart_certificate(poly,vs,F(1,3),F(1),False);row=dict(s=s,simplex=j,mass='cube001',coefficient=str(kappa),certificate=cert);rows.append(row);print(s,j,cert['strict_for_positive_sizes_and_strict_ratio'],cert['negative_count'],flush=True)
   Path(__file__).with_suffix('.json').write_text(json.dumps(dict(records=rows,elapsed_seconds=time.monotonic()-start,scope='Construction-only continuous certificate attempt, kappa motivated by exact terminal inequalities.'),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
