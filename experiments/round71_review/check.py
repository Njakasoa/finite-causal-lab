"""Independent exact audit of26 integer-profile resultant cells71.

Categorical local model only; frozen independent69/70 Bernstein and coverage64.
No new root71 model, discovery, transforms, Bernstein or LP are imported.
One process, standard library/Fraction, alarm540seconds.
"""
import argparse,copy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import signal,sys,time
from .algebra import mass_polynomials,affine_row
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round70_certificate_review.pilot_check import (
 t_coefficient,polynomial_records,substitute_a,cell_check,verify_coverage,rational_hash)

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
SOURCE=ROOT/'experiments/round69_construct/resultants.json'
BRANCHES=('a0_ge3',)+tuple(f'a0_eq2_k{k}' for k in range(1,9))+('a0_eq1_k1','a0_eq1_k4')


def branch_rows(base,branch):
    if branch=='a0_ge3':added=[(0,1,0,-3,0)]
    else:
        assert branch in BRANCHES
        A=int(branch.split('_')[1][2:]);k=int(branch.rsplit('k',1)[1])
        added=[(0,1,0,-A,0),(0,-1,0,A,0),(-1,0,1,0,k),(1,0,-1,0,-k),
               (0,0,0,6*A+2,-3*k-1),(0,0,0,-2*A,2*k+1),(1,0,0,A+1,-4*k)]
    return sorted(set(base)|{tuple(map(F,row)) for row in added})


def disjunction(data):
    hc,hb,hd,_=data['layers'][0];sc,sb,sd,_=data['layers'][1]
    def mass_sum(cells,base,direction,keys,scale=F(1)):
        chosen=[cells.index(key) for key in keys]
        assert sum(direction[i] for i in chosen)==0
        return sum((scale*base[i] for i in chosen),0)
    U=mass_sum(hc,hb,hd,(('line',(2,0)),('cube',(0,1,1))))
    V=mass_sum(hc,hb,hd,(('line',(1,0)),('cube',(0,0,1))),F(1,2))
    W=mass_sum(sc,sb,sd,(('line',(1,1)),('line',(2,0))))
    assert affine_row(U)==tuple(map(F,(-3,6,3,2,-1)))
    for A in (1,2):
        for k in range(1,4*A+1):
            for P,target in zip((U,V,W),((0,6*A+2,-3*k-1),(0,-2*A,2*k+1),(1,A+1,-4*k))):
                c,alpha,rho,p,q=affine_row(P)
                assert (c+rho,A*alpha+p,q-k*rho)==tuple(map(F,target))
            assert 2*(6*A+2)-(3*k+1)==3*(4*A+1-k)
    return {'mass_sum_identity':'U=hard_line20+hard_cube011=6alpha+3rho+2p-q-3',
      'generic_A_identity':'alpha=A*p,rho=1-k*q => U=(6A+2)p-(3k+1)q',
      'k_bound':'U+(6A+2)*(2q-p)=3*(4A+1-k)*q; U>=0,2q-p>0,q>0 imply k<4A+1, hence integer k<=4A',
      'partition':'A>=3 OR A=2,k1..8 OR A=1,k1..4',
      'certified_branches':list(BRANCHES),'remaining_branches':['a0_eq1_k2','a0_eq1_k3'],
      'exact_mass_sum_identities':'PASS'}


def validate_header(cert):
    assert cert['status']=='RATIONAL_INTEGER_PROFILE_RESULTANT_CERTIFICATE'
    assert (cert['index'],cert['sign'],cert['context'])==(114,-1,[1,0,1])
    assert cert['a_interval']==['1/2','1'] and cert['a_upper_endpoint_excluded'] is True
    assert cert['factor_identity']=='E=36*C*(p+q)*Q'
    assert cert['positive_factor_on_physical_domain']=='36*C*(p+q)'
    assert [c['branch'] for c in cert['cases']]==list(BRANCHES)
    assert sum(len(c['cells']) for c in cert['cases'])==26
    for case in cert['cases']:
        assert (case['index'],case['sign'],case['context'])==(114,-1,[1,0,1])
        assert (case['profile_degree'],case['a_degree'],case['v_degree'])==(10,4,0)
        assert [r['number'] for r in case['cells']]==list(range(len(case['cells'])))
        assert [r['simplex'] for r in case['cells']]==case['domain']['simplices']
        assert all(r['orientation']==1 for r in case['cells'])


def reconstruct(cert):
    assert cert['source_path']=='experiments/round69_construct/resultants.json'
    assert cert['source_sha256']==sha256(SOURCE.read_bytes()).hexdigest()
    data=mass_polynomials(114,-1,1,0,1)
    A,R=data['angular'],data['radial']
    E=t_coefficient(A,0)*t_coefficient(R,1)-t_coefficient(A,1)*t_coefficient(R,0)
    ledger=json.loads(SOURCE.read_text());row=next(r for r in ledger['rows'] if (r['index'],r['sign'])==(114,-1))
    assert row['context']==[1,0,1] and row['positive_primitive_scalar']=='1/36'
    assert row['monomial_factor']==[0]*6
    assert [(r['factor'],r['exponent']) for r in row['divisions']]==[('C',1),('S',1)]
    C,S=data['c_scale'],variable(2)+variable(3)
    for factor,P in zip(row['divisions'],(C,S)):assert not (polynomial_records(factor['polynomial'])-P).terms
    Q=polynomial_records(row['quotient']);assert not(E-36*C*S*Q).terms
    assert cert['quotient_sha256']==rational_hash(Q.terms)
    assert all(k[5]==0 for k in Q.terms)
    assert (max(sum(k[:4]) for k in Q.terms),max(k[4] for k in Q.terms))==(10,4)
    return data,Q,{'angular_sha256':rational_hash(A.terms),'radial_sha256':rational_hash(R.terms),
      'N_h_sha256':rational_hash(data['N_h'].terms),'resultant_sha256':rational_hash(E.terms),
      'quotient_sha256':rational_hash(Q.terms),'exact_multiplication_back':'PASS',
      'factor_identity':'E=36*C*(p+q)*Q','pointwise_division_performed':False}


def compare_root(rows,path,candidate_sha256):
    root=json.loads(path.read_text());assert len(root['rows'])==len(rows)
    assert root['status']=='PASS_EXACT_INTEGER_PROFILE_REDUCTION_114_MINUS'
    assert root['certificate_sha256']==candidate_sha256
    assert (root['cells'],root['coefficient_slots'],root['positive_coefficients'],root['excluded_faces'])==(26,130130,67680,126)
    assert root['arithmetic_exceptional_faces']==0 and root['general_114_minus_exclusion_established'] is False
    assert root['remaining_branches']==[[1,2],[1,3]]
    keys=('branch','number','simplex','coefficient_slots','positive_coefficients','rational_coefficient_sha256')
    for local,external in zip(rows,root['rows']):
        assert all(local[k]==external[k] for k in keys)
        lf=sorted((tuple(f['face']),tuple(f['physical_zero_coordinates'])) for f in local['excluded_faces'])
        rf=sorted((tuple(f['face']),tuple(f.get('zero_constraints',f.get('physical_zero_coordinates')))) for f in external['excluded_faces'])
        assert lf==rf
    return {'status':'PASS_ALL26_HASHES_AND_EXCLUDED_FACES','rows_compared':26,
      'excluded_faces_compared':sum(len(r['excluded_faces']) for r in rows),
      'path':str(path.resolve()),'sha256':sha256(path.read_bytes()).hexdigest()}


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--candidate',type=Path,default=ROOT/'experiments/round71/certificate.json')
    ap.add_argument('--output',type=Path,default=HERE/'verification.json')
    ap.add_argument('--root-verification',type=Path)
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    cert=json.loads(args.candidate.read_text());validate_header(cert)
    data,Q,source=reconstruct(cert);partition=disjunction(data);P=substitute_a(Q.terms)
    rows,geometries=[],[]
    for case in cert['cases']:
        branch=case['branch'];domain=case['domain']
        geometry=verify_coverage(domain,branch_rows(data['margin_rows'],branch))
        geometries.append({'branch':branch,**geometry})
        points=[tuple(map(F,v)) for v in domain['vertices']]
        for cell in case['cells']:
            vertices=[points[i] for i in cell['simplex']];vertices += [vertices[0]]*(5-len(vertices))
            result=cell_check(P,vertices)
            assert result['negative_coefficients']==0 and result['strict_on_physical_half_open_a'] is True
            rows.append({'index':114,'sign':-1,'context':[1,0,1],'branch':branch,
              'number':cell['number'],'simplex':cell['simplex'],'orientation':1,**result})
        print(branch,len(case['cells']),geometry['dimension'],'PASS',flush=True)
    assert len(rows)==26
    comparison=compare_root(rows,args.root_verification,sha256(args.candidate.read_bytes()).hexdigest()) if args.root_verification else None
    mutations=[]
    for name in ('missing_branch','wrong_sign','closed_a_upper_endpoint','negative_orientation'):
        bad=copy.deepcopy(cert)
        if name=='missing_branch':bad['cases'].pop()
        elif name=='wrong_sign':bad['sign']=1
        elif name=='closed_a_upper_endpoint':bad['a_upper_endpoint_excluded']=False
        else:bad['cases'][0]['cells'][0]['orientation']=-1
        try:validate_header(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted mutation',name))
    forbidden=[n for n in sys.modules if n.startswith(('experiments.round71.','experiments.round71_construct.','experiments.round71_analytic.'))]
    historical_forbidden=('experiments.round62_pure_cube.probe_universal','experiments.round63_review.transforms',
      'experiments.round40_central.rational_lp','experiments.round64_review.check','experiments.round66_review.model',
      'experiments.round68_review.full_stationarity','experiments.round68.model','experiments.round68.transform',
      'experiments.round69_construct.resultant','experiments.round70.resultant_probe')
    assert not forbidden and not any(n in sys.modules for n in historical_forbidden)
    deps=('experiments/round71_review/check.py','experiments/round71_review/algebra.py',
      'experiments/round70_certificate_review/pilot_check.py','experiments/round69_certificate_review/algebra.py',
      'experiments/round69_certificate_review/check.py','experiments/round62_pure_cube/universal_polynomial.py',
      'experiments/round64_review/coverage.py','experiments/round64_review/inventory.py',
      'experiments/round51/soft_orders.json','experiments/round69_construct/resultants.json')
    out={'status':'PASS_INDEPENDENT_EXACT_INTEGER_PROFILE_RESULTANT_26_CELLS',
      'scope':'114-minus,A>=2 or A1k1/4; only A1k2/3 remain; IG/CP/PB,T3,eight positive integer populations,seven soft columns tight; zero masses/singular matrices included',
      'candidate_path':str(args.candidate.resolve()),'candidate_sha256':sha256(args.candidate.read_bytes()).hexdigest(),
      'cells':len(rows),'coefficient_slots':sum(r['coefficient_slots'] for r in rows),
      'positive_coefficients':sum(r['positive_coefficients'] for r in rows),
      'excluded_faces':sum(len(r['excluded_faces']) for r in rows),
      'strict_anchor_faces':sum(len(r['strict_anchor_witnesses']) for r in rows),
      'arithmetic_exceptional_faces':0,'inverse_basis_identities':len(rows),
      'source':source,'integer_disjunction':partition,'geometries':geometries,'rows':rows,
      'comparison_with_root':comparison,'rejected_mutations':mutations,
      'remaining_branches':['a0_eq1_k2','a0_eq1_k3'],'general_114_minus_exclusion_established':False,
      'compiled_formalization':False,'forbidden_imports_confirmed_absent':list(historical_forbidden),
      'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:out[k] for k in ('status','cells','coefficient_slots','positive_coefficients','excluded_faces','strict_anchor_faces','elapsed_seconds')}),flush=True)
if __name__=='__main__':main()
