"""Test the lower-degree broad nu interval on two representative charts."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from critical_model import model,ROOT
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate,strip_positive_size,digest,polynomial_digest

def main():
 signal.alarm(530);p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'broad_interval.json');a=p.parse_args();start=time.monotonic()
 data=model();domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==1 and d['triangle']=='high' and d['ordering']=='A<B' and d['event']=='p10')
 poly,factors=strip_positive_size(data['critical']);rows=[]
 for index in [0,4]:
  ids=domain['simplices'][index];vs=[tuple(map(F,domain['vertices'][i])) for i in ids]
  row=dict(simplex=index,vertex_indices=ids,**chart_certificate(poly,vs,F(1,3),F(1),False));rows.append(row)
  print(json.dumps(row,sort_keys=True),flush=True)
  a.output.write_text(json.dumps(dict(status='BROAD_INTERVAL_DIAGNOSTIC',domain_digest=digest(domain),removed_total_factors=factors,source_digest=polynomial_digest(data['critical']),nu_interval=['1/3','1'],charts=rows,elapsed_seconds=time.monotonic()-start,scope='Two representative charts only. A failed broad interval does not refute the necessary ST interval.'),sort_keys=True,indent=2)+'\n')
if __name__=='__main__':main()
