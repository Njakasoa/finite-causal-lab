"""Independent exact certificate audit of the five positive resultant cells.

The source/resultant and all Bernstein arithmetic use local or frozen
independent69 code. No root discovery/LP/Bernstein import, even transitively.
One process, standard library/Fraction, alarm540seconds.
"""
import argparse
import copy
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import signal
import sys
import time
from .pilot_check import (ROOT,HERE,SOURCE,reconstruct,substitute_a,cell_check,
    verify_coverage,rational_hash)

DEFAULT_CANDIDATE=ROOT/'experiments/round70/certificate.json'
CANONICAL_PROOF=ROOT/'proofs/pure_line_positive_resultant_obstruction.md'


def validate_header(cert):
    assert cert['status']=='RATIONAL_RESULTANT_POSITIVITY_CERTIFICATE'
    assert cert['context']==[1,0,1]
    assert cert['a_interval']==['1/2','1'] and cert['a_upper_endpoint_excluded'] is True
    assert cert['factor_identity']=='E=36*C*(p+q)*Q'
    assert cert['positive_factor_on_physical_domain']=='36*C*(p+q)'
    assert [(c['index'],c['sign']) for c in cert['cases']]==[(114,1),(115,1)]
    assert sum(len(c['cells']) for c in cert['cases'])==5
    for case in cert['cases']:
        assert case['context']==[1,0,1]
        assert case['profile_degree']==10 and case['a_degree']==4 and case['v_degree']==0
        assert [r['number'] for r in case['cells']]==list(range(len(case['cells'])))
        assert [r['simplex'] for r in case['cells']]==case['domain']['simplices']
        assert all(r['orientation']==1 for r in case['cells'])


def verify(cert):
    validate_header(cert)
    assert cert['source_path']=='experiments/round69_construct/resultants.json'
    assert cert['source_sha256']==hashlib.sha256(SOURCE.read_bytes()).hexdigest()
    ledger=json.loads(SOURCE.read_text());rows,sources,geometries=[],[],[]
    for case in cert['cases']:
        index,sign=case['index'],case['sign']
        data,Q,source=reconstruct(index,sign,ledger);sources.append(source)
        assert source['quotient_sha256']==case['quotient_sha256']
        geometry=verify_coverage(case['domain'],data['margin_rows'])
        geometries.append({'index':index,'sign':sign,**geometry})
        points=[tuple(map(F,p)) for p in case['domain']['vertices']]
        P=substitute_a(Q.terms)
        for row in case['cells']:
            vertices=[points[i] for i in row['simplex']];vertices += [vertices[0]]*(5-len(vertices))
            result=cell_check(P,vertices)
            assert result['strict_on_physical_half_open_a'] is True
            assert result['negative_coefficients']==0
            rows.append({'index':index,'sign':sign,'context':[1,0,1],
                'number':row['number'],'simplex':row['simplex'],'orientation':1,**result})
        print(index,sign,len(case['cells']),'PASS',flush=True)
    assert len(rows)==5
    return rows,sources,geometries



def compare_root(rows,path):
    """Read the root outcome only after independent reconstruction completed."""
    root=json.loads(path.read_text())
    assert root['cells']==len(rows)==5
    assert root['coefficient_slots']==sum(r['coefficient_slots'] for r in rows)==25025
    assert root['positive_coefficients']==sum(r['positive_coefficients'] for r in rows)==18060
    assert root['excluded_faces']==sum(len(r['excluded_faces']) for r in rows)==19
    assert root['arithmetic_exceptional_faces']==0
    assert root['general_114_minus_exclusion_established'] is False
    assert len(root['rows'])==len(rows)
    keys=('index','sign','number','simplex','coefficient_slots','positive_coefficients',
          'rational_coefficient_sha256')
    for independent,external in zip(rows,root['rows']):
        assert all(independent[k]==external[k] for k in keys)
        local_faces=[(tuple(f['face']),tuple(f['physical_zero_coordinates']))
                     for f in independent['excluded_faces']]
        root_faces=[(tuple(f['face']),tuple(f['zero_constraints']))
                    for f in external['excluded_faces']]
        assert sorted(local_faces)==sorted(root_faces)
    return {'status':'PASS_ALL_FIVE_RATIONAL_HASHES_AND_NINETEEN_FACES',
            'path':str(path.resolve()),'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),
            'rows_compared':len(rows),'excluded_faces_compared':19}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--candidate',type=Path,default=DEFAULT_CANDIDATE)
    ap.add_argument('--output',type=Path,default=HERE/'verification.json')
    ap.add_argument('--root-verification',type=Path,default=ROOT/'experiments/round70/verification.json')
    args=ap.parse_args();signal.alarm(540);started=time.monotonic()
    cert=json.loads(args.candidate.read_text())
    rows,sources,geometries=verify(cert)
    comparison=compare_root(rows,args.root_verification)
    mutations=[]
    for name in ('missing_cell','wrong_context','closed_a_upper_endpoint','negative_orientation'):
        bad=copy.deepcopy(cert)
        if name=='missing_cell':bad['cases'][0]['cells'].pop()
        elif name=='wrong_context':bad['context']=[1,0,-1]
        elif name=='closed_a_upper_endpoint':bad['a_upper_endpoint_excluded']=False
        else:bad['cases'][0]['cells'][0]['orientation']=-1
        try:validate_header(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted mutation',name))
    forbidden=('experiments.round62_pure_cube.probe_universal','experiments.round63_review.transforms',
      'experiments.round40_central.rational_lp','experiments.round64_double.strict_probe',
      'experiments.round64_review.check','experiments.round66_review.model',
      'experiments.round68_review.full_stationarity','experiments.round68.probe','experiments.round68.model',
      'experiments.round68.transform','experiments.round68.inequalities','experiments.round69_construct.resultant',
      'experiments.round70.resultant_probe')
    assert not any(m in sys.modules for m in forbidden)
    deps=('experiments/round70_certificate_review/check.py','experiments/round70_certificate_review/pilot_check.py',
      'experiments/round69_certificate_review/algebra.py','experiments/round69_certificate_review/check.py',
      'experiments/round62_pure_cube/universal_polynomial.py','experiments/round64_review/coverage.py',
      'experiments/round64_review/inventory.py','experiments/round51/soft_orders.json',
      'experiments/round69_construct/resultants.json','proofs/pure_line_positive_resultant_obstruction.md')
    out={'status':'PASS_INDEPENDENT_EXACT_POSITIVE_RESULTANT_114_PLUS_115_PLUS',
      'scope':'114+/115+,hard10,t>1; IG/CP/PB,T3,eight positive integer populations,seven soft columns tight; zero masses/singular matrices included; 114-minus remains open',
      'candidate_path':str(args.candidate.resolve()),'candidate_sha256':hashlib.sha256(args.candidate.read_bytes()).hexdigest(),
      'cells':len(rows),'coefficient_slots':sum(r['coefficient_slots'] for r in rows),
      'positive_coefficients':sum(r['positive_coefficients'] for r in rows),
      'excluded_faces':sum(len(r['excluded_faces']) for r in rows),
      'strict_anchor_faces':sum(len(r['strict_anchor_witnesses']) for r in rows),
      'arithmetic_exceptional_faces':0,'inverse_basis_identities':len(rows),
      'sources':sources,'geometries':geometries,'rows':rows,'rejected_mutations':mutations,
      'comparison_with_root':comparison,'canonical_proof_path':str(CANONICAL_PROOF.relative_to(ROOT)),
      'canonical_proof_sha256':hashlib.sha256(CANONICAL_PROOF.read_bytes()).hexdigest(),
      'factor_identity':'E=36*C*(p+q)*Q','pointwise_division_performed':False,
      'a_upper_endpoint_excluded':True,'general_114_minus_exclusion_established':False,
      'forbidden_imports_confirmed_absent':list(forbidden),'compiled_formalization':False,
      'dependencies_sha256':{p:hashlib.sha256((ROOT/p).read_bytes()).hexdigest() for p in deps},
      'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:out[k] for k in ('status','cells','coefficient_slots','positive_coefficients','excluded_faces','strict_anchor_faces','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
