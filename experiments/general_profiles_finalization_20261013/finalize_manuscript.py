#!/usr/bin/env python3
"""Integrate the reviewed WSL0.10 manuscript and preserve the full local lot."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
math_path = REPO / 'experiments/lean_global_20261012/validation_034/verification.json'
math = read(math_path)
assert sha(math_path) == '729081af844c3f8e7b5862b1a5f56a2db8afb810573244e08e0bbc5b43d47e8d'
manu_path = REPO / 'experiments/manuscript_general_profiles_sync_20261013/verification.json'
manu = read(manu_path)
assert sha(manu_path) == 'ead058cc998a424c93b3549f47c2d869c5023557c9a789b4bf47d6860543bda6'
assert manu['status'] == 'PASS_WSL_MANUSCRIPT_V0_10_GENERAL_PROFILES_SYNC'
assert manu['lean_validation_sha256'] == sha(math_path)
for p, h in manu['artifacts_sha256'].items():
    assert sha(REPO / p) == h, p
for p, h in math['source_sha256'].items():
    assert sha(REPO / p) == h and sha(math_path.parent / 'sources' / p) == h, p
for module, d in math['builds'].items():
    rel = module.replace('.', '/') + '.olean'
    assert sha(REPO / 'formal/degree_six/.lake/build/lib/lean' / rel) == d['olean_sha256']
    assert sha(math_path.parent / 'compiled' / rel) == d['olean_sha256']
base = read(REPO / 'experiments/lean_general_profiles_20261013/baseline.json')
for p, h in base['preserved_manuscript_artifacts'].items():
    assert sha(REPO / p) == h, p
assert len(base['preserved_manuscript_artifacts']) == 16
assert manu['all_14_mathematical_statements_and_13_proofs_preserved'] is True
assert manu['all_15_bibliographic_entries_preserved'] is True
assert manu['previous_v0_2_through_v0_9_preserved'] is True
registry = REPO / 'reports/claims.json'
assert sha(registry) == read(HERE / 'registry_integration.json')['registry_after_sha256']
data = read(registry)
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 36
assert not any(d['version'] == '0.10-local' for d in data['manuscript_drafts'])
data['manuscript_drafts'].append(manu['registry_draft'])
data['manuscript_outputs'].append(manu['registry_output'])
write(registry, data)
for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md']:
    p = REPO / name
    s = p.read_text()
    s = s.replace('Manuscrits 0.2–0.9 préservés ; synchronisation 0.10 en cours.',
        'Manuscrits 0.2–0.9 préservés. Le manuscrit 0.10-local et son PDF WSL de 28 pages sont synchronisés avec G034 : 95 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références antérieurs préservés.')
    p.write_text(s)
p = REPO / 'manuscripts/degree_six/README.md'
s = p.read_text(); pos = s.index('\n') + 1
p.write_text(s[:pos] + '\n## Version 0.10-local — G034\n\n'
    'Source `main_v0_10.tex`, PDF `main_v0_10.pdf`, 28 pages, compilé dans WSL avec Tectonic épinglé, hors ligne. Certificat `experiments/manuscript_general_profiles_sync_20261013/verification.json`, SHA `ead058cc998a424c93b3549f47c2d869c5023557c9a789b4bf47d6860543bda6`. '
    'Les 14 énoncés, 13 preuves, 15 références et 16 artefacts des versions 0.2–0.9 sont préservés ; 95 noms Lean audités. G034 couvre 373 modules/2414 déclarations.\n\n'
    'La couverture nouvelle distingue profils centrés de tous les minimiseurs, première limite de racine, paramètres scalaires, déficits tensoriels et récupération IG conditionnelle. FCL-073/075 restent partiels : expansion λ/M, pont causal général et limites IG complètes ouverts. La flèche de statut page1 a été corrigée dans attempt003 ; le certificat et les essais précédents sont conservés. Aucun audit primaire nouveau, commit, soumission ou publication.\n\n' + s[pos:])
exceptions = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
    'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p: h for p, h in read(REPO / 'experiments/lean_global_20261012/baseline_sha256.json')['files'].items()
    if p not in exceptions}
assert len(protected) == 4976
for p, h in protected.items():
    assert sha(REPO / p) == h, p
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == base['base_commit']
goal = read(HERE / 'goal_checkpoint.json')
assert goal['goal']['status'] == 'active'
policy = REPO / 'experiments/claude_cli_policy_20261013/policy.json'
policy_data = read(policy)
assert policy_data['max_agentic_turns'] == 1 and policy_data['timeout_seconds'] == 2700
assert policy_data['effort'] == 'high' and policy_data['max_output_tokens_per_turn'] == 128000
policy_runner = policy.with_name('run.py')
preflight = read(policy.parent / 'preflight_final/prepared_command.json')
assert preflight['runner_sha256'] == sha(policy_runner)
reports = [REPO / 'experiments/manuscript_general_profiles_sync_20261013/verification_independent_review.md',
    policy.parent / 'policy_review.md']
assert all(p.exists() for p in reports)
write(HERE / 'final_integrity.json', {
    'status': 'PASS_GENERAL_CENTERED_PROFILES_FINALIZATION',
    'math_validation_sha256': sha(math_path), 'manuscript_validation_sha256': sha(manu_path),
    'frozen_inputs_preserved': len(math['source_sha256']), 'compiled_modules_preserved': len(math['builds']),
    'protected_historical_files_preserved': len(protected), 'old_manuscript_artifacts_preserved': 16,
    'new_manuscript_artifacts_verified': len(manu['artifacts_sha256']),
    'registry_claims': 262, 'registry_formal_verifications': 36, 'registry_sha256': sha(registry),
    'source_sha256': manu['registry_draft']['source_sha256'], 'pdf_sha256': manu['registry_output']['sha256'],
    'independent_reviews_sha256': {str(p.relative_to(REPO)): sha(p) for p in reports},
    'claude_policy_sha256': sha(policy), 'claude_runner_sha256': sha(policy_runner),
    'base_commit': base['base_commit'], 'goal_status': 'active', 'goal_complete': False,
    'fcl073_full_claim_closed': False, 'fcl075_full_claim_closed': False,
    'external_publication': False, 'novelty_established': False})
print(json.dumps({'status': 'PASS_GENERAL_CENTERED_PROFILES_FINALIZATION',
    'sha256': sha(HERE / 'final_integrity.json'), 'inputs': len(math['source_sha256']),
    'modules': len(math['builds']), 'manuscript_pages': manu['pages'], 'goal_status': 'active'}))
