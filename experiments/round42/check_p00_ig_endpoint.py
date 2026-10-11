from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round41'));sys.path.insert(0,str(ROOT/'experiments/round40_central'));sys.path.insert(0,str(ROOT/'experiments/round42'))
from line_symbolic import full_model
from lower_conjecture_diagnostic import evaluate
from ig_profile_class import reconstruct

def main():
 signal.alarm(550);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--scale',type=int,required=True);args=parser.parse_args();n=args.scale;assert n>0 and n%3==1
 profile=(330*n+1,462*n+1,(340*n-1)//3,(455*n+1)//3,-1);l,r,a,b,s=profile
 model=full_model(s,'low','A<B','p00');point=(F(a,l),F(b,r),F(1,l),F(1,r),F(1))
 vals={k:evaluate(model[k],point) for k in ('D','NX','NU','critical')};masses=[evaluate(v,point) for v in model['soft_weights']]
 f=F(3*a-s,3*l);g=F(3*b+s,3*r)
 result=dict(profile=profile,scale=n,means=[str(2*f+g),str(f+2*g)],soft_masses=list(map(str,masses)),values={k:str(v) for k,v in vals.items()},nu=str(vals['NU']/vals['NX']),calendar=reconstruct(*profile),scope='Targeted rational perturbation family of Claude endpoint, no saddle asserted',elapsed_seconds=time.monotonic()-start)
 Path(__file__).with_name('p00_ig_endpoint_scale'+str(n)+'.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print('scale',n,'critical_sign',1 if vals['critical']>0 else -1 if vals['critical']<0 else 0,'nu>1',vals['NU']>vals['NX'],'calendar',result['calendar']['status'],flush=True)
if __name__=='__main__':main()
