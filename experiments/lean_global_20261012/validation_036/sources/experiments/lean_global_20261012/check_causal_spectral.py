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
baseline=json.loads((SESSION/'causal_spectral_baseline.json').read_text())
prior_path=REPO/baseline['previous_validation']
assert sha(prior_path)==baseline['previous_validation_sha256']
prior=json.loads(prior_path.read_text())
assert len(prior['source_sha256'])==322
assert all(sha(REPO/p)==h for p,h in prior['source_sha256'].items())
historical=json.loads((SESSION/'baseline_sha256.json').read_text())
allowed={'AGENTS.md','README.md','STATE.md','RESEARCH_QUESTION.md','formal/degree_six/README.md','manuscripts/degree_six/README.md','reports/claims.json'}
protected={p:h for p,h in historical['files'].items() if p not in allowed}
assert len(protected)==4976 and all(sha(REPO/p)==h for p,h in protected.items())
assert subprocess.check_output(['git','rev-parse','HEAD'],cwd=REPO,text=True).strip()==historical['base_commit']
before=json.loads((SESSION/'causal_spectral_registry_before.json').read_text())
assert sha(SESSION/'causal_spectral_registry_before.json')==baseline['registry_sha256']
registry=json.loads((REPO/'reports/claims.json').read_text())
modules=['CausalCalendarSpectralBound','TensorAdditiveVariation','TensorCellBasis','TensorPositiveStationarity','CausalIncidenceCompletion','CausalPositiveSpectralCalendar','CausalEmissionCompactness','TensorPositiveRegularization','CausalCalendarSpectralAttainment','CausalCalendarSpectralOptimality','CausalD6SpectralLowerBound','CausalSpectralAudit']
latest={}
for p in sorted(SESSION.glob('attempt_*.json')):
    a=json.loads(p.read_text())
    if a['module'] in {'DegreeSix.'+m for m in modules}:
        latest[a['module']]=(p,a)
assert len(latest)==12
for module,(p,a) in latest.items():
    assert a['returncode']==0
    assert sha(ROOT/(module.replace('.','/')+'.lean'))==a['source_sha256']
    log=p.with_suffix('.log')
    assert sha(log)==a['log_sha256']
    assert 'warning:' not in log.read_text() and 'error:' not in log.read_text()
assert len(list((ROOT/'DegreeSix').glob('*.lean')))+1==225
names=re.findall(r'#print axioms (\S+)',(ROOT/'DegreeSix/CausalSpectralAudit.lean').read_text())
assert len(names)==len(set(names))==57
audit=latest['DegreeSix.CausalSpectralAudit'][0].with_suffix('.log').read_text()
entries=re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]",audit)
entries += [(n,'') for n in re.findall(r"'([^']+)' does not depend on any axioms",audit)]
assert {n for n,_ in entries}==set(names)
assert all(set(a.strip() for a in axioms.split(',') if a.strip()) <=
           {'propext','Classical.choice','Quot.sound'} for _,axioms in entries)
checks={'status':'PASS_CAUSAL_SPECTRAL_PREFLIGHT','previous_inputs_preserved':322,
        'historical_files_preserved':4976,'modules':225,'new_theorems':57,
        'clean_development_modules':12,'no_commit':True,'goal_complete':False,
        'prior_validation_sha256':sha(prior_path)}
if len(sys.argv)==1:
    assert registry==before and len(registry['formal_verifications'])==23
    target=SESSION/'causal_spectral_preflight.json'
else:
    assert len(sys.argv)==3 and sys.argv[1]=='--complete'
    folder=SESSION/sys.argv[2]
    report=folder/'verification.json'
    r=json.loads(report.read_text())
    assert r['status']=='PASS_LEAN_CALENDAR_SPECTRAL_OPTIMALITY_CAUSAL_LOWER_BOUND'
    assert len(r['builds'])==225 and r['audited_declarations']==1214 and r['new_audited_declarations']==57
    assert len(r['generation'])==29 and len(r['dependencies'])==9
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
    assert not r['causal_operational_spectral_reduction_formalized'] and not r['operational_success_inverse_cube_limits_formalized']
    assert len(registry['formal_verifications'])==24 and registry['formal_verifications'][:-1]==before['formal_verifications']
    for field in before:
        if field!='formal_verifications':
            assert registry[field]==before[field]
    assert registry['formal_verifications'][-1]['verification_sha256']==sha(report)
    integrity=json.loads((SESSION/'causal_spectral_final_integrity.json').read_text())
    assert integrity['registry_sha256']==sha(REPO/'reports/claims.json')
    assert all(sha(REPO/p)==h for p,h in integrity['source_sha256'].items())
    checks.update(status='PASS_CAUSAL_SPECTRAL_COMPLETION',verification=str(report.relative_to(REPO)),
                  verification_sha256=sha(report),audited_declarations=1214,formal_entries=24,
                  generators=29,dependencies=9,frozen_inputs=len(r['source_sha256']),
                  replay_batches=r['replay_batches'],elapsed_seconds=r['elapsed_seconds'],
                  original_minimax_lower_bound_only=True,operational_minimax_equality=False)
    target=SESSION/'causal_spectral_completion_checks.json'
target.write_text(json.dumps(checks,indent=2)+'\n')
print(json.dumps(checks))
