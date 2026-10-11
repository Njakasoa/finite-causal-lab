"""Independent exact audit of the five integer-disjunction pilot domains70."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from math import prod
import signal
import time
from experiments.round69_certificate_review.algebra import affine_row
from .pilot_check import (ROOT,HERE,SOURCE,reconstruct,substitute_a,cell_check,verify_coverage)

CANDIDATE=ROOT/'experiments/round70/integer_partition_pilot.json'
BRANCHES=('a0_ge2','a0_eq1_k1','a0_eq1_k2','a0_eq1_k3','a0_eq1_k4')


def branch_rows(base,branch):
    if branch=='a0_ge2':
        added=[(0,1,0,-2,0)]
    else:
        assert branch in BRANCHES[1:]
        k=int(branch[-1])
        added=[(0,1,0,-1,0),(0,-1,0,1,0),(-1,0,1,0,k),(1,0,-1,0,-k),
               (0,0,0,8,-3*k-1),(0,0,0,-2,2*k+1),(1,0,0,2,-4*k)]
    return sorted(set(base)|{tuple(map(F,row)) for row in added})


def check_disjunction_identities(data):
    """All new inequalities follow from nonnegative mass sums, not a grid."""
    hard_cells,hard,hd,_=data['layers'][0]
    soft_cells,soft,sd,_=data['layers'][1]
    def mass_sum(cells,base,direction,chosen,scale=F(1)):
        indices=[cells.index(key) for key in chosen]
        assert sum(direction[i] for i in indices)==0
        return sum((base[i]*scale for i in indices),0)
    upper=mass_sum(hard_cells,hard,hd,(('line',(2,0)),('cube',(0,1,1))))
    lower=mass_sum(hard_cells,hard,hd,(('line',(1,0)),('cube',(0,0,1))),F(1,2))
    softsum=mass_sum(soft_cells,soft,sd,(('line',(1,1)),('line',(2,0))))
    records=[]
    for k in range(1,5):
        expected=((0,8,-3*k-1),(0,-2,2*k+1),(1,2,-4*k))
        for polynomial,target in zip((upper,lower,softsum),expected):
            c,alpha,rho,p,q=affine_row(polynomial)
            # alpha=p,rho=1-k*q: the resulting affine coordinates are1,p,q.
            assert (c+rho,alpha+p,q-k*rho)==tuple(map(F,target))
        # upper+8*(2q-p)=3*(5-k)*q. Since2q-p>0 at a physical
        # point and q>0, the same upper>=0 excludes all integer k>=5.
        assert 16-(3*k+1)==3*(5-k)
        records.append({'k':k,'mass_sum_affine_rows_order_1_p_q':[list(map(str,r)) for r in expected]})
    return {'partition':'a0>=2 or a0=1,k=r-b0 in{1,2,3,4}',
      'k_upper_bound_identity':'upper+8*(2q-p)=3*(5-k)*q; upper>=0,2q-p>0,q>0 imply k<5',
      'exact_mass_sum_identities':'PASS','branches':records}


def relaxed_counterexamples(data,Q):
    examples=[(2,('7/800','49/50','7/800','1/100'),
                 '-2977404469389/655360000000000000000000'),
              (3,('5/2432','605/608','5/2432','1/608'),
                 '-2457366474915/27611867714016404964477239296')]
    rows=[]
    for k,coordinates,expected in examples:
        profile=tuple(map(F,coordinates));domain_rows=branch_rows(data['margin_rows'],f'a0_eq1_k{k}')
        margins=[row[0]+sum(x*y for x,y in zip(row[1:],profile)) for row in domain_rows]
        assert all(v>=0 for v in margins)
        U=8*profile[2]-(3*k+1)*profile[3]
        assert U==0
        coefficients=[F(0)]*5
        for key,value in Q.terms.items():
            assert key[5]==0
            coefficients[key[4]]+=value*prod(x**n for x,n in zip(profile,key[:4]))
        value=sum(coefficients,F(0));assert value==F(expected) and value<0
        # A strict counterexample inside a<1 of the same relaxed profile.
        interior=None
        for n in range(1,13):
            a=1-F(1,10**n)
            evaluated=sum((c*a**j for j,c in enumerate(coefficients)),F(0))
            if evaluated<0:
                interior=(a,evaluated);break
        assert interior is not None
        l,r=1/profile[2],1/profile[3]
        assert l.denominator>1
        rows.append({'k':k,'profile_order_alpha_rho_p_q':list(map(str,profile)),
            'domain_membership':'PASS_EXACT_ALL_AFFINE_ROWS_NONNEGATIVE','upper_margin_U':str(U),
            'vanishing_affine_rows':sum(v==0 for v in margins),
            'Q_at_a1':str(value),'Q_at_a1_matches_root':'PASS',
            'interior_a':str(interior[0]),'Q_at_interior_a':str(interior[1]),
            'l':str(l),'r':str(r),'l_is_not_integer':True,
            'status':'COUNTEREXAMPLE_TO_RELAXED_BRANCH_Q_POSITIVITY_ONLY'})
    return rows


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'integer_verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    candidate=json.loads(CANDIDATE.read_text());ledger=json.loads(SOURCE.read_text())
    assert candidate['status']=='BOUNDED_EXACT_INTEGER_RESULTANT_PILOT'
    assert [c['branch'] for c in candidate['cases']]==list(BRANCHES)
    data,Q,source=reconstruct(114,-1,ledger)
    disjunction=check_disjunction_identities(data);counterexamples=relaxed_counterexamples(data,Q);P=substitute_a(Q.terms)
    rows,geometries=[],[]
    for case in candidate['cases']:
        assert (case['index'],case['sign'],case['context'])==(114,-1,[1,0,1])
        branch=case['branch'];domain=case['domain']
        geometry=verify_coverage(domain,branch_rows(data['margin_rows'],branch))
        geometries.append({'branch':branch,**geometry})
        assert [r['number'] for r in case['rows']]==list(range(len(domain['simplices'])))
        assert [r['simplex'] for r in case['rows']]==domain['simplices']
        points=[tuple(map(F,p)) for p in domain['vertices']]
        for row in case['rows']:
            vertices=[points[i] for i in row['simplex']];vertices += [vertices[0]]*(5-len(vertices))
            result=cell_check(P,vertices)
            for key in ('coefficient_slots','retained_coefficients','positive_coefficients','negative_coefficients','minimum_coefficient'):
                assert result[key]==row[key],('integer pilot disagreement',branch,row['number'],key)
            assert result['strict_on_physical_half_open_a']==row['strict_physical_domain']
            rows.append({'index':114,'sign':-1,'context':[1,0,1],'branch':branch,
                'number':row['number'],'simplex':row['simplex'],**result})
        print(branch,len(case['rows']),geometry['dimension'],'PASS_RECONSTRUCTION',flush=True)
    unresolved=[{'branch':r['branch'],'number':r['number'],'negative_coefficients':r['negative_coefficients'],
                 'negative_examples':r['negative_examples']} for r in rows if not r['strict_on_physical_half_open_a']]
    assert [(r['branch'],r['number']) for r in unresolved]==[('a0_ge2',0),('a0_eq1_k2',0),('a0_eq1_k3',0)]
    deps=('experiments/round70_certificate_review/integer_check.py','experiments/round70_certificate_review/pilot_check.py',
      'experiments/round69_certificate_review/algebra.py','experiments/round69_certificate_review/check.py',
      'experiments/round62_pure_cube/universal_polynomial.py','experiments/round64_review/coverage.py',
      'experiments/round64_review/inventory.py','experiments/round51/soft_orders.json',
      'experiments/round69_construct/resultants.json','experiments/round70/integer_partition_pilot.json')
    out={'status':'PARTIAL_INDEPENDENT_EXACT_INTEGER_REVIEW_22_OF_25',
      'scope':'Integer disjunction114-minus; three unresolved certificate cells retained; no general exclusion',
      'cells':len(rows),'strict_cells':len(rows)-len(unresolved),'unresolved_cells':unresolved,
      'coefficient_slots':sum(r['coefficient_slots'] for r in rows),
      'positive_coefficients':sum(r['positive_coefficients'] for r in rows),
      'negative_coefficients':sum(r['negative_coefficients'] for r in rows),
      'excluded_faces':sum(len(r['excluded_faces']) for r in rows),'source':source,
      'integer_disjunction':disjunction,'relaxed_counterexamples':counterexamples,'geometries':geometries,'rows':rows,
      'general_114_minus_exclusion_established':False,'compiled_formalization':False,
      'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:out[k] for k in ('status','cells','strict_cells','coefficient_slots','positive_coefficients','negative_coefficients','excluded_faces','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
