#!/usr/bin/env python3
"""Revalidate and freeze G040 before opening the causal-horizon research lot."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
FORMAL = REPO / 'formal/degree_six'
CERT = REPO / 'experiments/lean_global_20261012/validation_040/verification.json'
FINAL = REPO / 'experiments/general_class_positivity_finalization_20261014/final_integrity.json'
MANU = REPO / 'experiments/manuscript_general_class_positivity_sync_20261014/verification.json'
OLD_BASE = REPO / 'experiments/lean_general_class_positivity_20261014/baseline.json'
REGISTRY = REPO / 'reports/claims.json'
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')

assert not (HERE / 'baseline.json').exists(), 'Baseline is immutable'
assert sha(CERT) == 'f84c236b3d838ea05422b41bc6f2bb3d060dfe414c9ded944270cdb032f0afef'
assert sha(FINAL) == '64a8b9344d868d29b1915c22ba5fa63efaf5e1c43be25ae4abf07aacb63e8948'
assert sha(MANU) == '418410172e31200974533925a7cb6642dcf003cb5b138c4cf9e4e57f2c9c82a2'
r, f, m, old = read(CERT), read(FINAL), read(MANU), read(OLD_BASE)
assert r['status'] == 'PASS_LEAN_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_AND_KERNEL'
assert f['status'] == 'PASS_GENERAL_CLASS_POSITIVITY_INVERSE_POWER_KERNEL_FINALIZATION'
assert m['status'] == 'PASS_WSL_MANUSCRIPT_V0_17_GENERAL_CLASS_POSITIVITY_SYNC'
assert f['math_validation_sha256'] == sha(CERT)
assert f['manuscript_validation_sha256'] == sha(MANU)
assert r['base_commit'] == f['base_commit']
assert len(r['builds']) == 446 and r['audited_declarations'] == 2830
assert r['new_audited_declarations'] == f['new_audited_declarations'] == 69
assert len(r['source_sha256']) == f['frozen_inputs_preserved'] == 1603
assert len(r['generation']) == f['generation_checks'] == 47
assert r['historical_files_preserved'] == 4976
assert f['compiled_modules_preserved'] == 446
assert f['old_manuscript_artifacts_preserved'] == 30
assert f['old_manuscript_verification_artifacts_preserved'] == 201
assert f['old_scratch_artifacts_preserved'] == 63
assert f['old_finalization_artifacts_preserved'] == 15
assert len(f['finalization_artifacts_sha256']) == 16
assert f['goal_complete'] is False
assert f['fcl073_full_claim_closed'] is False
assert f['fcl075_full_claim_closed'] is False
assert f['d6_operational_bridge_closed'] is False
assert r['novelty_established'] is False and r['external_publication'] is False

# Recheck every frozen research input both in the live repository and in G040's
# local source snapshot; a matching hash is required on both sides.
for rel, digest in r['source_sha256'].items():
    assert sha(REPO / rel) == digest, rel
    assert sha(CERT.parent / 'sources' / rel) == digest, rel

# Recheck the actual compiler outputs and the archived copies of every object
# and log, not merely the JSON claims in the certificate.
for module, entry in r['builds'].items():
    rel = module.replace('.', '/') + '.olean'
    assert entry['returncode'] == 0
    assert sha(FORMAL / '.lake/build/lib/lean' / rel) == entry['olean_sha256'], module
    assert sha(CERT.parent / 'compiled' / rel) == entry['olean_sha256'], module
    assert sha(CERT.parent / (module.replace('.', '_') + '.log')) == entry['log_sha256'], module
sources = {str(p.relative_to(FORMAL)) for p in (FORMAL / 'DegreeSix').rglob('*.lean')}
sources.add('DegreeSix.lean')
assert sources == {module.replace('.', '/') + '.lean' for module in r['builds']}

for name, entry in r['generation'].items():
    assert entry['returncode'] == 0, name
    assert sha(CERT.parent / (name + '.log')) == entry['log_sha256'], name

manifest = read(FORMAL / 'lake-manifest.json')
assert len(manifest['packages']) == 9
for package in manifest['packages']:
    name, revision = package['name'], package['rev']
    actual = subprocess.check_output(
        ['git', '-C', str(FORMAL / '.lake/packages' / name), 'rev-parse', 'HEAD'],
        text=True).strip()
    assert actual == revision == r['dependencies'][name], name

head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip()
assert head == r['base_commit'] == f['base_commit']
registry = read(REGISTRY)
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 42
assert sha(REGISTRY) == f['registry_sha256']
assert sha(REGISTRY) == '1aa4f96ebd0fcca7f47e85ffab6ee6f1b37b7d1c5a64b5a5b7c63f75c0ae0956'

# Finalization and session-note evidence is independently hash-checked.
for rel, digest in f['finalization_artifacts_sha256'].items():
    assert sha(REPO / rel) == digest, rel
for rel, digest in f['state_documents_sha256'].items():
    assert sha(REPO / rel) == digest, rel
session_notes = REPO / f['session_notes']
assert session_notes.is_file() and sha(session_notes) == f['session_notes_sha256']

# Retain the 32 manuscript files for versions 0.2--0.17, the 254 non-manuscript
# verification artifacts, the 63 older scratch artifacts, and all 16 G040
# finalization artifacts. Earlier maps are checked before they are extended.
for key in ('frozen_previous_manuscript_artifacts_sha256',
            'frozen_previous_verification_artifacts_sha256', 'artifacts_sha256'):
    for rel, digest in m[key].items():
        assert sha(REPO / rel) == digest, rel
for rel, digest in old['preserved_scratch_artifacts'].items():
    assert sha(REPO / rel) == digest, rel
for rel, digest in old['preserved_finalization_artifacts'].items():
    assert sha(REPO / rel) == digest, rel

manuscripts = dict(m['frozen_previous_manuscript_artifacts_sha256'])
for rel in ('manuscripts/degree_six/main_v0_17.tex',
            'manuscripts/degree_six/main_v0_17.pdf'):
    manuscripts[rel] = sha(REPO / rel)
assert len(manuscripts) == 32
verifications = dict(old['preserved_manuscript_verification_artifacts'])
verifications.update({rel: digest for rel, digest in m['artifacts_sha256'].items()
                      if rel.startswith('experiments/')})
verifications[str(MANU.relative_to(REPO))] = sha(MANU)
assert len(verifications) == 254
scratch = dict(old['preserved_scratch_artifacts'])
assert len(scratch) == 63
finalization = dict(f['finalization_artifacts_sha256'])
assert len(finalization) == 16

(HERE / 'registry_before.json').write_bytes(REGISTRY.read_bytes())
(HERE / 'compile.py').write_bytes(
    (REPO / 'experiments/lean_general_class_positivity_20261014/compile.py').read_bytes())
(HERE / 'notes').mkdir(exist_ok=True)
write(HERE / 'baseline.json', {
    'status': 'PASS_G040_PREVIOUS_MILESTONE_REVALIDATED',
    'previous_goal_turn': 'progress',
    'base_commit': head,
    'previous_validation': str(CERT.relative_to(REPO)),
    'previous_validation_sha256': sha(CERT),
    'previous_final_integrity': str(FINAL.relative_to(REPO)),
    'previous_final_integrity_sha256': sha(FINAL),
    'previous_manuscript_validation': str(MANU.relative_to(REPO)),
    'previous_manuscript_validation_sha256': sha(MANU),
    'previous_registry_sha256': sha(REGISTRY),
    'previous_inputs_sha256': r['source_sha256'],
    'previous_builds': r['builds'],
    'previous_audited_declarations': r['audited_declarations'],
    'previous_generation': r['generation'],
    'dependencies': r['dependencies'],
    'preserved_manuscript_artifacts': manuscripts,
    'preserved_manuscript_verification_artifacts': verifications,
    'preserved_scratch_artifacts': scratch,
    'preserved_finalization_artifacts': finalization,
    'session_notes': str(session_notes.relative_to(REPO)),
    'session_notes_sha256': f['session_notes_sha256'],
    'registry_claims': len(registry['claims']),
    'registry_formal_verifications': len(registry['formal_verifications']),
    'goal_complete': False,
    'fcl073_full_claim_closed': False,
    'fcl075_full_claim_closed': False,
    'd6_operational_bridge_closed': False,
    'novelty_established': False,
    'external_publication': False,
})
print(json.dumps({
    'status': 'PASS_G040_PREVIOUS_MILESTONE_REVALIDATED',
    'compiled_modules': len(r['builds']),
    'audited_declarations': r['audited_declarations'],
    'frozen_inputs': len(r['source_sha256']),
    'generation_checks': len(r['generation']),
    'manuscripts': len(manuscripts),
    'manuscript_verification_artifacts': len(verifications),
    'scratch_artifacts': len(scratch),
    'finalization_artifacts': len(finalization),
    'registry_claims': len(registry['claims']),
    'formal_verifications': len(registry['formal_verifications']),
    'base_commit': head,
    'goal_complete': False,
}, ensure_ascii=False))
