"""Independent exact stationarity/exposure combination pilot71."""
import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import signal,sys,time
from .algebra import mass_polynomials
from .tools import Poly,variable,branch,coefficient,strip,exposure,clear_q,affine_boxes,tensor,record,digest

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'probe.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    model=mass_polynomials(114,-1,1,0,1)
    assert (ROOT/'experiments/round69_certificate_review/algebra.py').read_bytes()==(HERE/'algebra.py').read_bytes()
    a,zeta=variable(2),variable(4)
    sources={name:{'terms':len(model[name].terms),'sha256':digest(model[name]),'polynomial':record(model[name])}
             for name in ('angular','radial','N_h','H','c_scale')}
    cases=[]
    for k in (2,3):
        A,R,N,H,C=(branch(model[n],k) for n in ('angular','radial','N_h','H','c_scale'))
        assert all(key[3]<=1 for P in (A,R,N) for key in P.terms)
        D=-coefficient(N,3,1);N0=coefficient(N,3,0)
        combinations={'angular':A,'radial':R,'N_h':N,
            'angular_minus_leading_Nh':A-(2*a-3)*N,
            'radial_minus_leading_Nh':(k+1)*R-((k+1)*(a*a-3*a)-(k+3))*N}
        # Exact numerator after t=(N0-H*C*q*zeta)/D, no division performed.
        q=variable(1)
        eliminated={'angular':D*coefficient(A,3,0)+coefficient(A,3,1)*(N0-H*C*q*zeta),
                    'radial':D*coefficient(R,3,0)+coefficient(R,3,1)*(N0-H*C*q*zeta)}
        rows=[]
        for name,P in combinations.items():
            reduced,qpower=strip(P,1);covered=exposure(reduced);cleared,denpower=clear_q(covered,k)
            box=affine_boxes(cleared,{0:(F(3*k+1,8),F(2)),2:(F(1,2),F(1))})
            result=tensor(box)
            rows.append({'name':name,'removed_positive_q_power':qpower,'cleared_positive_L_power':denpower,
                'source_terms':len(P.terms),'source_sha256':digest(P),**result})
            print(k,name,result['positive_coefficients'],result['negative_coefficients'],flush=True)
        cases.append({'k':k,'rows':rows,'t_elimination_numerators':{
             name:{'q_power':strip(P,1)[1],'terms':len(P.terms),'sha256':digest(P),'polynomial':record(strip(P,1)[0])}
             for name,P in eliminated.items()},'D':{'sha256':digest(D),'polynomial':record(D)}})
    forbidden=[n for n in sys.modules if n.startswith(('experiments.round71.','experiments.round71_construct.','experiments.round71_analytic.'))]
    assert not forbidden
    deps=('experiments/round71_review/algebra.py','experiments/round71_review/tools.py','experiments/round71_review/probe.py',
      'experiments/round62_pure_cube/universal_polynomial.py','experiments/round51/soft_orders.json')
    out={'status':'BOUNDED_EXACT_INDEPENDENT_COMBINATION_PILOT','scope':'114-minus,A1,k2/3,stationarity and exposure; no exclusion asserted',
      'sources':sources,'cases':cases,'compiled_formalization':False,'general_114_minus_exclusion_established':False,
      'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds']}),flush=True)
if __name__=='__main__':main()
