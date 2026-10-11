"""Independent categorical/tensor audit of three theta/exposure boxes71.

Only local independent categories and polynomial/tensor code are imported.
No new root71 model, affine transform, Bernstein or LP is imported.
All factors divided are q>0 or L>0; no slope division is performed.
One process, standard library/Fraction, alarm540seconds.
"""
import argparse,copy
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path
import signal,sys,time
from .algebra import mass_polynomials,affine_row
from .tools import Poly,variable,branch,coefficient,affine_boxes,tensor,record,digest

HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
SPECS=((2,('7/8','8/5'),('8','-2'),'10000','1'),
       (2,('8/5','2'),('0','3'),'0','1'),
       (3,('5/4','2'),('12','-2'),'0','7'))
NORMALIZATIONS={'A1':(4,3),'E':(9,5),'Fexp':(5,2),'Ftheta':(9,4)}
DEGREES=(12,5,4,0,0,0)


def divide_q(poly,power):
    assert all(key[1]>=power for key in poly.terms)
    out={}
    for key,value in poly.terms.items():
        row=list(key);row[1]-=power;out[tuple(row)]=value
    result=Poly(out)
    assert not (variable(1)**power*result-poly).terms
    return result


def clear_q(poly,L,power):
    assert all(key[1]<=power for key in poly.terms)
    v=variable(1)
    return sum((coefficient(poly,1,j)*(v**j)*(L**(power-j)) for j in range(power+1)),Poly(0))


def parse_records(rows,dimension=6):
    assert len(rows)==len({tuple(key) for key,value in rows})
    return {tuple(key)+(0,)*(dimension-len(key)):F(value) for key,value in rows}


def validate_candidate(candidate):
    assert candidate['status']=='EXACT_SEPARATOR_CANDIDATES_UNREVIEWED'
    assert candidate['strict_candidates']==len(candidate['cases'])==3
    for case,spec in zip(candidate['cases'],SPECS):
        k,interval,L,mu,nu=spec
        assert case['status']=='STRICT_CANDIDATE'
        assert (case['k'],tuple(case['z_interval']),tuple(case['L_coefficients']),case['mu'],case['nu'])==(k,interval,L,mu,nu)
        assert case['tensor_degrees']==[12,5,4]
        assert F(case['mu'])>=0 and F(case['nu'])>=0
        assert case['separator_definition']=='Eclear−mu*Fexpclear−nu*Fthetaclear'
        for name,(qpower,Lpower) in NORMALIZATIONS.items():
            row=case['normalizations'][name]
            assert row['q_division']==qpower and row['L_multiplication']==Lpower


def domain_argument(model):
    hc,hb,hd,_=model['layers'][0];sc,sb,sd,_=model['layers'][1]
    def mass_sum(cells,base,direction,keys):
        ids=[cells.index(key) for key in keys];assert sum(direction[i] for i in ids)==0
        return sum((base[i] for i in ids),Poly(0))
    U=mass_sum(hc,hb,hd,(('line',(2,0)),('cube',(0,1,1))))
    W=mass_sum(sc,sb,sd,(('line',(1,1)),('line',(2,0))))
    for k in (2,3):
        row=affine_row(U);c,alpha,rho,p,q=row;assert (c+rho,alpha+p,q-k*rho)==(0,8,-3*k-1)
        c,alpha,rho,p,q=affine_row(W);assert (c+rho,alpha+p,q-k*rho)==(1,2,-4*k)
    switch=F(8,5);assert 8-2*switch==3*switch
    # All L denominators are positive on their respective closed intervals.
    for k,interval,coeffs,mu,nu in SPECS:
        low,high=map(F,interval);c,d=map(F,coeffs)
        assert min(c+d*low,c+d*high)>0
        if k==2:
            if d==-2:assert 8-5*high>=0
            else:assert 5*low-8>=0
        else:assert 12-5*high>=0
    return {'status':'PASS_EXACT_PHYSICAL_COVER_AND_DENOMINATORS',
      'necessary_profile_bounds':'z>= (3k+1)/8,z<2,q>0,q*(4k-2z)<=1,q*(3z)<=1',
      'q_cap_sources':'hard_line20+hard_cube011>=0; soft_line11+soft_line20>=0; population l-A-1>=1 with A=1 implies p<=1/3',
      'k2_partition':['[7/8,8/5],L=8-2z','[8/5,2],L=3z'],
      'k3_cover':'[5/4,2],L=12-2z; L>=3z throughout',
      'switch':'8/5 included in both closed boxes; no uncovered face',
      'q_zero_boundary':'Included in polynomial certificate after multiplication identities; q>0 at every physical profile',
      'a_interval':'[1/2,1] certified, physical upper endpoint1 excluded by strict hard contract'}


def reconstruct_case(model,k):
    A,R,N=(branch(model[name],k) for name in ('angular','radial','N_h'))
    assert all(key[3]<=1 for P in (A,R,N) for key in P.terms)
    A0,A1=coefficient(A,3,0),coefficient(A,3,1)
    R0,R1=coefficient(R,3,0),coefficient(R,3,1)
    N0,N1=coefficient(N,3,0),coefficient(N,3,1)
    a,t=variable(2),variable(3);T=1+a-a*a
    E=A0*R1-A1*R0;Fexp=A0+A1*T;Ftheta=A1*N0-N1*A0
    # Identities require no division by A1,N1 or any matrix determinant.
    assert not (E-R1*A+A1*R).terms
    assert not (Fexp-A-A1*(T-t)).terms
    assert not (Ftheta-A1*N+N1*A).terms
    return {'A1':A1,'E':E,'Fexp':Fexp,'Ftheta':Ftheta}, {
      'angular_sha256':digest(A),'radial_sha256':digest(R),'N_h_sha256':digest(N),
      'E_sha256':digest(E),'E_identity':'E=R1*angular-A1*radial','Fexp_identity':'Fexp=angular+A1*(T-t)',
      'Ftheta_identity':'Ftheta=A1*N_h-N1*angular','identities_result':'PASS_EXACT_ALL_COEFFICIENTS',
      'slope_or_matrix_division_performed':False}



def compare_canonical(rows,path):
    canonical=json.loads(path.read_text())
    assert canonical['schema']=='finite-causal-lab.normal-compatibility-separator.v1'
    assert canonical['context']=={'index':114,'sign':-1,'eh':1,'lh':0,'order':1}
    assert canonical['definitions']['separator']=='orientation*E_hat−mu*Fexp_hat−nu*Ftheta_hat'
    assert len(canonical['cases'])==len(rows)==3
    comparisons=[]
    for local,external,spec in zip(rows,canonical['cases'],SPECS):
        k,interval,L,mu,nu=spec
        assert external['number']==local['number']
        assert (external['k'],tuple(external['z_interval']),tuple(external['L_coefficients']),external['mu'],external['nu'])==(k,interval,L,mu,nu)
        assert external['orientation']==1 and external['tensor_degrees']==[12,5,4]
        assert external['coefficient_order']=='lexicographic(x,v,tau)'
        assert set(external['source_normalizations'])==set(NORMALIZATIONS)
        for name,(qpower,Lpower) in NORMALIZATIONS.items():
            assert external['source_normalizations'][name]=={'q_division_degree':qpower,'q_clearing_degree':Lpower}
        hashes={}
        for name in ('A1','separator'):
            dense=[value for key,value in local[name]['coefficients']]
            assert len(dense)==390 and dense==external['coefficients'][name]
            assert local[name]['minimum_coefficient']==external['minimum_coefficients'][name]
            hashed=sha256(json.dumps({'degrees':[12,5,4],'coefficients':dense},sort_keys=True,separators=(',',':')).encode()).hexdigest()
            assert hashed==external['coefficient_hashes'][name]
            local[name]['construct_convention_sha256']=hashed;hashes[name]=hashed
        comparisons.append({'number':local['number'],'k':k,'coefficient_hashes':hashes})
    return {'status':'PASS_DIRECT_CANONICAL_ALL_SIX_LISTS_AND_HASHES_MINIMA_DOMAINS_NORMALIZATIONS',
      'certificate_path':str(path.resolve()),'certificate_sha256':sha256(path.read_bytes()).hexdigest(),
      'coefficient_lists_compared':6,'coefficients_compared':2340,'cases':comparisons}

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--candidate',type=Path,default=ROOT/'experiments/round71_construct/separator_candidates.json')
    ap.add_argument('--output',type=Path,default=HERE/'separator_verification.json')
    ap.add_argument('--canonical',type=Path,default=ROOT/'experiments/round71_construct/certificate.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    model=mass_polynomials(114,-1,1,0,1)
    domain=domain_argument(model)
    # Reconstruct every source polynomial before reading/comparing root candidate terms.
    rebuilt={k:reconstruct_case(model,k) for k in (2,3)}
    candidate=json.loads(args.candidate.read_text());validate_candidate(candidate)
    rows=[]
    for number,(case,spec) in enumerate(zip(candidate['cases'],SPECS)):
        k,interval,Lcoeffs,mu,nu=spec
        low,high=map(F,interval);c,d=map(F,Lcoeffs);L=c+d*variable(0)
        raw,identities=rebuilt[k];normalizations={};cleared={}
        for name,(qpower,Lpower) in NORMALIZATIONS.items():
            normalized=divide_q(raw[name],qpower)
            assert normalized.terms==parse_records(case['normalizations'][name]['normalized_terms'])
            cleared[name]=clear_q(normalized,L,Lpower)
            q=variable(1)
            back=sum((coefficient(cleared[name],1,j)*((q*L)**j) for j in range(Lpower+1)),Poly(0))
            assert not (back-(L**Lpower)*normalized).terms
            normalizations[name]={'q_division_degree':qpower,'q_clearing_degree':Lpower,
              'normalized_sha256':digest(normalized),'cleared_sha256':digest(cleared[name]),
              'multiplication_back_identity':'PASS'}
        separator=cleared['E']-F(mu)*cleared['Fexp']-F(nu)*cleared['Ftheta']
        results={}
        for name,P in (('A1',cleared['A1']),('separator',separator)):
            box=affine_boxes(P,{0:(low,high),2:(F(1,2),F(1))})
            back=affine_boxes(box,{0:(-low/(high-low),(1-low)/(high-low)),2:(F(-1),F(1))})
            assert not (back-P).terms
            result=tensor(box,degrees_override=DEGREES,include_coefficients=True)
            assert result['coefficient_slots']==result['positive_coefficients']==390
            assert result['negative_coefficients']==0
            assert parse_records(result['coefficients'])==parse_records(case[name+'_coefficients'])
            assert result['minimum_coefficient']==case[name+'_minimum']
            results[name]=result
        rows.append({'number':number,'k':k,'z_interval':list(interval),'L_coefficients':list(Lcoeffs),
          'mu':mu,'nu':nu,'orientation':1,'normalizations':normalizations,'source_identities':identities,**results})
        print(number,k,results['A1']['minimum_coefficient'],results['separator']['minimum_coefficient'],'PASS',flush=True)
    canonical_comparison=compare_canonical(rows,args.canonical)
    mutations=[]
    for name in ('wrong_domain','negative_multiplier','wrong_q_division','wrong_case_count'):
        bad=copy.deepcopy(candidate)
        if name=='wrong_domain':bad['cases'][0]['z_interval'][0]='1'
        elif name=='negative_multiplier':bad['cases'][0]['nu']='-1'
        elif name=='wrong_q_division':bad['cases'][0]['normalizations']['E']['q_division']=8
        else:bad['cases'].pop()
        try:validate_candidate(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted mutation',name))
    forbidden=[n for n in sys.modules if n.startswith(('experiments.round71.','experiments.round71_construct.','experiments.round71_analytic.'))]
    assert not forbidden
    deps=('experiments/round71_review/separator_check.py','experiments/round71_review/algebra.py',
      'experiments/round71_review/tools.py','experiments/round62_pure_cube/universal_polynomial.py','experiments/round51/soft_orders.json')
    out={'status':'PASS_INDEPENDENT_EXACT_THETA_EXPOSURE_SEPARATORS_THREE_BOXES',
      'scope':'114-minus,A=1,k2/3,under PL71 contract; angular=radial=0,theta>=0,weak exposure when mu>0',
      'candidate_path':str(args.candidate.resolve()),'candidate_sha256':sha256(args.candidate.read_bytes()).hexdigest(),
      'canonical_comparison':canonical_comparison,
      'domain':domain,'rows':rows,'boxes':3,'A1_positive_coefficients':1170,'separator_positive_coefficients':1170,
      'coefficient_slots':2340,'positive_coefficients':2340,'inverse_basis_identities':6,
      'all_coefficients_strict':True,'excluded_faces':0,'zero_masses_admitted':True,'singular_matrices_admitted':True,
      'slope_or_matrix_division_performed':False,'rejected_mutations':mutations,
      'compiled_formalization':False,'novelty_or_priority_established':False,
      'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:out[k] for k in ('status','boxes','coefficient_slots','positive_coefficients','inverse_basis_identities','elapsed_seconds')}),flush=True)
if __name__=='__main__':main()
