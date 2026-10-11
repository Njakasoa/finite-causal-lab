"""Exact scalar feasibility on the charts identified by the 5/3 extension."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from critical_model import model,ROOT
from terminal_analysis import interval
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import interval_lambda,digest,polynomial_digest
from polynomial_exact import times,divide_linear
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def main():
 signal.alarm(530);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'scalar_intervals.json');args=parser.parse_args();start=time.monotonic();data=model()
 domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')
 polys=[]
 for raw in [data['critical'],times(data['NX'],data['H'])]:
  poly,rest=divide_linear(raw,2,3);assert not rest
  polys.append(interval_lambda(poly,F(1,3),F(1)))
 rows=[]
 for index in [0,1,2,10]:
  ids=domain['simplices'][index];vs=[tuple(map(F,domain['vertices'][i])) for i in ids];converted=[]
  for poly in polys:
   power,scale=affine_integer(poly,vs,17);coefficients,b=integer_to_bernstein(power,17,7)
   assert integer_from_bernstein(coefficients,17,7)==power
   converted.append((coefficients,scale))
  (c,ca),(h,ha)=converted
  row=dict(simplex=index,vertex_indices=ids,coefficient_interval=interval(c,h,ca,ha));rows.append(row);print(json.dumps(row,sort_keys=True),flush=True)
 result=dict(status='EXACT_SCALAR_INTERVALS',domain_digest=digest(domain),form='(Cnu+kappa NXH)/T',nu_interval=['1/3','1'],degrees=[17,7],charts=rows,scope='Chart0 supplies lower bound;1,2,10 were the only failed charts for kappa=5/3. Exact affine coefficient inequalities, no sampling.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(elapsed_seconds=result['elapsed_seconds']),sort_keys=True))
if __name__=='__main__':main()
