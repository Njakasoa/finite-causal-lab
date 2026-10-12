"""Verify frozen leaves and build the77 replay configuration without services."""
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
MANIFESTS=('experiments/round77_construct/provenance.json',
           'experiments/round77_review/manifest.json',
           'experiments/round77_singular/manifest.json')


def digest(path):return sha256(path.read_bytes()).hexdigest()


def verify(name):
    path=ROOT/name;document=json.loads(path.read_text())
    assert document['status'].startswith('FROZEN'),(name,document['status'])
    checked={};owned=0
    for key in ('files','read_dependencies','sha256','files_sha256','source_sha256'):
        if key not in document:continue
        rows=document.get(key,{})
        if not isinstance(rows,dict):continue
        for name,value in rows.items():
            target=ROOT/name
            if not target.is_file():target=path.parent/name
            expected=value['sha256'] if isinstance(value,dict) else value
            assert digest(target)==expected,str(target)
            if isinstance(value,dict) and 'bytes' in value:assert target.stat().st_size==value['bytes']
            checked[str(target.relative_to(ROOT))]=expected
        if key in ('files','files_sha256'):owned=len(rows)
    for key in ('owned_files','historical_read_dependencies','independent_review_read_dependencies'):
        if key not in document:continue
        rows=document.get(key,[])
        if not isinstance(rows,list):continue
        for row in rows:
            target=ROOT/row['path'];assert digest(target)==row['sha256'],row['path']
            if 'bytes' in row:assert target.stat().st_size==row['bytes']
            checked[row['path']]=row['sha256']
        if key=='owned_files':owned=len(rows)
    assert checked and owned>0,name
    return {'owned_files':owned,'verified_entries':len(checked)}


def main():
    counts={name:verify(name) for name in MANIFESTS}
    additional=[
      ('experiments.round77_singular.check_classification','experiments/round77_singular/classification_verification.json'),
      ('experiments.round77_singular.check_reduction_bridge','experiments/round77_singular/reduction_bridge_verification.json'),
      ('experiments.round77_construct.check_continuous_roots','experiments/round77_construct/continuous_roots_verification.json'),
      ('experiments.round77_classical.check','experiments/round77_classical/verification.json'),
      ('experiments.round77.check_public_review','experiments/round77/public_review_verification.json')]
    for module,expected in additional:
        assert json.loads((ROOT/expected).read_text())['status'].startswith('PASS'),module
    totals=json.loads((HERE/'aggregation_audit.json').read_text())
    sg=json.loads((ROOT/'experiments/round77_review/final_auxiliary/connectivity/connectivity_verification.json').read_text())
    bridge=json.loads((ROOT/'experiments/round77_singular/reduction_bridge_verification.json').read_text())
    assert len(sg['polynomial_identities'])==102
    assert len(sg['nontrivial_unoriented_cuts'])==127
    config={'leaf_manifest_sha256':{name:digest(ROOT/name) for name in MANIFESTS},
       'leaf_counts':counts,
       'additional_auxiliary_checks':[{'module':m,'expected':e} for m,e in additional],
       'actual_new_checks_expected':6+3+len(additional),
       'scientific_summary':{k:totals[k] for k in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces','rejected_mutations')},
       'fully_excluded_labels':totals['fully_excluded_labels'],
       'remaining_mixed_labels':4,'remaining_outside_alignment_labels':0,
       'independent_supports_not_closed':154,'SG77_partition_count':4140,
       'claude77_timeout_seconds':3600,'global_replay_status':'PENDING_AT_FREEZE'}
    config['scientific_summary'].update({
       'SG77_symbolic_identities':len(sg['polynomial_identities']),
       'SG77_independent_cuts':len(sg['nontrivial_unoriented_cuts']),
       'IC76_pencil_bridge':bridge['pencil_count'],
       'IC76_endpoint_checks':bridge['endpoint_checks'],
       'IC76_critical_value_checks':bridge['critical_polynomial_value_checks'],
       'classical_exact_groups':10,'public_claude_calls':2,
       'bounded_profiles_are_not_universal_proof':True})
    (HERE/'leaf_verification.json').write_text(json.dumps({'status':'PASS','leaves':counts},indent=2)+'\n')
    (HERE/'freeze_config.json').write_text(json.dumps(config,indent=2)+'\n')
    print(json.dumps({'status':'PASS_FROZEN_LEAVES','leaves':counts,
                      'actual_new_checks_expected':config['actual_new_checks_expected']}))


if __name__=='__main__':main()
