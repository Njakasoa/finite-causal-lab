#!/usr/bin/env python3
"""Freeze the exact reviewed eventual-GH extension and all local Lean attempts."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
spec = importlib.util.spec_from_file_location('eventual_gh_generator', SESSION / 'generate_audit.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

notes = ['near_stationarity_scope.md', 'global_curvature_scope.md',
    'quantitative_chord_scope.md', 'gh_stabilization_scope.md',
    'construction_scope.md', 'layer_constant_scope.md', 'root_estimates_scope.md',
    'root_eventual_structure_scope.md', 'layer_poincare_scope.md',
    'residual_norm_scope.md', 'matrix_exception_scope.md', 'constant_activity_scope.md',
    'weighted_poincare_scope.md', 'eventual_upper_scope.md', 'eventual_minimizers_scope.md',
    'closure_audit.md', 'final_extension_review.md', 'root_minimizers_review.md']
review_dir = REPO / 'experiments/claude_fcl071072_20261013_128k'
reviews = ['invocation_review.md', 'proposal_audit.md', 'centrality_gradient_review.md',
    'balance_review.md', 'construction_root_review.md', 'eventual_structure_review.md',
    'matrix_exception_review.md', 'coercivity_residual_review.md']
paths = [REPO / 'formal/degree_six/DegreeSix' / (m + '.lean') for m in g.PROOFS]
paths += [SESSION / name for name in notes]
paths += [review_dir / name for name in reviews]
paths += [review_dir / name for name in ['run.py', 'run.json', 'command.json',
    'authorization.md', 'prompt.txt', 'result.json', 'stderr.log', 'response.md']]
assert all(p.exists() for p in paths), [str(p) for p in paths if not p.exists()]
names = g.names()
required = ['DegreeSix.GeneralTensor.finite_gh_eventual_near_minimizers',
    'DegreeSix.GeneralTensor.finite_gh_constant_integer_reference',
    'DegreeSix.GeneralTensor.finite_gh_quantitative_root',
    'DegreeSix.GeneralTensor.dominant_layer_poincare',
    'DegreeSix.GeneralTensor.finite_gh_matrix_integer_minimum_eq',
    'DegreeSix.GeneralTensor.finite_gh_eventual_integer_minimizers']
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
    'files_sha256': files})
scope = {
    'status': 'REVIEWED_GENERAL_EVENTUAL_INTEGER_STRUCTURE', 'date': '2026-10-13',
    'proof_modules': list(g.PROOFS),
    'reviewed_source_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
    'domain': 'all natural-entry tensors on (Fin m)^T, total mass m*q+r; no initial balance, symmetry or support restriction',
    'norm': 'true multilinear maximum over T independent nonnegative lT-unit vectors, boundary included',
    'quantifiers': 'fixed m,T>=2 and 0<r<m before q; format-dependent constants and eventual natural threshold',
    'near_minimizer_structure': 'for every fixed C>=0, exists Q, every q>=Q and every natural tensor with gap<=C/q^3 has q/q+1 margins and central support/masses',
    'constant_reference_rounding': 'literal cellwise-constant GH reference, actual optimality, natural completion without separate layer divisibilities, bounded cellwise distance',
    'matrix_exception': 'T=2,m=2r; derived GH.5 and actual integer minimum equals relaxed minimum for all q>=1',
    'coercivity': 'complete dominant layers, constructed paths, weighted transfer and actual boundary competitors',
    'fcl071_original_EC_constants_claim_closed': False,
    'fcl071_original_constants_obligation': 'Historical EC.1 coefficient and threshold are distinct from the new coarse constants and require their own formal correspondence',
    'fcl072_full_claim_closed': True,
    'remaining_obligations': [
        'FCL-071 exact correspondence of the historical EC.1 coefficient/threshold and all stated construction details',
        'General FCL-062 operational transducer and robust success lambda^(-T)',
        'General non-D6 integer-gap limits and causal/spectral operational bridge',
        'NP53.2 full first-layer ray matching and NP53.3 strict liminf for fixed integer increments',
        'NP53.4 actual rational energy denominator height and explicit polynomial derivative constant',
        'NP53.5-6 full semilinear/Presburger consequences and minimal-field realization of the D6 witness',
        'Weighted requirements, old-normalization conversion and exhaustive historical correspondence',
        'External novelty/prior-art audit and independent manuscript review remain incomplete'],
    'general_pb_fcl140_remains_closed_in_G028_scope': True,
    'fcl061_remains_closed_in_G030_G031_tensorial_scope': True,
    'fcl062_tensorial_criterion_remains_closed_in_G032_scope': True,
    'new_primary_literature_audit': False,
    'claude_contribution_status': 'bounded expert proposals, independently checked; not an oracle or a Lean certificate',
    'full_lab_claude_review': 'separate advisory consultation; not a dependency of this mathematical validation',
    'subagents': 'Sol Max for formal implementation; Luna Max for independent verification; Claude Opus5.5High for conceptual review',
    'goal_complete': False, 'novelty_established': False, 'external_publication': False}
write(SESSION / 'scope.json', scope)
print(json.dumps({'status': scope['status'], 'reviewed_files': len(paths),
    'development_attempts': len(attempts), 'new_theorems': len(names)}))
