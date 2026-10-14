#!/usr/bin/env python3
"""Freeze the reviewed centered-profile extension and every Lean attempt."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
spec = importlib.util.spec_from_file_location('centered_profiles_generator', SESSION / 'generate_audit.py')
g = importlib.util.module_from_spec(spec)
spec.loader.exec_module(g)

notes = ['profile_bound_scope.md', 'centered_lattice_scope.md',
    'scalar_parameters_scope.md', 'inverse_power_scope.md',
    'scalar_root_limit_scope.md', 'ig_recovery_scope.md',
    'initial_contract_review.md', 'final_profile_review.md', 'plan.md', 'goal_activation.json']
paths = [REPO / 'formal/degree_six/DegreeSix' / (m + '.lean') for m in g.PROOFS]
paths += [SESSION / name for name in notes]
assert all(p.exists() for p in paths), [str(p) for p in paths if not p.exists()]
names = g.names()
assert 'DegreeSix.GeneralTensor.finite_gh_eventual_integer_minimizer_layer_profiles' in names
assert 'DegreeSix.GeneralTensor.finite_gh_eventual_tensor_inverse_power_deficits' in names
assert 'DegreeSix.GeneralTensor.finite_gh_positive_root_slope_limit' in names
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
    'status': 'REVIEWED_GENERAL_CENTERED_LAYER_PROFILES', 'date': '2026-10-13',
    'proof_modules': list(g.PROOFS),
    'reviewed_source_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
    'domain': 'all natural-entry tensors on (Fin m)^T, mass m*q+r; true multilinear norm over independent nonnegative lT-unit vectors, boundary included',
    'quantifiers': 'fix m,T>=2 and 0<r<m before q; D and Q independent of q and the tensor; all true integer minimizers',
    'fcl073_layer_profiles_closed': True,
    'fcl073_full_claim_closed': False,
    'fcl075_full_claim_closed': False,
    'layer_degrees': 'both central layers at every independent mode/label uniformly close to GH; high groups, support and margins derived from G033',
    'finite_profiles': 'actual centered real degree table belongs to one finite fixed-denominator family, independent of q; not a finite set of tensors',
    'fixed_denominator': 'T*r*(m-r), a sufficient common denominator rather than the least one',
    'matrix_exception': 'T=2,m=2r; every true integer minimizer has exact GH profile for every q>=1',
    'scalar_parameters': 'V>0 and parameter identities including D6 computed exactly; identities do not by themselves prove an asymptotic expansion',
    'constructed_scalar_root_slope_limit': 'q*(z_q-1) tends to g/V for roots constructed from the true relaxed minimum, along every divergent natural scale family; no second-order minimum expansion asserted',
    'tensor_inverse_power_deficits': 'format-dependent uniform O(q^-4) relative and O(q^-(T+4)) absolute inverse-power bounds; no general causal bridge asserted',
    'ig_recovery': 'conditional exact seed plus two natural increments, preservation of centered profile and whole arithmetic ray convergence; canonical period/increment construction remains separate',
    'remaining_obligations': [
        'FCL-073 controlled second-order expansion of the true general relaxed/integer minima',
        'General causal normal form, spectral/calendar attainment, and identification of inverse powers with robust operational success',
        'FCL-075 explicit sufficient period, realizable profile sets per class and unconditional canonical increments',
        'General tangent Taylor, universal singular liminf, global positive-limit upper asymptotic, rational regularization and matching whole-class integer minimum limits',
        'General IG zero/positive class constants, exact deficit limits and complete D6/general correspondence',
        'FCL-071 original EC.1 constants and threshold remain distinct from the new coarse upper bound',
        'Earlier full arithmetic/rigidity/Presburger/minimal-field/historical obligations and weighted/old-normalization conversions remain open',
        'External primary prior-art audit and independent manuscript review remain incomplete'],
    'new_primary_literature_audit': False,
    'claude_consultation': 'separate bounded technical consultation, not a dependency or oracle for these proofs',
    'subagents': 'Claude Opus5.5High for conceptual difficulty; Sol Max for implementation; Luna Max for verification',
    'goal_active_at_launch': True, 'goal_complete': False,
    'novelty_established': False, 'external_publication': False}
write(SESSION / 'scope.json', scope)
print(json.dumps({'status': scope['status'], 'reviewed_files': len(paths),
    'attempts': len(attempts), 'new_theorems': len(names)}))
