"""Exact checks of Claude's endpoint examples, distinct from saddle certificates."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
sys.path.insert(0,str(ROOT/'experiments/round41'))
sys.path.insert(0,str(ROOT/'experiments/round42'))
from line_symbolic import full_model
from lower_conjecture_diagnostic import evaluate
from ig_profile_class import reconstruct

def check(profile):
    l,r,a,b,s=profile
    model=full_model(s,'low','A<B','p00')
    point=(F(a,l),F(b,r),F(1,l),F(1,r),F(1))
    values={key:evaluate(model[key],point) for key in ('D','NX','NU','critical','theta_num','theta_den','eta_num','eta_den')}
    X=3*(F(1,l)+F(1,r))*values['NX']/values['D']
    U=3*(F(1,l)+F(1,r))*values['NU']/values['D']
    f=F(3*a-s,3*l);g=F(3*b+s,3*r)
    masses=[evaluate(w,point) for w in model['soft_weights']]
    result=dict(profile=list(profile),fractions=[str(f),str(g)],means=[str(2*f+g),str(f+2*g)],
                soft_masses=list(map(str,masses)),quantities={k:str(v) for k,v in values.items()},
                X=str(X),U=str(U),nu=str(U/X),theta=str(values['theta_num']/values['theta_den']),
                eta=str(values['eta_num']/values['eta_den']),calendar=reconstruct(*profile))
    if profile==(330,462,113,152,-1):
        assert min(masses)>=0 and values['D']>0 and values['critical']<0 and U>X
        result['verified']='negative endpoint critical value; violates nu<1'
    else:
        assert f==g==F(1,3) and values['D']>0 and values['critical']==0 and X==U==F(1,3)
        result['verified']='corner zero at lambda=nu=1, outside strict dominance'
    return result

def main():
    signal.alarm(550);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument("--output",type=Path,default=Path(__file__).with_name("candidate_verification.json"));args=parser.parse_args()
    rows=[check(p) for p in ((330,462,113,152,-1),(5,4,2,1,1))]
    result=dict(status='PASS',records=rows,scope='Two exact endpoint checks, no stationary interior or IG optimum asserted',elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=='__main__':main()
