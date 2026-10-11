"""First representative low-minus critical test, no mass multiplier assumed."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
from critical_model import model,ROOT
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate,strip_positive_size,digest,polynomial_digest
from polynomial_exact import evaluate,plus,times,scaled


def main():
 signal.alarm(530);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'quadratic_probe.json');args=parser.parse_args();start=time.monotonic()
 data=model();domain=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==-1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B')
 ids=domain['simplices'][0];vs=[tuple(map(F,domain['vertices'][i])) for i in ids]
 combined=plus(data['critical'],scaled(times(data['NX'],data['H']),F(5,3)))
 poly,factors=strip_positive_size(combined);chart=chart_certificate(poly,vs,F(1,3),F(1),False)
 point=tuple(sum(v[j] for v in vs)/5 for j in range(4))+(F(2,3),)
 result=dict(status='REPRESENTATIVE_QUADRATIC_ONLY',s=-1,triangle='low',event='p10',ordering='A<B',simplex=0,vertex_indices=ids,
 domain_digest=digest(domain),raw_critical_digest=polynomial_digest(data['critical']),removed_positive_total_factors=factors,
 nu_interval=['1/3','1'],chart=chart,point=list(map(str,point)),critical_at_point=str(evaluate(data['critical'],point)),combined_at_point=str(evaluate(combined,point)),multiplier='5 NX/3',
 scope='One representative chart only. Cnu=0 is necessary without division, including D=0. At full stationarity NX H=-tau NX^2 m11<=0, including D=0 and NX=0. Terminal scalar interval motivates kappa=5/3; no other chart tested.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
