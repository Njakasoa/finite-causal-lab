#!/usr/bin/env python3
"""Freeze exact hypotheses, reviews and every development attempt for this lot."""
from pathlib import Path
import hashlib
import importlib.util
import json

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
write = lambda p, d: p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + '\n')
spec = importlib.util.spec_from_file_location('scope_generator', SESSION / 'generate_audit.py')
g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
notes = ['general_ig_norm_scope.md', 'historical_counterexamples_scope.md',
         'arithmetic_field_scope.md', 'historical_independent_review.md',
         'general_spectral_independent_review.md', 'arithmetic_rigidity_independent_review.md',
         'arithmetic_field_independent_review.md', 'root_scope_review.md']
paths = [REPO / 'formal/degree_six/DegreeSix' / (m + '.lean') for m in g.PROOFS]
paths += [SESSION / n for n in notes]
assert all(p.exists() for p in paths)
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
    'status': 'REVIEWED_GENERAL_FOLLOWTHROUGH', 'date': '2026-10-13',
    'proof_modules': list(g.PROOFS), 'reviewed_source_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
    'np53_1': {
        'status': 'COMPILED_FOR_EVENTUALLY_CP_OPTIMAL_D6_COUPLINGS',
        'theorem': 'DegreeSix.Arithmetic.eventual_cp_optimal_spatial_field',
        'hypotheses': ['D6 m16 T3 r10', 'P>0 and s<P', 'ten high labels in each mode',
            'true eventual CP feasibility on the residue class', 'thetaPoly.aeval theta=0',
            'Coupling.Feasible B', 'actual Coupling.energy B delta=pencilEnergy theta'],
        'conclusions': ['Q(E*) subset of the field of 4096 spatial cells',
            'at least one spatial cell irrational',
            'if all spatial cells are algebraic, 6 divides the finite field degree'],
        'not_assumed': ['E* field membership', 'stationary solution', 'invertibility', 'strict positive cells', 'symmetry of the coupling'],
    },
    'uniform_rational_separation': {
        'status': 'COMPILED', 'bound': 'exists kappa>0, all x:Q, kappa/den(x)^6<=abs(E*-x)',
        'N_power_270': 'COMPILED_ONLY_UNDER_EXPLICIT_HEIGHT_HYPOTHESIS',
        'missing': 'den(x)<=2025*(4*N)^45 for actual finite rational coupling energies',
    },
    'affine_ray_structure': {
        'status': 'COMPILED', 'theorem': 'DegreeSix.Tensor.near_affine_ray_fixed_structure',
        'hypotheses': ['q_n natural tending to infinity', 'actual natural tensor mass16q_n+10',
            'actual cell identity A_n=q_n B+C for every n', 'eventually actual norm defect<=K/q_n^3; K>=0'],
        'conclusions': ['one fixed orientation in original coordinates', 'margins q_n+sigma for all n',
            'nonnegative slope', 'both affine terms vanish outside fixed central support'],
        'strict_liminf_closed': False, 'semilinear_closed': False,
    },
    'general_spectral_reference': {
        'status': 'COMPILED_WITH_EXPLICIT_POSITIVE_STATIONARITY',
        'actual_independent_mode_closed_domain': True, 'actual_natural_cp_candidate_then_scaled': True,
        'positive_stationary_root_existence': False, 'global_relaxed_minimum_reduction': False,
        'fcl071_closed': False, 'fcl072_closed': False, 'general_operational_bridge_closed': False,
        'signed_tensor_caveat': 'the real supremum on nonnegative profiles need not be nonnegative for signed A',
    },
    'historical_counterexamples': {
        'FCL-083': {'compiled_core': True, 'variance_universally_minimal': True,
            'actual_ereal_energy_all_potentials': True,
            'pre_post_exchange_comparison_wrapper': False},
        'FCL-135': {'compiled': True, 'actual_seed_q29': True, 'eventual_cp_mod42': True,
            'all_minimal_cp_competitors_in_full_orbitope_excluded': True,
            'all_q_in_residue_class': True},
    },
    'remaining_obligations': [
        'General GH positive-root existence/uniqueness and global relaxed-minimum reduction',
        'General FCL-071 construction and FCL-072 structure for all integer minimizers outside D6',
        'General non-D6 integer-gap limits and causal/spectral operational bridge',
        'NP53.2 full first-layer ray matching and NP53.3 strict liminf for fixed integer increments',
        'NP53.4 actual rational energy denominator height and explicit polynomial derivative constant',
        'NP53.5-6 full semilinear/Presburger consequences',
        'Weighted requirements, old-normalization conversion and exhaustive historical correspondence',
        'External novelty/prior-art audit remains incomplete',
    ],
    'general_pb_fcl140_remains_closed_in_G028_scope': True,
    'goal_complete': False, 'new_primary_literature_audit': False, 'novelty_established': False,
    'subagents': 'gpt-6-sol Max; no Ultra', 'external_publication': False,
}
write(SESSION / 'scope.json', scope)
print(json.dumps({'status': scope['status'], 'reviewed_files': len(paths), 'development_attempts': len(attempts)}))
