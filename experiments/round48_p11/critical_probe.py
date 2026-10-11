"""Bounded reverse-critical diagnostic on representative p11 charts."""
from pathlib import Path
from fractions import Fraction as F
import json,sys,signal,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round46'))
from reverse_projection import reverse,full_model,plus,times,scaled,strip_positive_size,chart_certificate

def main():
 signal.alarm(540);start=time.monotonic();out=[]
 for d in json.loads(Path(__file__).with_name('domains.json').read_text())['domains']:
  m=full_model(d['s'],'high','A<B','p11');v=reverse(m);raw=scaled(plus(times(v['NZ'],v['R'][1]),scaled(times(v['NX'],v['R'][3]),-1)),2)
  for name,raw in [('NZ',v['NZ']),('critical',raw)]:
   poly,factors=strip_positive_size(raw)
   for j in [0]:
    vs=[tuple(map(F,d['vertices'][i])) for i in d['simplices'][j]]
    c=chart_certificate(poly,vs,F(0),F(1),False)
    out.append(dict(s=d['s'],form=name,simplex=j,positive_size_factors=factors,certificate=c))
    print(d['s'],name,j,'strict',c['strict_for_positive_sizes_and_strict_ratio'],'negative',c['basis_count']-c['positive_count']-c['zero_count'],flush=True)
    Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Construction-only diagnostic, nu in (0,1), two representative charts only; no general exclusion.',records=out,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
