"""H_kappa attempts on lower zero support; no conclusion on failure."""
from pathlib import Path
from fractions import Fraction as F
import argparse,gzip,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round40'));sys.path.insert(0,str(ROOT/'experiments/round39'));sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from line_bernstein_attempt import chart
from polynomial_exact import plus,times,scaled,divide_linear,variable
from line_bernstein_attempt import prepare
from extreme_gap_cut import interval_substitute

def main():
 signal.alarm(550);p=argparse.ArgumentParser();p.add_argument('--event',choices=['zero','p00'],required=True);p.add_argument('--direction',type=int,choices=[-1,1],default=1);p.add_argument('--lambda-hi',type=F,default=F(1));args=p.parse_args();start=time.monotonic()
 domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains'];records=[]
 for dom in domains:
  if dom['event']!=args.event:continue
  m=dom
  P,S,removed=prepare(dom);P=scaled(times(P,plus(variable(2),variable(3))),args.direction);S=times(S,plus(scaled(variable(2),2),scaled(variable(3),-1)))
  P=interval_substitute(P,F(0),args.lambda_hi);S=interval_substitute(S,F(0),args.lambda_hi)
  for i in range(len(dom['simplices'])):
   summary,coeff=chart(dom,P,S,removed,i);summary.update(event=m['event'],s=m['s'],critical_direction=args.direction,lambda_interval=[F(0),args.lambda_hi]);records.append(summary);print(m['event'],m['s'],i,summary['status'],flush=True)
   if coeff is not None:
    raw=json.dumps(dict(summary=summary,coefficients=[(k,v) for k,v in sorted(coeff.items())]),default=str,sort_keys=True,separators=(',',':')).encode();(ROOT/f"experiments/round42/{m['event']}_hweighted_direction{args.direction}_hi{str(args.lambda_hi).replace('/','_')}_s{m['s']}_chart{i}.json.gz").write_bytes(gzip.compress(raw,mtime=0))
 tag='_hi'+str(args.lambda_hi).replace('/','_') if args.lambda_hi!=1 else ''
 result=dict(scope='Sufficient-sign attempts on closed relaxation; independent audit pending',elapsed_seconds=time.monotonic()-start,records=records)
 (ROOT/f'experiments/round42/{args.event}_hweighted_direction{args.direction}{tag}_combination.json').write_text(json.dumps(result,default=str,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
