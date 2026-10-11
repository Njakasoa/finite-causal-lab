"""A nonnegative combination of two necessary hard masses on small lambda."""
from pathlib import Path
from fractions import Fraction as F
import gzip,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39'));sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,variable
from line_bernstein_attempt import chart
from extreme_gap_cut import interval_substitute

def main():
 signal.alarm(550);start=time.monotonic();rows=[]
 domains=json.loads((ROOT/'experiments/round40/extreme_domains.json').read_text())['domains']
 for s in (-1,1):
  model=full_model(s,'high','A<B','twoA');dom=next(d for d in domains if d['event']=='twoA' and d['s']==s)
  P=scaled(times(plus(variable(2),variable(3)),model['hard_mass_nums'][2]),-1)
  S=scaled(model['hard_mass_nums'][5],-1)
  P=interval_substitute(P,F(0),F(1,4));S=interval_substitute(S,F(0),F(1,4))
  result,coeff=chart(dom,P,S,0,0);result.update(s=s,combination='-(p+q)*mass_num_2-kappa*mass_num_5',lambda_interval=['0','1/4']);rows.append(result);print(result,flush=True)
  if coeff is not None:
   raw=json.dumps(dict(summary=result,coefficients=[(k,v) for k,v in sorted(coeff.items())]),default=str,sort_keys=True,separators=(',',':')).encode()
   (ROOT/f'experiments/round40/extreme_mass_s{s}.json.gz').write_bytes(gzip.compress(raw,mtime=0))
 result=dict(scope='Sufficient mass obstruction attempt; independent audit pending',records=rows,elapsed_seconds=time.monotonic()-start)
 (ROOT/'experiments/round40/extreme_mass_combination.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
