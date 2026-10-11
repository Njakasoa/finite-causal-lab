"""Exact scalar critical sign over continuous collision domains (construction)."""
from fractions import Fraction as F
from pathlib import Path
import sys,json,time,signal
from scalar_model import source,ROOT
from polynomial_exact import divide_linear
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate

def main():
 signal.alarm(540);start=time.monotonic();rows=[]
 domains=json.loads((ROOT/'experiments/round50_collision/domains.json').read_text())['domains']
 for d in domains:
  C=source(d['s'])['C'];C,rem=divide_linear(C,2,3);assert not rem
  for j,ids in enumerate(d['simplices']):
   vs=[tuple(map(F,d['vertices'][i])) for i in ids];cert=chart_certificate(C,vs,F(1,3),F(1),False)
   rows.append(dict(s=d['s'],simplex=j,certificate=cert));print(d['s'],j,cert['strict_for_positive_sizes_and_strict_ratio'],cert['negative_count'],flush=True)
   Path(__file__).with_suffix('.json').write_text(json.dumps(dict(records=rows,elapsed_seconds=time.monotonic()-start,scope='Count-model scalar C/T sign on lambda(1/3,1), complete continuous parameter simplexes; independent geometry and theorem review still required.'),sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
