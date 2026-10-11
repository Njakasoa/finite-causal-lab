"""One prescribed realized mixed central/exterior profile, both p11 orderings."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path[:0]=[str(ROOT/'experiments/round39_central'),str(ROOT/'experiments/round42')]
from stationarity import parameters,reduction,reconstruction_polynomials,evaluate
from polynomial_roots import isolate,root_sign
from ig_profile_class import reconstruct

def encode(x):
    if isinstance(x,F):return str(x)
    if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(tuple,list)):return [encode(v) for v in x]
    return x

def probe(profile):
    arithmetic=reconstruct(*profile);assert arithmetic['status']=='REALIZED_FRACTION_CLASS'
    par=parameters(*profile);mu1=2*par['f']+par['g'];mu2=par['f']+2*par['g'];assert 1<mu1<2<=mu2<3
    doc=reduction(par,'1000','A<B','high',10);other=reduction(par,'1000','A>B','high',10)
    assert doc['critical']==other['critical'] and doc['soft']['cells']==other['soft']['cells']
    assert not doc['soft']['kernel'] and min(doc['soft']['weights'])>=0
    low=max(F(0),2*par['rho']+2*par['alpha_s']-2,3*mu1-4);high=min(2*par['rho'],2*par['alpha_s'],3*mu1-3);assert low<=high
    singular=isolate(doc['D'],bits=36)
    # This diagnostic deliberately refuses to interpret a singular projected root.
    assert not singular and evaluate(doc['D'],F(1,2))>0,'singular or nonpositive D requires separate compatibility analysis'
    rec=reconstruction_polynomials(doc);roots=[]
    for box in isolate(doc['critical'],bits=36):
        checks={};masses=[];residual=[]
        for name,poly in doc['checks'].items():checks[name],box=root_sign(poly,doc['critical'],box)
        for row in rec['masses']:
            assert row['xi_coefficient']==[0];sgn,box=root_sign(row['constant'],doc['critical'],box);masses.append(dict(layer=row['layer'],kind=row['kind'],indices=row['indices'],sign=sgn))
        for poly in rec['residual_numerators']:sgn,box=root_sign(poly,doc['critical'],box);residual.append(sgn)
        sign=checks.pop('nu_minus_lambda');order='A<B' if sign>0 else 'A>B' if sign<0 else 'collision'
        strict={'D_positive','X_positive','U_positive','X_minus_U_positive'}
        passes=sign!=0 and all(v>0 if k in strict else v>=0 for k,v in checks.items()) and min(r['sign'] for r in masses)>=0 and not any(residual)
        roots.append(dict(box=box,order=order,nu_minus_lambda=sign,checks=checks,masses=masses,residuals=residual,passes_necessary_checks=passes))
    return dict(profile=profile,IG_class=arithmetic,mu1=mu1,mu2=mu2,theta_interval=[low,high],soft_cells=doc['soft']['cells'],soft_weights=doc['soft']['weights'],D=doc['D'],NX=doc['NX'],NU=doc['NU'],N=doc['N'],critical=doc['critical'],determinant_roots_in_open_unit_interval=singular,roots=roots,scope='Prescribed realized profile only. Both off-collision p11 orders; necessary stationarity/mass/ST checks. Surviving candidates still need a complete exposure/global certificate.')

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--profile',nargs=5,type=int,default=[20,23,5,20,1]);p.add_argument('--output',type=Path,default=Path(__file__).with_suffix('.json'));a=p.parse_args();r=probe(a.profile);r['elapsed_seconds']=time.monotonic()-start;a.output.write_text(json.dumps(encode(r),sort_keys=True,indent=2)+'\n');print(json.dumps(encode({k:v for k,v in r.items() if k not in ('D','NX','NU','N','critical')}),sort_keys=True))
if __name__=='__main__':main()
