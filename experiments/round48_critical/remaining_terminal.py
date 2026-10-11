"""Terminal signs and exact orders on the six untested high-plus charts."""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import sys
import time
from critical_model import model, ROOT
from terminal_probe import terminal
HERE = Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate, strip_positive_size, polynomial_digest, digest
from bernstein_exact import affine_integer, integer_to_bernstein, integer_from_bernstein
from polynomial_exact import evaluate

def main():
 signal.alarm(530)
 p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'remaining_terminal.json');a=p.parse_args()
 start=time.monotonic();data=model()
 domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
             if d['s']==1 and d['triangle']=='high' and d['ordering']=='A<B' and d['event']=='p10')
 sources={name:strip_positive_size(terminal(data[name])) for name in ('critical','H')}
 rows=[]
 for index in range(1,7):
  ids=domain['simplices'][index];vs=[tuple(map(F,domain['vertices'][i])) for i in ids]
  point=tuple(sum(v[j] for v in vs)/5 for j in range(4))+(F(1),)
  records=[]
  for name,(poly,factors) in sources.items():
   n=max(sum(k[:4]) for k in poly);power,scale=affine_integer(poly,vs,n)
   coefficients,b=integer_to_bernstein(power,n,0)
   assert integer_from_bernstein(coefficients,n,0)==power
   bad=[(list(k),v) for k,v in sorted(coefficients.items()) if v<0]
   records.append(dict(form=name,positive_total_factors=factors,parameter_degree=n,
    native_size_order=min(k[2]+k[3] for k in poly),
    minimum_local_degree_at_V0=min(sum(k[:4]) for k in power),
    positive_count=sum(v>0 for v in coefficients.values()),negative_count=len(bad),negative_examples=bad[:4],
    source_digest=polynomial_digest(poly),power_digest=digest([(list(k),v) for k,v in sorted(power.items())]),
    coefficient_digest=digest([(list(k),v) for k,v in sorted(coefficients.items())]),
    value_at_barycenter=str(evaluate(data[name],point))))
  rows.append(dict(simplex=index,vertex_indices=ids,records=records))
  print(json.dumps(rows[-1],sort_keys=True),flush=True)
  a.output.write_text(json.dumps(dict(status='TERMINAL_DIAGNOSTICS_ONLY',domain_digest=digest(domain),charts=rows,
   scope='No full-interval or physical implication from these terminal coefficients.',elapsed_seconds=time.monotonic()-start),sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
