"""Exact replay of the mixed model, t-orders and bounded root rejection.

No root72 or Newton implementation is imported.  Discovery ledgers are read
as candidates and compared with independent local-category calculations.
--output always controls the sole write; old logs/archives are never rewritten.
"""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from pathlib import Path
import argparse,hashlib,json,signal,sys,time

from .model import Poly,ROOT,ALIGNED,catalogue,digest,dot,physical_catalogue,reconstruct,same,variable
from .pilot import run as gradient_run
from .mass_pilot import run as mass_run
from .exact_roots import full_model,run as root_run
from .curate import sign_witnesses,t_orders

HERE=Path(__file__).resolve().parent


def stable(data):
    data=json.loads(json.dumps(data,default=str))
    return {k:v for k,v in data.items() if k!='elapsed_seconds'}


def scalar_energy(data):
    """A second expansion directly in cell sums, without the matrix M."""
    alpha,rho,p,q,a,b=map(variable,range(6))
    sign=data['sign'];als,rhs,S=alpha-sign*p,rho+sign*q,p+q
    x,y,z,u,w=data['V']
    diagonal=2*q*alpha+2*p*(1-rho)*y*y+2*p*rho*(y+z)**2+q*als*u*u+p*rhs*w*w
    eh,lh,order=data['context'];other=2*eh if eh==lh else (1 if order<0 else 2*lh)
    Q=2-2*rho-2*als;nu=4*alpha-Q
    pair=rhs if lh else 1-rhs;upper=nu-eh*pair-other*(1-pair)
    hard=(Q*(1+y)**2+2*rho*(y+z)**2+2*als*(y+u)**2
          +(pair-upper)*(eh+lh*w)**2+upper*(eh+1+lh*w)**2
          +(1-pair)*(other+(1-lh)*w)**2)
    source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports'][data['index']]
    soft=Poly(0);basis=(Poly(1),alpha,rho,als,rhs)
    for (kind,cell),coefficients in zip(source['cells'],source['particular']):
        mass=dot(tuple(map(F,coefficients)),basis)
        if kind=='cube':
            I,j,k=cell;value=j+y+I*z+k*w
        else:
            n,L=cell;value=2*y+n*z+L*u
        soft+=mass*value**2
    mean=q*alpha+p*y+p*rho*z-q*als*u-p*rhs*w
    difference=-2*alpha+2*y+2*rho*z-als*u+rhs*w
    A=27*S*diagonal-3*S*((2*q-p)*hard+(2*p-q)*soft)-18*mean**2-2*S*S*difference**2
    f,g=alpha-F(sign,3)*p,rho+F(sign,3)*q
    B=(6*q*alpha*(1-f)-2*sign*p*q*y+6*p*rho*(1-g)*z
       +3*q*als*(1-f)*u+3*p*rhs*(1-g)*w)
    return A,B


def derivative(poly,axis):
    terms={}
    for key,value in poly.terms.items():
        if key[axis]:
            changed=list(key);changed[axis]-=1
            terms[tuple(changed)]=value*key[axis]
    return Poly(terms)


def model_checks():
    rows=[]
    for index,card in catalogue().items():
        for sign in (-1,1):
            for context in card['contexts']:
                data=full_model(index,sign,*context)
                A,B=scalar_energy(data);same(A,data['A']);same(B,data['B'])
                for axis,name in ((4,'Ga'),(5,'Gb')):
                    same(2*derivative(B,axis)*A-B*derivative(A,axis),data[name])
                assert len(data['masses'])==14
                rows.append({'index':index,'sign':sign,'context':context,
                             'polynomial_sha256':{name:digest(data[name]) for name in ('A','B','Ga','Gb','Nh','Ns')},
                             'mass_numerator_sha256':[digest(m['numerator']) for m in data['masses']]})
    assert len(rows)==96
    return rows


def t_checks(candidate):
    assert candidate==json.loads(json.dumps(t_orders(),default=str))
    a,b=variable(4),variable(5);basis=((1-a)*(1-b),(1-a)*b,a*(1-b),a*b)
    for row in candidate['rows']:
        data=reconstruct(row['index'],1,*row['physical_context'])
        tc=list(map(F,row['t_bernstein_corner_coefficients']))
        gc=list(map(F,row['ordered_gap_bernstein_corner_coefficients']))
        assert min(tc)>=0 and max(tc)>0 and min(gc)>=0 and max(gc)>0
        same(dot(tc,basis),data['t'])
        same(dot(gc,basis),row['physical_t_order']*(data['t']-1))
    assert len(candidate['rows'])==42


def main():
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    args=parser.parse_args();signal.alarm(540);started=time.monotonic()
    before={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest()
            for p in HERE.iterdir() if p.is_file() and p.name not in ('verification.json','manifest.json') and p!=args.output}
    rows=model_checks()
    candidate=json.loads((HERE/'t_order_certificate.json').read_text());t_checks(candidate)
    assert json.loads((HERE/'sign_counterexamples.json').read_text())==sign_witnesses()
    with redirect_stdout(StringIO()):
        gradient=gradient_run()
        masses=mass_run(full_model)
    roots=root_run()
    assert stable(gradient)==stable(json.loads((HERE/'pilot.json').read_text()))
    assert stable(masses)==stable(json.loads((HERE/'mass_pilot.json').read_text()))
    assert stable(roots)==stable(json.loads((HERE/'exact_roots.json').read_text()))
    assert roots['counters']=={'EXACT_UNIQUE_STATIONARY_ROOT_NECESSARY_SIGN_REJECTED':9}
    physical_roots=sum(row['angular_box_strictly_inside_physical_square'] for row in roots['rows'])
    domain_rejections=sum(row['primary_rejection']=='ANGULAR_DOMAIN' for row in roots['rows'])
    assert physical_roots==5 and domain_rejections==4
    assert not any(name.startswith('experiments.round72.') for name in sys.modules)
    for name,digest_value in before.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest_value,name
    dependency_names=['experiments/round51/soft_orders.json','experiments/round64_review/inventory.json',
                      'experiments/round64_review/catalogue_alignment.md',
                      'experiments/round62_pure_cube/universal_polynomial.py']
    out={'status':'PASS_EXACT_TWO_ANGLE_MIXED_MODEL_AND_BOUNDED_ROOT_REVIEW',
         'model_signed_source_contexts':96,'physical_signed_contexts':84,
         'outside_alignment_physical_signed_contexts':72,'model_mass_numerators':1344,
         't_order_cards':42,'source_contexts_removed_by_strict_t_order':6,
         'gradient_pilot_counters':gradient['counters'],'mass_pilot_counters':masses['counters'],
         'exact_unique_stationary_roots_certified':9,'exact_roots_necessarily_rejected':9,
         'exact_roots_in_physical_angular_square':physical_roots,'exact_roots_rejected_by_angular_domain':domain_rejections,
         'floating_discovery_attempts':981,'roots_search_complete':False,
         'uniform_energetic_exclusions_established_by_this_folder':[],
         'naive_individual_gradient_signs_refuted_on_relaxation':True,
         'global_saddle_established':False,'compiled_formalization':False,
         'root72_model_imported':False,'rows':rows,
         'read_dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in dependency_names},
         'candidate_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in
             ('t_order_certificate.json','sign_counterexamples.json','pilot.json','mass_pilot.json','newton_pilot.json','exact_roots.json')},
         'scope':'Exact two-angle identities and t-order certificates; all nine stored Newton discoveries have unique exact roots in rational boxes and necessary sign rejection. Every profile/angle search is bounded. No uniform energetic exclusion, optimum, global alignment, or external novelty is established.',
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:out[k] for k in ('status','model_signed_source_contexts','model_mass_numerators',
         'exact_unique_stationary_roots_certified','exact_roots_necessarily_rejected','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
