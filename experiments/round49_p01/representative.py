"""Motivated representative reverse-critical checks for p01/A<B."""
from pathlib import Path
from fractions import Fraction as F
import sys,json,signal,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round46'))
from reverse_projection import reverse,full_model,plus,times,scaled,strip_positive_size,chart_certificate

def main():
 signal.alarm(540);start=time.monotonic();out=[]
 domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p01' and d['ordering']=='A<B' and (d['s'],d['triangle'])!= (1,'low')]
 for d in domains:
  m=full_model(d['s'],d['triangle'],'A<B','p01');v=reverse(m);raw=scaled(plus(times(v['NZ'],v['R'][1]),scaled(times(v['NX'],v['R'][3]),-1)),2)
  poly,factors=strip_positive_size(raw);j=0;vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]]
  c=chart_certificate(poly,vs,F(1,3),F(1),False)
  out.append(dict(s=d['s'],triangle=d['triangle'],simplex=j,vertex_indices=d['simplices'][j],positive_size_factors=factors,certificate=c))
  print(d['s'],d['triangle'],'strict',c['strict_for_positive_sizes_and_strict_ratio'],'negative',c['basis_count']-c['positive_count']-c['zero_count'],flush=True)
  Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Representative construction checks only, no full exclusion. ST and A<B justify nu>1/3.',records=out,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
