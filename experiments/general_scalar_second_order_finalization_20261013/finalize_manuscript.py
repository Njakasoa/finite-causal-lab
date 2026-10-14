#!/usr/bin/env python3
"""Integrate the independently reviewed local WSL0.11 and freeze final evidence."""
from pathlib import Path
import hashlib
import json
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
math_path = REPO / 'experiments/lean_global_20261012/validation_035/verification.json'
math = read(math_path)
assert sha(math_path) == '195e01e3496238ae0bbd49a0d063b33f2016d6f260f7da3f711976c1cf78b69c'
assert math['status'] == 'PASS_LEAN_GENERAL_SECOND_ORDER_AND_IG_RECOVERY'
assert len(math['builds']) == 381 and math['audited_declarations'] == 2456
assert len(math['source_sha256']) == 695
manu_path = REPO / 'experiments/manuscript_general_scalar_second_order_sync_20261013/verification.json'
manu = read(manu_path)
assert manu['status'] == 'PASS_WSL_MANUSCRIPT_V0_11_GENERAL_SCALAR_SECOND_ORDER_SYNC'
assert manu['version'] == '0.11-local' and manu['lean_validation_sha256'] == sha(math_path)
assert manu['all_14_mathematical_statements_and_13_proofs_preserved'] is True
assert manu['all_15_bibliographic_entries_preserved'] is True
assert manu['previous_v0_2_through_v0_10_preserved'] is True
assert len(manu['audited_lean_identifiers']) == 104
for mapping in ['artifacts_sha256', 'frozen_previous_manuscript_artifacts_sha256',
                'frozen_previous_verification_artifacts_sha256']:
    for p, h in manu[mapping].items():
        assert sha(REPO / p) == h, p
assert len(manu['frozen_previous_manuscript_artifacts_sha256']) == 18
assert len(manu['frozen_previous_verification_artifacts_sha256']) == 33
for p, h in math['source_sha256'].items():
    assert sha(REPO / p) == h and sha(math_path.parent / 'sources' / p) == h, p
for module, d in math['builds'].items():
    rel = module.replace('.', '/') + '.olean'
    assert sha(REPO / 'formal/degree_six/.lake/build/lib/lean' / rel) == d['olean_sha256']
    assert sha(math_path.parent / 'compiled' / rel) == d['olean_sha256']
base = read(REPO / 'experiments/lean_general_scalar_second_order_20261013/baseline.json')
for p, h in base['preserved_manuscript_artifacts'].items():
    assert sha(REPO / p) == h, p
reviews = [HERE / 'math_independent_review.md', HERE / 'manuscript_independent_review.md']
assert all(p.exists() for p in reviews)
assert sha(math_path) in reviews[0].read_text()
assert sha(manu_path) in reviews[1].read_text()
source = REPO / 'manuscripts/degree_six/main_v0_11.tex'
pdf = source.with_suffix('.pdf')
registry = REPO / 'reports/claims.json'
assert sha(registry) == read(HERE / 'registry_integration.json')['registry_after_sha256']
data = read(registry)
assert len(data['claims']) == 262 and len(data['formal_verifications']) == 37
assert not any(d['version'] == '0.11-local' for d in data['manuscript_drafts'])
draft = {'date': '2026-10-13', 'version': '0.11-local',
    'source': str(source.relative_to(REPO)), 'source_sha256': sha(source),
    'status': 'G035 synchronisé : expansions contrôlées des vrais minima relaxé/entier et incréments IG construits pour hauts communs, récupération depuis une graine explicite. FCL-073/075 complets et causal général ouverts ; non soumis.'}
output = {'date': '2026-10-13', 'version': '0.11-local', 'pages': manu['pages'],
    'path': str(pdf.relative_to(REPO)), 'sha256': sha(pdf),
    'verification': str(manu_path.relative_to(REPO)),
    'status': 'Compilation WSL Tectonic épinglée réussie ; 104 noms Lean audités, références résolues, aucun caractère manquant ni texte hors page ; non publié.'}
if 'registry_draft' in manu:
    assert manu['registry_draft']['source_sha256'] == sha(source)
    draft = manu['registry_draft']
if 'registry_output' in manu:
    assert manu['registry_output']['sha256'] == sha(pdf)
    output = manu['registry_output']
data['manuscript_drafts'].append(draft)
data['manuscript_outputs'].append(output)
write(registry, data)
for name in ['README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md']:
    p = REPO / name
    text = p.read_text()
    old = 'synchronisation 0.11 en cours.'
    assert text.count(old) == 1, name
    text = text.replace(old, f'manuscrit 0.11-local et PDF WSL de {manu["pages"]} pages synchronisés avec G035, 104 identifiants Lean audités, 14 énoncés, 13 preuves et 15 références préservés.', 1)
    p.write_text(text)
p = REPO / 'manuscripts/degree_six/README.md'
text = p.read_text(); end = text.index('\n') + 1
assert '## Version 0.11-local' not in text
p.write_text(text[:end] + '\n## Version 0.11-local — G035\n\n'
    f'Source `main_v0_11.tex`, PDF `main_v0_11.pdf`, {manu["pages"]} pages. Compilation WSL Tectonic épinglée, hors ligne, sans shell escape. '
    f'Certificat `{manu_path.relative_to(REPO)}`, SHA `{sha(manu_path)}`. '
    'Les 18 artefacts des versions 0.2–0.10, les 33 artefacts de vérification 0.10, les 14 énoncés, 13 preuves et 15 références sont préservés ; 104 identifiants Lean audités.\n\n'
    'G035 couvre 381 modules et 2456 déclarations : expansions contrôlées de λ/M et récupération IG construite depuis une vraie graine, avec un même groupe haut par mode. FCL-073/075 complets, causal général, énergie singulière générale et antériorité restent ouverts. La consultation abstraite singulière relue demeure non compilée et hors dépendances de G035. Aucun commit, push, soumission ou publication.\n\n' + text[end:])
exceptions = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
    'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {p: h for p, h in read(REPO / 'experiments/lean_global_20261012/baseline_sha256.json')['files'].items() if p not in exceptions}
assert len(protected) == 4976
for p, h in protected.items():
    assert sha(REPO / p) == h, p
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == base['base_commit']
assert read(HERE / 'goal_checkpoint.json')['goal']['status'] == 'active'
consult = REPO / 'experiments/claude_general_singular_liminf_abstract_20261013'
run = read(consult / 'run.json')
assert run['status'] == 'TERMINAL_OK' and run['num_turns'] == 1
assert run['elapsed_seconds'] <= 2700 and run['max_output_tokens_per_turn'] == 128000
assert run['max_agentic_turns'] == 1
write(HERE / 'final_integrity.json', {
    'status': 'PASS_GENERAL_SECOND_ORDER_AND_IG_RECOVERY_FINALIZATION',
    'math_validation_sha256': sha(math_path), 'manuscript_validation_sha256': sha(manu_path),
    'frozen_inputs_preserved': 695, 'compiled_modules_preserved': 381,
    'protected_historical_files_preserved': 4976,
    'old_manuscript_artifacts_preserved': 18,
    'old_manuscript_verification_artifacts_preserved': 33,
    'new_manuscript_artifacts_verified': len(manu['artifacts_sha256']),
    'registry_claims': 262, 'registry_formal_verifications': 37,
    'registry_sha256': sha(registry), 'source_sha256': sha(source), 'pdf_sha256': sha(pdf),
    'independent_reviews_sha256': {str(p.relative_to(REPO)): sha(p) for p in reviews},
    'abstract_consultation_sha256': {str((consult / f).relative_to(REPO)): sha(consult / f)
        for f in ['prompt.txt', 'prepared_command.json', 'run.json', 'result.json', 'response.md',
                  'root_reconciliation.md', 'independent_liminf_review.md', 'approval_review.json']},
    'private_source_files_transmitted_in_consultation': 0,
    'base_commit': base['base_commit'], 'goal_status': 'active', 'goal_complete': False,
    'fcl073_full_claim_closed': False, 'fcl075_full_claim_closed': False,
    'external_publication': False, 'novelty_established': False})
print(json.dumps({'status': 'PASS_GENERAL_SECOND_ORDER_AND_IG_RECOVERY_FINALIZATION',
    'sha256': sha(HERE / 'final_integrity.json'), 'manuscript_pages': manu['pages'],
    'inputs': 695, 'modules': 381, 'goal_status': 'active'}))
