#!/usr/bin/env python3
"""Verify G039 before new research and save a non-mutating baseline."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FORMAL = REPO / 'formal/degree_six'
CERT = REPO / 'experiments/lean_global_20261012/validation_039/verification.json'
FINAL = REPO / 'experiments/general_class_limit_finalization_20261014/final_integrity.json'
MANU = REPO / 'experiments/manuscript_general_class_limit_sync_20261014/verification.json'
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

assert not (HERE / 'baseline.json').exists(), 'Baseline is immutable'
assert sha(CERT) == 'b53e340e5de8395f3386489d53f378786966536cbc05e91ea2f03ab93aaf7ff2'
assert sha(FINAL) == '265fbfff8a5719bf637c04e7d38f7a0916d9f38266c63e4900077ed5b97a869d'
assert sha(MANU) == '4e98b91f6b20094179d1ab9719af3fa3a31d84c2fa3859b8135714466faa0dd1'
r, f, m = read(CERT), read(FINAL), read(MANU)
assert r['status'] == 'PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT'
assert f['status'] == 'PASS_GENERAL_RATIONAL_DENSITY_CLASS_LIMIT_FINALIZATION'
assert m['status'] == 'PASS_WSL_MANUSCRIPT_V0_16_GENERAL_CLASS_LIMIT_SYNC'
assert len(r['builds']) == 434 and r['audited_declarations'] == 2761
assert len(r['source_sha256']) == 1407 and len(r['generation']) == 46
for rel, digest in r['source_sha256'].items():
    assert sha(REPO / rel) == digest, rel
    assert sha(CERT.parent / 'sources' / rel) == digest, rel
for module, entry in r['builds'].items():
    rel = module.replace('.', '/') + '.olean'
    assert entry['returncode'] == 0
    assert sha(FORMAL / '.lake/build/lib/lean' / rel) == entry['olean_sha256'], module
    assert sha(CERT.parent / 'compiled' / rel) == entry['olean_sha256'], module
    assert sha(CERT.parent / (module.replace('.', '_') + '.log')) == entry['log_sha256']
sources = {str(p.relative_to(FORMAL)) for p in (FORMAL / 'DegreeSix').rglob('*.lean')}
sources.add('DegreeSix.lean')
assert sources == {module.replace('.', '/') + '.lean' for module in r['builds']}
for key in ('finalization_artifacts_sha256', 'state_documents_sha256'):
    for rel, digest in f[key].items():
        assert sha(REPO / rel) == digest, rel
assert sha(REPO / 'reports/claims.json') == f['registry_sha256']
assert sha(REPO / 'experiments/lean_general_rational_density_20261014/notes/session.md') == f['session_notes_sha256']
for key, mapping in m.items():
    if key.endswith('artifacts_sha256'):
        for rel, digest in mapping.items():
            assert sha(REPO / rel) == digest, rel
for p in read(FORMAL / 'lake-manifest.json')['packages']:
    assert subprocess.check_output(['git', '-C', str(FORMAL / '.lake/packages' / p['name']),
                                   'rev-parse', 'HEAD'], text=True).strip() == p['rev'] == r['dependencies'][p['name']]
head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip()
assert head == r['base_commit']
registry = read(REPO / 'reports/claims.json')
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 41
assert f['goal_complete'] is False
oldbase = read(REPO / 'experiments/lean_general_rational_density_20261014/baseline.json')
manuscripts = dict(m['frozen_previous_manuscript_artifacts_sha256'])
for rel in ('manuscripts/degree_six/main_v0_16.tex', 'manuscripts/degree_six/main_v0_16.pdf'):
    manuscripts[rel] = sha(REPO / rel)
verifications = dict(oldbase['preserved_manuscript_verification_artifacts'])
verifications.update({rel: digest for rel, digest in m['artifacts_sha256'].items()
                      if rel.startswith('experiments/')})
verifications[str(MANU.relative_to(REPO))] = sha(MANU)
assert len(manuscripts) == 30 and len(verifications) == 201
(HERE / 'registry_before.json').write_bytes((REPO / 'reports/claims.json').read_bytes())
(HERE / 'compile.py').write_bytes((REPO / 'experiments/lean_general_rational_density_20261014/compile.py').read_bytes())
(HERE / 'notes').mkdir(exist_ok=True)
write(HERE / 'baseline.json', {
    'status': 'PASS_G039_PREVIOUS_MILESTONE_REVALIDATED', 'previous_goal_turn': 'progress',
    'base_commit': head, 'previous_validation': str(CERT.relative_to(REPO)),
    'previous_validation_sha256': sha(CERT), 'previous_final_integrity': str(FINAL.relative_to(REPO)),
    'previous_final_integrity_sha256': sha(FINAL), 'previous_registry_sha256': sha(REPO / 'reports/claims.json'),
    'previous_inputs_sha256': r['source_sha256'], 'previous_builds': r['builds'],
    'previous_audited_declarations': r['audited_declarations'], 'previous_generation': r['generation'],
    'dependencies': r['dependencies'], 'preserved_manuscript_artifacts': manuscripts,
    'preserved_manuscript_verification_artifacts': verifications,
    'preserved_scratch_artifacts': oldbase['preserved_scratch_artifacts'],
    'preserved_finalization_artifacts': f['finalization_artifacts_sha256'],
    'goal_complete': False, 'fcl073_full_claim_closed': False, 'fcl075_full_claim_closed': False,
    'novelty_established': False, 'external_publication': False,
})
print(json.dumps({'status': 'PASS_G039_PREVIOUS_MILESTONE_REVALIDATED',
                  'compiled_modules': 434, 'audited_declarations': 2761,
                  'preserved_inputs': 1407, 'manuscripts': 30,
                  'manuscript_verification_artifacts': len(verifications), 'goal_complete': False}))
