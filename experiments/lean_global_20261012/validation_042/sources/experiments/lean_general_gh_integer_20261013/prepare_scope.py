#!/usr/bin/env python3
"""Freeze the tensorial part of GH.5 without claiming a general causal bridge."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
spec = importlib.util.spec_from_file_location('gh_integer_generator', SESSION / 'generate_audit.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
notes = ['integer_domain_scope.md', 'integer_arithmetic_scope.md',
         'integer_construction_scope.md', 'root_integer_minimum_scope.md',
         'integer_domain_independent_review.md', 'integer_arithmetic_independent_review.md',
         'integer_construction_independent_review.md', 'root_integer_review.md']
paths = [REPO / 'formal/degree_six/DegreeSix' / (m + '.lean') for m in g.PROOFS]
paths += [SESSION / n for n in notes]
assert all(p.exists() for p in paths)
names = g.names()
required = ['DegreeSix.GeneralTensor.finite_gh_integer_attainment_iff',
            'DegreeSix.GeneralTensor.finite_gh_integer_minimum_eq_iff',
            'DegreeSix.GeneralTensor.finite_gh_integer_gap_pos_iff',
            'DegreeSix.GeneralTensor.finite_gh_integer_attainment_necessary',
            'DegreeSix.GeneralTensor.finite_gh_integer_realization',
            'DegreeSix.GeneralTensor.integer_domain_finite',
            'DegreeSix.GeneralTensor.integer_minimum_attained',
            'DegreeSix.GeneralTensor.integer_minimum_eq_relaxed_iff',
            'DegreeSix.GeneralTensor.finite_gh_binary_integer_criterion_iff',
            'DegreeSix.GeneralTensor.finite_gh_integer_criterion_complementary']
assert set(required) <= set(names)
attempts = sorted(SESSION.glob('*_attempt_[0-9]*.json'))
files = {}; successes = 0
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
    'files_sha256': files})
scope = {
    'status': 'REVIEWED_GENERAL_GH_INTEGER_ATTAINMENT', 'date': '2026-10-13',
    'proof_modules': list(g.PROOFS),
    'reviewed_source_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
    'fcl062_correspondence': {
        'full_claim_closed': False, 'tensorial_criterion_closed': True,
        'parameter_range': 'm,T>=2, q>=1, 0<r<m; includes b=0 and k=0,T-1',
        'domain': 'all natural-cell tensors of mass m*q+r; no initial balance or support restrictions',
        'cast': 'preexisting integerToReal; entrywise exact natural-to-real coercion',
        'norm': 'true multilinear supremum on T independent nonnegative lT unit vectors, boundary included',
        'finite_parameters': 'n=m*q+r; H=r*(q+1); k=T*H/n; b=T*H%n; a=n-b',
        'criterion': '(T*r divides k*a) and (T*(m-r) divides (T-k)*a)',
        'existence_iff_criterion': 'COMPILED',
        'genuine_integer_minimum_attained': 'COMPILED',
        'integer_minimum_equals_relaxed_iff_criterion': 'COMPILED',
        'strict_positive_gap_iff_criterion_failure': 'COMPILED',
        'complementary_upper_layer_divisibilities': 'COMPILED',
        'binary_m_equals_two': 'criterion iff T divides n*k*(k+1); finite k, all q>=1',
        'construction': 'actual natural CP layers, derived from exact integral degree data',
        'hypotheses_not_assumed': ['balanced margins', 'central support', 'symmetry',
            'connectivity', 'candidate existence', 'integer equality witness'],
        'core_theorems': required,
        'general_causal_transducer_and_robust_success_lambda_inverse_T': 'OPEN',
        'specific_cyclic_algorithm_extraction_claimed': False},
    'remaining_obligations': [
        'FCL-062 general operational interpretation and robust success lambda^(-T)',
        'General FCL-071 construction and FCL-072 structure for all integer minimizers outside D6',
        'General non-D6 integer-gap limits and causal/spectral operational bridge',
        'NP53.2 full first-layer ray matching and NP53.3 strict liminf for fixed integer increments',
        'NP53.4 actual rational energy denominator height and explicit polynomial derivative constant',
        'NP53.5-6 full semilinear/Presburger consequences and minimal-field realization of the D6 witness',
        'Weighted requirements, old-normalization conversion and exhaustive historical correspondence',
        'External novelty/prior-art audit remains incomplete'],
    'general_pb_fcl140_remains_closed_in_G028_scope': True,
    'fcl061_remains_closed_in_G030_G031_tensorial_scope': True,
    'np53_1_remains_compiled_in_G029_scope': True,
    'goal_complete': False, 'new_primary_literature_audit': False,
    'novelty_established': False, 'subagents': 'gpt-6-sol Max; no Ultra',
    'external_publication': False}
write(SESSION / 'scope.json', scope)
print(json.dumps({'status': scope['status'], 'reviewed_files': len(paths),
                  'development_attempts': len(attempts), 'new_theorems': len(names)}))
