"""Independent exact pilot of all36 coarse resultant cells; partial verdict.

Only frozen independent69 and geometric64 arithmetic is imported. No root
moments, Bernstein, affine converter, resultant or LP is imported, including
transitively. Every experiment uses one process and alarm540seconds.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from math import comb
from pathlib import Path
import signal
import sys
import time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round69_certificate_review.algebra import mass_polynomials
from experiments.round69_certificate_review.check import (add_term,cleaned,evaluate,
    affine_expansion,monomials_to_bernstein,inverse_bernstein,rational_hash,strict_faces)
from experiments.round64_review.coverage import verify as verify_coverage

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
SOURCE=ROOT/'experiments/round69_construct/resultants.json'
DIAGNOSTIC=ROOT/'experiments/round70/cover_all_cells.json'


def t_coefficient(poly,n):
    assert all(k[5]<=1 for k in poly.terms)
    return Poly({key[:5]+(0,):value for key,value in poly.terms.items() if key[5]==n})


def polynomial_records(records):
    assert len({tuple(r['powers']) for r in records})==len(records)
    return Poly({tuple(r['powers']):F(r['coefficient']) for r in records})


def reconstruct(index,sign,ledger):
    """Recover E from categorical69; certify the quotient by multiplication."""
    data=mass_polynomials(index,sign,1,0,1)
    angular,radial=data['angular'],data['radial']
    A0,A1=t_coefficient(angular,0),t_coefficient(angular,1)
    R0,R1=t_coefficient(radial,0),t_coefficient(radial,1)
    E=A0*R1-A1*R0
    record=next(r for r in ledger['rows'] if (r['index'],r['sign'])==(index,sign))
    assert record['context']==[1,0,1]
    assert record['positive_primitive_scalar']=='1/36'
    assert record['monomial_factor']==[0]*6
    assert [(r['factor'],r['exponent']) for r in record['divisions']]==[('C',1),('S',1)]
    C,S=data['c_scale'],variable(2)+variable(3)
    for row,P in zip(record['divisions'],(C,S)):
        assert not (polynomial_records(row['polynomial'])-P).terms
    Q=polynomial_records(record['quotient'])
    # Polynomial identity, not pointwise division, including C*S=0 boundaries.
    assert not (E-36*C*S*Q).terms
    assert all(key[5]==0 for key in Q.terms)
    assert (max(sum(k[:4]) for k in Q.terms),max(k[4] for k in Q.terms))==(10,4)
    return data,Q,{'index':index,'sign':sign,'context':[1,0,1],
        'angular_sha256':rational_hash(angular.terms),'radial_sha256':rational_hash(radial.terms),
        'resultant_sha256':rational_hash(E.terms),'quotient_sha256':rational_hash(Q.terms),
        'factor_identity':'E=36*C*(p+q)*Q','exact_multiplication_back':'PASS',
        'resultant_terms':len(E.terms),'quotient_terms':len(Q.terms)}


def substitute_a(poly,low=F(1,2),high=F(1)):
    """Direct binomial expansion; no root transform or Poly.substitute."""
    out={}
    for key,value in poly.items():
        assert key[5]==0
        for j in range(key[4]+1):
            add_term(out,key[:4]+(j,0),value*comb(key[4],j)*low**(key[4]-j)*(high-low)**j)
    return cleaned(out)


def cell_check(poly,vertices,degree=10,adegree=4):
    affine,scale=affine_expansion(poly,vertices,degree)
    coefficients,extra=monomials_to_bernstein(affine,degree,adegree,parameter_degree=0)
    assert inverse_bernstein(coefficients,degree,adegree,vdegree=0)=={k:v*extra for k,v in affine.items()}
    u=(F(1,7),F(2,7),F(1,7),F(1,7));weights=(1-sum(u),)+u
    profile=tuple(sum(w*v[i] for w,v in zip(weights,vertices)) for i in range(4))
    assert evaluate(poly,profile+(F(2,5),F(0)))==F(evaluate(affine,u+(F(2,5),F(0))),scale)
    negative={k:v for k,v in coefficients.items() if v<0}
    positive={k:v for k,v in coefficients.items() if v>0}
    exclusions,anchors=[],[]
    if not negative:exclusions,anchors=strict_faces(coefficients,vertices,degree,0)
    return {'coefficient_slots':comb(degree+4,4)*(adegree+1),
        'retained_coefficients':len(coefficients),'positive_coefficients':len(positive),
        'negative_coefficients':len(negative),
        'minimum_coefficient':str(F(min(coefficients.values(),default=0),scale*extra)),
        'rational_coefficient_sha256':rational_hash(coefficients,scale*extra),
        'negative_examples':[{'powers':list(k),'value':str(F(v,scale*extra))} for k,v in sorted(negative.items())],
        'excluded_faces':exclusions,'strict_anchor_witnesses':anchors,
        'strict_on_physical_half_open_a':not negative,'inverse_basis_identity':'PASS'}


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=HERE/'pilot_verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    diagnostic=json.loads(DIAGNOSTIC.read_text());ledger=json.loads(SOURCE.read_text())
    assert diagnostic['status']=='BOUNDED_EXACT_RESULTANT_BERNSTEIN_PILOT'
    assert diagnostic['a_segments']==1
    assert diagnostic['source_sha256']==hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    assert [(c['index'],c['sign']) for c in diagnostic['cases']]==[(114,-1),(114,1),(115,1)]
    rows,sources,geometries=[],[],[]
    for case in diagnostic['cases']:
        index,sign=case['index'],case['sign']
        data,Q,source=reconstruct(index,sign,ledger);sources.append(source)
        domain=case['domain'];geometry=verify_coverage(domain,data['margin_rows'])
        geometries.append({'index':index,'sign':sign,**geometry})
        assert case['profile_degree']==10 and case['a_degree']==4
        assert case['total_cells']==len(case['rows'])==len(domain['simplices'])
        assert [r['simplex'] for r in case['rows']]==domain['simplices']
        P=substitute_a(Q.terms)
        for point in ((F(2,7),F(3,11),F(1,13),F(1,17),F(0),F(0)),
                      (F(5,9),F(4,13),F(2,19),F(3,23),F(2,5),F(0)),
                      (F(3,5),F(2,3),F(1,4),F(1,6),F(1),F(0))):
            assert evaluate(Q.terms,point[:4]+((1+point[4])/2,F(0)))==evaluate(P,point)
        points=[tuple(map(F,v)) for v in domain['vertices']]
        for n,row in enumerate(case['rows']):
            assert row['number']==n and row['a_segment']==0 and row['a_interval']==['1/2','1']
            vertices=[points[i] for i in row['simplex']];vertices += [vertices[0]]*(5-len(vertices))
            result=cell_check(P,vertices)
            for key in ('coefficient_slots','retained_coefficients','positive_coefficients','negative_coefficients','minimum_coefficient'):
                assert result[key]==row[key],('root pilot disagreement',index,sign,n,key)
            assert result['strict_on_physical_half_open_a']==row['strict_physical_domain']
            rows.append({'index':index,'sign':sign,'context':[1,0,1],
                'number':n,'simplex':row['simplex'],'a_interval':['1/2','1'],**result})
        print(index,sign,len(case['rows']),'PASS_RECONSTRUCTION',flush=True)
    forbidden=('experiments.round62_pure_cube.probe_universal','experiments.round63_review.transforms',
      'experiments.round40_central.rational_lp','experiments.round64_double.strict_probe',
      'experiments.round64_review.check','experiments.round66_review.model',
      'experiments.round68_review.full_stationarity','experiments.round68.probe','experiments.round68.model',
      'experiments.round68.transform','experiments.round68.inequalities','experiments.round69_construct.resultant',
      'experiments.round70.resultant_probe')
    assert not any(m in sys.modules for m in forbidden)
    unresolved=[{'index':r['index'],'sign':r['sign'],'number':r['number'],
        'negative_coefficients':r['negative_coefficients'],'negative_examples':r['negative_examples']}
        for r in rows if not r['strict_on_physical_half_open_a']]
    assert [(r['index'],r['sign'],r['number']) for r in unresolved]==[(114,-1,0),(114,-1,3),(114,-1,4)]
    deps=('experiments/round70_certificate_review/pilot_check.py',
      'experiments/round69_certificate_review/algebra.py','experiments/round69_certificate_review/check.py',
      'experiments/round62_pure_cube/universal_polynomial.py','experiments/round64_review/coverage.py',
      'experiments/round64_review/inventory.py','experiments/round51/soft_orders.json',
      'experiments/round69_construct/resultants.json','experiments/round70/cover_all_cells.json')
    out={'status':'PARTIAL_EXACT_RESULTANT_REVIEW_33_OF_36_CELLS',
      'scope':'hard10,t>1; complete114+/115+; partial114-; seven soft columns tight; IG/CP/PB,T3,eight positive integer populations; zero masses/singular matrices retained',
      'cells':len(rows),'strict_cells':len(rows)-len(unresolved),'unresolved_cells':unresolved,
      'coefficient_slots':sum(r['coefficient_slots'] for r in rows),
      'positive_coefficients':sum(r['positive_coefficients'] for r in rows),
      'negative_coefficients':sum(r['negative_coefficients'] for r in rows),
      'excluded_faces':sum(len(r['excluded_faces']) for r in rows),
      'sources':sources,'geometries':geometries,'rows':rows,
      'general_114_minus_exclusion_established':False,
      'forbidden_imports_confirmed_absent':list(forbidden),'compiled_formalization':False,
      'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:out[k] for k in ('status','cells','strict_cells','coefficient_slots','positive_coefficients','negative_coefficients','excluded_faces','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
