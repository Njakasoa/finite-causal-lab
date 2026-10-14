#!/usr/bin/env python3
"""Check preservation, clean local development builds and completed replay artifacts."""
from pathlib import Path
import hashlib
import json
import re
import subprocess
import sys

SESSION=Path(__file__).resolve().parent
REPO=SESSION.parents[1]
ROOT=REPO/'formal/degree_six'
sha=lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
baseline=json.loads((SESSION/'causal_transport_baseline.json').read_text())
prior_path=REPO/baseline['previous_validation']
assert sha(prior_path)==baseline['previous_validation_sha256']
prior=json.loads(prior_path.read_text())
assert len(prior['source_sha256'])==341
assert all(sha(REPO/p)==h for p,h in prior['source_sha256'].items())
historical=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in historical['files'].items() if p not in allowed}
assert len(protected)==4976 and all(sha(REPO/p)==h for p,h in protected.items())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==historical['base_commit']
before=json.loads((SESSION/'causal_transport_registry_before.json').read_text())
assert sha(SESSION/'causal_transport_registry_before.json')==baseline['registry_sha256']
registry=json.loads((REPO/'reports/claims.json').read_text())
modules=['CausalControlledHistory', 'CausalControlledCalendar', 'CausalD6ControlledCalendar', 'CausalD6OperationalMinimax', 'CausalD6OptimalMachine', 'CausalD6PreparationMinimax', 'CausalD6OperationalLimits', 'CausalTransportAudit']
latest={}
for p in sorted(SESSION.glob('attempt_*.json')):
    a=json.loads(p.read_text())
    if a['module'] in {'DegreeSix.'+m for m in modules}:
        latest[a['module']]=(p,a)
assert len(latest)==8
for module,(p,a) in latest.items():
    assert a['returncode']==0
    assert sha(ROOT/(module.replace('.','/')+'.lean'))==a['source_sha256']
    log=p.with_suffix('.log')
    assert sha(log)==a['log_sha256']
    assert 'warning:' not in log.read_text() and 'error:' not in log.read_text()
assert len(list((ROOT/'DegreeSix').glob('*.lean')))+1==233
names=re.findall(r'#print axioms (\S+)',(ROOT/'DegreeSix/CausalTransportAudit.lean').read_text())
assert len(names)==len(set(names))==38
audit=latest['DegreeSix.CausalTransportAudit'][0].with_suffix('.log').read_text()
entries=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",audit)
entries += [(n,'') for n in re.findall(r"'([^']+)' does not depend on any axioms",audit)]
assert {n for n,_ in entries}==set(names)
assert all(set(a.strip() for a in axioms.split(',') if a.strip()) <=
           {'propext','Classical.choice','Quot.sound'} for _,axioms in entries)
checks={'status':'PASS_CAUSAL_TRANSPORT_PREFLIGHT','previous_inputs_preserved':341,
        'historical_files_preserved':4976,'modules':233,'new_theorems':38,
        'clean_development_modules':8,'no_commit':True,'goal_complete':False,
        'prior_validation_sha256':sha(prior_path)}
if len(sys.argv)==1:
    assert registry==before and len(registry['formal_verifications'])==24
    target=SESSION/'causal_transport_preflight.json'
else:
    assert len(sys.argv)==3 and sys.argv[1]=='--complete'
    folder=SESSION/sys.argv[2]
    report=folder/'verification.json'
    r=json.loads(report.read_text())
    assert r['status']=='PASS_LEAN_ORIGINAL_D6_MINIMAX_CONTROLLED_TRANSPORT'
    assert len(r['builds'])==233 and r['audited_declarations']==1252 and r['new_audited_declarations']==38
    assert len(r['generation'])==30 and len(r['dependencies'])==9
    assert all(sha(REPO/p)==h and sha(folder/'sources'/p)==h for p,h in r['source_sha256'].items())
    for module,a in r['builds'].items():
        assert a['returncode']==0
        assert sha(ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean'))==a['olean_sha256']
        log=folder/(module.replace('.','_')+'.log')
        assert sha(log)==a['log_sha256'] and 'warning:' not in log.read_text() and 'error:' not in log.read_text()
    for name,a in r['generation'].items():
        assert a['returncode']==0 and sha(folder/(name+'.log'))==a['log_sha256']
    assert sha(folder/'replay_phase1.json')==r['phase1_sha256']
    assert all(b['elapsed_seconds']<590 for b in r['replay_batches'])
    assert r['calendar_spectral_optimality_formalized'] and r['original_causal_minimax_spectral_lower_bound_formalized']
    assert r['causal_operational_spectral_reduction_formalized'] and r['operational_success_inverse_cube_limits_formalized']
    assert r['original_d6_minimax_attained_spectral_formula_formalized']
    assert r['all_preparation_supremum_and_minimax_equal_point_versions_formalized']
    assert r['one_optimal_machine_all_private_seed_preparation_mixtures_formalized']
    assert r['operational_success_normalized_first_order_all_q_formalized']
    assert len(registry['formal_verifications'])==25 and registry['formal_verifications'][:-1]==before['formal_verifications']
    for field in before:
        if field!='formal_verifications':
            assert registry[field]==before[field]
    assert registry['formal_verifications'][-1]['verification_sha256']==sha(report)
    integrity=json.loads((SESSION/'causal_transport_final_integrity.json').read_text())
    assert integrity['registry_sha256']==sha(REPO/'reports/claims.json')
    assert all(sha(REPO/p)==h for p,h in integrity['source_sha256'].items())
    checks.update(status='PASS_CAUSAL_TRANSPORT_COMPLETION',verification=str(report.relative_to(REPO)),
                  verification_sha256=sha(report),audited_declarations=1252,formal_entries=25,
                  generators=30,dependencies=9,frozen_inputs=len(r['source_sha256']),
                  replay_batches=r['replay_batches'],elapsed_seconds=r['elapsed_seconds'],
                  original_minimax_lower_bound_only=False,operational_minimax_equality=True)
    target=SESSION/'causal_transport_completion_checks.json'
target.write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks))
