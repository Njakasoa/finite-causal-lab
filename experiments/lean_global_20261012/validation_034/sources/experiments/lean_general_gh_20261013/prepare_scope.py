#!/usr/bin/env python3
"""Freeze the general GH value theorem separately from open classification."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
spec = importlib.util.spec_from_file_location('gh_generator', SESSION / 'generate_audit.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
notes = ['gh_root_scope.md', 'gh_masses_scope.md', 'gh_finite_scope.md',
         'gh_relaxed_scope.md', 'scalar_lower_scope.md', 'gh_minimum_scope.md',
         'gh_scalar_maximum_scope.md', 'gh_scalar_lower_independent_review.md',
         'gh_root_finite_independent_review.md', 'gh_scalar_maximum_independent_review.md',
         'gh_relaxed_independent_review.md', 'root_gh_review.md']
paths = [REPO / 'formal/degree_six/DegreeSix' / (m + '.lean') for m in g.PROOFS]
paths += [SESSION / n for n in notes]
assert all(p.exists() for p in paths)
names = g.names()
required = ['DegreeSix.GeneralTensor.finite_gh_relaxed_minimum',
            'DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup',
            'DegreeSix.GeneralTensor.integral_margins_scalar_lower',
            'DegreeSix.GeneralTensor.finite_gh_cp_reference',
            'DegreeSix.GeneralTensor.gh_root_exists_gt_one',
            'DegreeSix.GeneralTensor.gh_root_unique_positive',
            'DegreeSix.GeneralTensor.finite_gh_unique_scalar_maximizer']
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
scope = {
    'status': 'REVIEWED_GENERAL_GH_RELAXED_MINIMUM', 'date': '2026-10-13',
    'proof_modules': list(g.PROOFS), 'reviewed_source_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
    'fcl061_correspondence': {
        'full_claim_closed': False,
        'parameter_range': 'm,T>=2, q>=1, 0<r<m; includes b=0 and k=0,T-1',
        'actual_relaxed_domain': 'real nonnegative tensor, mass m*q+r, all one-index margins natural',
        'norm': 'true supremum on T independent nonnegative lT unit vectors; boundary included',
        'finite_parameters': 'n=m*q+r; H=r*(q+1); k=T*H/n; b=T*H%n; a=n-b>0',
        'value_and_attainment': 'COMPILED',
        'true_scalar_supremum_on_all_positive_z': 'COMPILED',
        'positive_stationary_root_existence_and_uniqueness': 'COMPILED',
        'unique_scalar_maximum_all_q': 'COMPILED',
        'hypotheses_not_assumed': ['initial margin balance', 'central support', 'symmetry',
            'connectivity', 'positive stationary root', 'candidate existence'],
        'core_theorems': required,
        'all_minimizers_necessary_structure': 'OPEN',
        'general_causal_bridge': 'OPEN',
    },
    'balancing': {'domain_compact_nonempty': True, 'true_norm_continuous': True,
        'actual_minimum_attained': True, 'independent_mode_permutation_invariance': True,
        'slice_mixture_contraction': True, 'unit_margin_transfer': True,
        'terminating_balanced_minimizer_exists': True, 'all_minimizers_balanced': False},
    'scalar_lower_bound': {'all_integral_margin_real_competitors': True,
        'independent_high_groups_derived': True, 'all_integer_layer_chord': True,
        'initial_symmetry_balance_support_not_assumed': True},
    'remaining_obligations': [
        'FCL-061 necessary margin/layer-degree structure for ALL relaxed minimizers',
        'General q<lambda<q+1 bounds in their full formal signatures',
        'FCL-062 exact integer attainment divisibility and general operational interpretation',
        'General FCL-071 construction and FCL-072 structure for all integer minimizers outside D6',
        'General non-D6 integer-gap limits and causal/spectral operational bridge',
        'NP53.2 full first-layer ray matching and NP53.3 strict liminf for fixed integer increments',
        'NP53.4 actual rational energy denominator height and explicit polynomial derivative constant',
        'NP53.5-6 full semilinear/Presburger consequences and minimal-field realization of the D6 witness',
        'Weighted requirements, old-normalization conversion and exhaustive historical correspondence',
        'External novelty/prior-art audit remains incomplete',
    ],
    'general_pb_fcl140_remains_closed_in_G028_scope': True,
    'np53_1_remains_compiled_in_G029_scope': True,
    'goal_complete': False, 'new_primary_literature_audit': False, 'novelty_established': False,
    'subagents': 'gpt-6-sol Max; no Ultra', 'external_publication': False,
}
write(SESSION / 'scope.json', scope)
print(json.dumps({'status': scope['status'], 'reviewed_files': len(paths), 'development_attempts': len(attempts)}))
