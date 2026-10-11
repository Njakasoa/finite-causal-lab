"""Independent count-model verification of the ST-inadmissible negative-C witness."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'experiments/round50_scalar'))
from scalar_model import source,evaluate
from polynomial_exact import divide_linear

def main():
 signal.alarm(60);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=HERE/'diagnostics_verification.json');args=p.parse_args()
 report=json.loads((ROOT/'experiments/round50_collision/asymptotic_probe.json').read_text());poly,rem=divide_linear(source(-1)['C'],2,3);assert not rem
 for row in report['records']:
  n=row['l'];assert n==row['r'] and row['a']==1 and row['b']==n-1 and row['s']==-1
  t=F(1,n);al,r,als,rs=t,1-t,2*t,1-2*t;theta,eta,kappa=map(F,(row['theta'],row['eta'],row['kappa']));v0=6*al+3*r+2*t-t-3;v2=4*r+als-3
  masses=[2-2*r-2*als+theta,2*r-theta,2*als-theta,theta,1-rs-eta,eta,rs-v0+theta+eta,v0-theta-eta,2-2*al-2*rs,2*al,2*rs,1-als-kappa,kappa,als-v2+kappa,v2-kappa]
  assert masses==list(map(F,row['normalized_masses'])) and min(masses)>0
  la=F(row['lambda_value']);assert evaluate(poly,(al,r,t,t,la))==F(row['C_over_T'])
  assert la<F(2,5) and row['violates_ST'] and row['ST_lambda_lower']=='2/5'
 assert F(report['records'][-1]['C_over_T'])<0
 powers={}
 for k,v in poly.items():
  for j in range(k[1]+1):
   degree=k[0]+j+k[2]+k[3];powers[degree]=powers.get(degree,F(0))+v*comb(k[1],j)*(-1)**j*F(17,50)**k[4]
 assert {str(k):str(v) for k,v in powers.items() if v}==report['family_C_over_T']
 result=dict(status='PASS',profiles=2,positive_masses_checked=30,family_polynomial_identity=True,scope='Exact negative pure critical witness; both potentials violate ST, no IG class or physical saddle asserted.',elapsed_seconds=time.monotonic()-start)
 args.output.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
