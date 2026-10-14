#!/usr/bin/env python3
"""Freeze the complete GH minimizer characterization and its explicit limits."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
spec = importlib.util.spec_from_file_location('gh_minimizers_generator', SESSION / 'generate_audit.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
notes = ['gh_bounds_scope.md', 'margin_rigidity_scope.md', 'stationarity_scope.md',
         'row_layers_scope.md', 'gh_minimizers_scope.md', 'root_equality_scope.md',
         'root_gh_minimizers_review.md', 'norm_independent_review.md',
         'row_layers_independent_review.md', 'gh_minimizers_independent_review.md']
paths = [REPO / 'formal/degree_six/DegreeSix' / (m + '.lean') for m in g.PROOFS]
paths += [SESSION / n for n in notes]
assert all(p.exists() for p in paths)
names = g.names()
required = ['DegreeSix.GeneralTensor.finite_gh_all_relaxed_minimizers_iff',
            'DegreeSix.GeneralTensor.finite_gh_row_layer_profile_necessary',
            'DegreeSix.GeneralTensor.finite_gh_row_layer_profile_sufficient',
            'DegreeSix.GeneralTensor.all_relaxed_minimizers_scalar_structure',
            'DegreeSix.GeneralTensor.positive_maximizer_weighted_margins',
            'DegreeSix.GeneralTensor.finite_gh_minimizer_margin_rigidity',
            'DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_between_margins',
            'DegreeSix.GeneralTensor.finite_gh_row_layer_certificate',
            'DegreeSix.GeneralTensor.power_chord_eq_iff']
assert set(required) <= set(names)
attempts = sorted(SESSION.glob('*_attempt_[0-9]*.json'))
files = {}
successes = 0
for p in attempts:
    d = json.loads(p.read_text())
    assert sha(p.with_suffix('.lean')) == d['source_sha256']
    assert sha(p.with_suffix('.log')) == d['log_sha256']
    successes += d['returncode'] == 0
    for f in (p, p.with_suffix('.lean'), p.with_suffix('.log')):
        files[str(f.relative_to(REPO))] = sha(f)
write(SESSION / 'development_attempt_manifest.json', {
    'status': 'ALL_LOCAL_ATTEMPTS_ARCHIVED_WITH_EXACT_SOURCE',
    'counts': {'attempts': len(attempts), 'successes': successes,
               'failed_or_timed_out_attempts': len(attempts) - successes, 'files': len(files)},
    'files_sha256': files,
})
prior = json.loads((REPO / 'experiments/lean_global_20261012/validation_030/verification.json').read_text())
correspondence = dict(prior['general_gh_scope']['fcl061_correspondence'])
correspondence.update(full_claim_closed=True,
    all_minimizers_necessary_structure='COMPILED',
    all_minimizers_sufficient_structure='COMPILED',
    strict_bounds_q_lambda_q_plus_one='COMPILED',
    independent_high_groups_in_original_coordinates='COMPILED',
    four_constant_layer_degrees='COMPILED',
    core_theorems=correspondence['core_theorems'] + required,
    tensorial_scope_only=True)
scope = {
    'status': 'REVIEWED_GENERAL_GH_ALL_MINIMIZERS', 'date': '2026-10-13',
    'proof_modules': list(g.PROOFS),
    'reviewed_source_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
    'fcl061_correspondence': correspondence,
    'positive_stationarity': {
        'all_mT_independent_coordinates': True,
        'true_global_maximum': True,
        'strict_positive_test_derived_for_every_minimizer': True,
        'arbitrary_boundary_maximizer_stationarity_claimed': False},
    'integer_layer_equality': {'all_natural_indices': True, 'z_strictly_gt_one': True,
        'equality_exactly_k_or_k_plus_one': True, 'zero_cells_allowed': True},
    'remaining_obligations': [
        'FCL-062 exact integer attainment divisibility and general operational interpretation',
        'General FCL-071 construction and FCL-072 structure for all integer minimizers outside D6',
        'General non-D6 integer-gap limits and causal/spectral operational bridge',
        'NP53.2 full first-layer ray matching and NP53.3 strict liminf for fixed integer increments',
        'NP53.4 actual rational energy denominator height and explicit polynomial derivative constant',
        'NP53.5-6 full semilinear/Presburger consequences and minimal-field realization of the D6 witness',
        'Weighted requirements, old-normalization conversion and exhaustive historical correspondence',
        'External novelty/prior-art audit remains incomplete'],
    'general_pb_fcl140_remains_closed_in_G028_scope': True,
    'np53_1_remains_compiled_in_G029_scope': True,
    'goal_complete': False, 'new_primary_literature_audit': False,
    'novelty_established': False, 'subagents': 'gpt-6-sol Max; no Ultra',
    'external_publication': False,
}
write(SESSION / 'scope.json', scope)
print(json.dumps({'status': scope['status'], 'reviewed_files': len(paths),
                  'development_attempts': len(attempts), 'new_theorems': len(names)}))
