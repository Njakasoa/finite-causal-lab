"""Independent exact counterexamples to strong critical-sign conjectures, not saddles."""
from pathlib import Path
from fractions import Fraction as F
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from symbolic_reduction import cleared,inverse_reduction
from polynomial_exact import evaluate

def check(event,profile,Q,period):
    l,r,a,b,s=profile;c=2*l-r
    assert c>0 and 2*r-l>0
    assert min(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)>0
    f=F(2*(c*Q-r),3*l)%1;g=F(c*Q-r,3*r)%1
    assert f==F(3*a-s,3*l) and g==F(3*b+s,3*r)
    assert F(2*c*period,3*l).denominator==F(c*period,3*r).denominator==1
    al=F(a,l);ro=F(b,r);als=F(a-s,l);rhs=F(b+s,r)
    omega=F(0) if event=='zero' else 2*(al+3*g-1)
    soft=([2-4*ro-2*al-2*rhs,4*ro,2*al,2*rhs,1-als,als]
          if event=='zero' else [2-2*al-2*rhs,2*al,2*rhs,1-als-omega,omega,als])
    assert min(soft)>=0
    lower=max(F(0),2*ro+2*als-2,3*(2*f+g)-4)
    upper=min(2*ro,2*als,3*(2*f+g)-3)
    assert lower<=upper
    phase=0 if event=='zero' else 2
    model=inverse_reduction(cleared('1000','A<B','low',phase,s))
    evaluations=[]
    for lam in (F(1),F(999999,1000000)):
        point=(al,ro,F(1,l),F(1,r),lam)
        values={name:evaluate(model[name],point) for name in ('D','NX','NU','critical')}
        assert values['critical']<0 and values['D']>0 and values['NU']>values['NX']>0
        evaluations.append(dict(lambda_value=str(lam),values={k:str(v) for k,v in values.items()},nu=str(values['NU']/values['NX'])))
    return dict(event=event,profile=list(profile),m=l+r,calendar_residue=Q,calendar_period=period,
                fractions=[str(f),str(g)],means=[str(2*f+g),str(f+2*g)],soft_masses=list(map(str,soft)),
                theta_interval=[str(lower),str(upper)],evaluations=evaluations)

def main():
    signal.alarm(550);start=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=Path(__file__).with_name('sign_counterexample_verification.json'));args=parser.parse_args()
    rows=[check('zero',(28,55,15,2,-1),1380,2310),
          check('p00',(330001,462001,113333,151667,-1),200105441376,457382376003)]
    result=dict(status='PASS',records=rows,
                scope='Strong Pcrit>0 conjecture refuted on each actual IG fraction class, including rational lambda<1; all displayed points violate nu<1 and are not saddles',
                model='frozen39 independent outer products',elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k!='records'},sort_keys=True))
if __name__=='__main__':main()
