#!/usr/bin/env python3
"""Audit G039 and manuscript 0.16 after integration, without replaying old gates."""
from pathlib import Path
import hashlib
import json
import re
import subprocess

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[1]
LOT = REPO / 'experiments/lean_general_rational_density_20261014'
GLOBAL = REPO / 'experiments/lean_global_20261012'
FORMAL = REPO / 'formal/degree_six'
CERT = GLOBAL / 'validation_039/verification.json'
MANU = REPO / 'experiments/manuscript_general_class_limit_sync_20261014/verification.json'
read = lambda p: json.loads(p.read_text())
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

base = read(LOT / 'baseline.json')
r = read(CERT)
m = read(MANU)
assert sha(CERT) == read(HERE / 'independent_global_review.json')['verification_sha256']
assert r['status'] == 'PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT'
assert m['status'] == 'PASS_WSL_MANUSCRIPT_V0_16_GENERAL_CLASS_LIMIT_SYNC'
assert m['lean_validation_sha256'] == sha(CERT)
assert len(r['builds']) == 434 and r['audited_declarations'] == 2761
assert r['new_audited_declarations'] == 80 and r['freshly_recompiled_modules'] == 13
assert r['preserved_compiled_modules'] == 421 and r['previous_milestone_inputs_preserved'] == 1117
assert len(r['source_sha256']) > 1117 and len(r['generation']) == 46
assert len(r['dependencies']) == 9 and len(r['axiom_audit']) == 2761
allowed = {'propext', 'Classical.choice', 'Quot.sound'}
assert all(set(a) <= allowed for a in r['axiom_audit'].values())
for rel, digest in r['source_sha256'].items():
    assert sha(REPO / rel) == digest, rel
    assert sha(CERT.parent / 'sources' / rel) == digest, rel
for module, data in r['builds'].items():
    rel = module.replace('.', '/') + '.olean'
    assert data['returncode'] == 0
    assert sha(FORMAL / '.lake/build/lib/lean' / rel) == data['olean_sha256'], module
    assert sha(CERT.parent / 'compiled' / rel) == data['olean_sha256'], module
    log = CERT.parent / (module.replace('.', '_') + '.log')
    assert sha(log) == data['log_sha256'], module
    assert 'warning:' not in log.read_text() and 'error:' not in log.read_text(), module
for name, data in r['generation'].items():
    assert data['returncode'] == 0
    assert sha(CERT.parent / (name + '.log')) == data['log_sha256'], name
for package in read(FORMAL / 'lake-manifest.json')['packages']:
    revision = subprocess.check_output([
        'git', '-C', str(FORMAL / '.lake/packages' / package['name']), 'rev-parse', 'HEAD'
    ], text=True).strip()
    assert revision == package['rev'] == r['dependencies'][package['name']]
assert subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=REPO, text=True).strip() == base['base_commit']

prior = REPO / base['previous_validation']
previous_final = REPO / base['previous_final_integrity']
assert sha(prior) == base['previous_validation_sha256']
assert sha(previous_final) == base['previous_final_integrity_sha256']
assert len(base['preserved_finalization_artifacts']) == 16
assert read(previous_final)['math_validation_sha256'] == sha(prior)
old_final = REPO / 'experiments/general_minimizer_extraction_finalization_20261013/final_integrity.json'
assert sha(old_final) == read(previous_final)['previous_G037_final_integrity_sha256']
old = read(old_final)
for key in ('previous_integrity_chain_sha256', 'independent_reviews_sha256',
            'abstract_consultation_sha256', 'finalization_scripts_sha256'):
    for rel, digest in old[key].items():
        assert sha(REPO / rel) == digest, rel

attempt_files = {}
for rel in r['source_sha256']:
    if Path(rel).name == 'development_attempt_manifest.json':
        for file, digest in read(REPO / rel)['files_sha256'].items():
            assert sha(REPO / file) == digest, file
            if file in attempt_files:
                assert attempt_files[file] == digest, file
            attempt_files[file] = digest
manifest = read(LOT / 'development_attempt_manifest.json')
assert manifest['counts'] == r['development_attempts']
assert manifest['counts']['files'] == 3*manifest['counts']['attempts']
assert manifest['counts']['successes'] + manifest['counts']['failed_or_timed_out_attempts'] == manifest['counts']['attempts']
exceptions = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
              'formal/degree_six/README.md', 'manuscripts/degree_six/README.md', 'reports/claims.json'}
protected = {rel: digest for rel, digest in read(GLOBAL / 'baseline_sha256.json')['files'].items()
             if rel not in exceptions}
assert len(protected) == 4976
for rel, digest in protected.items():
    assert sha(REPO / rel) == digest, rel
for key, count in (('preserved_manuscript_artifacts', 28),
                   ('preserved_manuscript_verification_artifacts', 155),
                   ('preserved_scratch_artifacts', 63), ('preserved_finalization_artifacts', 16)):
    assert len(base[key]) == count
    for rel, digest in base[key].items():
        assert sha(REPO / rel) == digest, rel
for key, mapping in m.items():
    if key.endswith('artifacts_sha256'):
        for rel, digest in mapping.items():
            assert sha(REPO / rel) == digest, rel
assert len(m['audited_lean_identifiers']) == 154
assert len(set(m['audited_lean_identifiers'])) == 154
assert set(m['audited_lean_identifiers']) <= set(r['axiom_audit'])
for key in ('all_14_mathematical_statements_and_13_proofs_preserved',
            'all_15_bibliographic_entries_preserved', 'all_139_previous_lean_identifiers_preserved'):
    assert m[key] is True, key
assert m['outside_page_text'] == [] and m['new_overfull_warnings'] == []
assert m['unresolved_references'] is False and m['missing_characters'] is False

registry = read(REPO / 'reports/claims.json')
before = read(LOT / 'registry_before.json')
assert len(registry['claims']) == 262 and len(registry['formal_verifications']) == 41
assert [a['id'] for a, b in zip(before['claims'], registry['claims']) if a != b] == ['FCL-075']
assert registry['formal_verifications'][:-1] == before['formal_verifications']
assert registry['manuscript_drafts'][:-1] == before['manuscript_drafts']
assert registry['manuscript_outputs'][:-1] == before['manuscript_outputs']
assert registry['formal_verifications'][-1]['verification_sha256'] == sha(CERT)
assert registry['manuscript_drafts'][-1] == m['registry_draft']
assert registry['manuscript_outputs'][-1] == m['registry_output']
for key in before:
    if key not in {'claims', 'formal_verifications', 'manuscript_drafts', 'manuscript_outputs', 'note', 'audit_date'}:
        assert registry[key] == before[key], key
assert sha(REPO / 'reports/claims.json') == read(HERE / 'manuscript_integration.json')['registry_after_sha256']
scope = r['general_rational_density_class_limit_scope']
claims = scope['claims']
for key in ('rational_density_all_feasible_ig_fibers_formalized',
            'same_fiber_same_zero_support_preserved',
            'ereal_energy_convergence_for_all_feasible_targets_formalized',
            'regular_positive_localization_majorants_formalized',
            'general_true_integer_minimum_limit_proved',
            'classwise_true_integer_minimum_limit_proved',
            'class_limit_included_after_compilation_and_independent_review'):
    assert claims[key] is True, key
for key in ('goal_complete', 'fcl073_full_claim_closed', 'fcl075_full_claim_closed',
            'unrestricted_cross_residue_limit_asserted', 'novelty_established', 'external_publication'):
    assert claims[key] is False, key
assert r['general_true_integer_minimum_limit_proved'] is True
assert r['classwise_true_integer_minimum_limit_proved'] is True
assert r['goal_complete'] is False and m['goal_complete'] is False
assert read(HERE / 'goal_checkpoint.json')['goal']['status'] == 'active'
review = read(HERE / 'independent_global_review.json')
assert review['returncode'] == 0 and review['verification_sha256'] == sha(CERT)
reviews = [HERE / name for name in ('independent_global_review.md', 'manuscript_independent_review.md',
                                   'review_finalization_scripts.md')]
assert all(path.exists() for path in reviews)

consult = REPO / 'experiments/claude_general_maximizer_normalization_abstract_20261014'
run = read(consult / 'run.json')
assert run['status'] == 'TERMINAL_OK' and run['returncode'] == 0
assert run['max_agentic_turns'] == run['num_turns'] == 1
assert run['timeout_seconds'] == 2700 and run['max_output_tokens_per_turn'] == 128000
assert run['tools_enabled'] is False and run['automatic_relaunch'] is False
assert run['elapsed_seconds'] < 2700 and not run['timed_out'] and not run['cleanup_reap_pending']
assert sha(consult / 'result.json') == run['result_sha256']
assert sha(consult / 'prompt.txt') == run['prompt_sha256']
assert (consult / 'response.md').read_text() == read(consult / 'result.json')['result'] + '\n'
assert run['authorization'] == 'Conserver le CLI et la limite stricte de 45 minutes'

result = {
    'status': 'PASS_GENERAL_RATIONAL_DENSITY_CLASS_LIMIT_FINALIZATION',
    'math_validation_sha256': sha(CERT), 'manuscript_validation_sha256': sha(MANU),
    'previous_final_integrity_sha256': sha(previous_final), 'previous_G037_final_integrity_sha256': sha(old_final),
    'frozen_inputs_preserved': len(r['source_sha256']), 'compiled_modules_preserved': len(r['builds']),
    'audited_declarations': 2761, 'new_audited_declarations': 80,
    'archived_development_attempt_files_verified': len(attempt_files), 'current_attempt_files_verified': manifest['counts']['files'],
    'protected_historical_files_preserved': 4976, 'old_manuscript_artifacts_preserved': 28,
    'old_manuscript_verification_artifacts_preserved': 155, 'old_scratch_artifacts_preserved': 63,
    'new_manuscript_artifacts_verified': len(m['artifacts_sha256']),
    'registry_claims': 262, 'registry_formal_verifications': 41,
    'registry_sha256': sha(REPO / 'reports/claims.json'),
    'source_sha256': m['registry_draft']['source_sha256'], 'pdf_sha256': m['registry_output']['sha256'],
    'manuscript_pages': m['pages'], 'base_commit': base['base_commit'],
    'independent_reviews_sha256': {str(path.relative_to(REPO)): sha(path) for path in reviews},
    'finalization_scripts_sha256': {str(path.relative_to(REPO)): sha(path) for path in HERE.glob('*.py')},
    'finalization_artifacts_sha256': {str(path.relative_to(REPO)): sha(path) for path in HERE.iterdir()
                                    if path.is_file() and path.name != 'final_integrity.json'},
    'state_documents_sha256': {str((REPO / name).relative_to(REPO)): sha(REPO / name) for name in
                              ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'formal/degree_six/README.md',
                               'manuscripts/degree_six/README.md')},
    'goal_checkpoint_sha256': sha(HERE / 'goal_checkpoint.json'),
    'next_work_plan_sha256': sha(HERE / 'next_goal_plan.md'),
    'session_notes_sha256': sha(LOT / 'notes/session.md'),
    'claude_limsup_consultation_status': run['status'], 'private_source_files_transmitted_in_consultation': 0,
    'extended_energy_regularization_closed': True, 'uniform_period_rational_seeded_recovery_closed': True,
    'rational_ereal_energy_density_closed': True,
    'canonical_exceptional_kernel_identity_formalized': True,
    'rational_density_closed': True, 'class_liminf_closed': True, 'class_limsup_closed': True,
    'class_integer_minimum_limit_closed': True, 'unrestricted_cross_residue_limit_asserted': False,
    'goal_status': 'active', 'goal_complete': False, 'fcl073_full_claim_closed': False,
    'fcl075_full_claim_closed': False, 'novelty_established': False, 'external_publication': False,
}
path = HERE / 'final_integrity.json'
assert not path.exists(), 'Final integrity report is immutable'
path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
print(json.dumps({'status': result['status'], 'sha256': sha(path), 'goal_complete': False}))
