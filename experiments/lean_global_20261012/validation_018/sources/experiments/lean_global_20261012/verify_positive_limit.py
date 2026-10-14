#!/usr/bin/env python3
"""Complete frozen-source replay of the actual positive central norm-gap limit, in two bounded batches."""
from pathlib import Path
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import time

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
ROOT = REPO / 'formal/degree_six'
PREVIOUS = REPO / 'experiments/lean_profiles_20261012'
spec = importlib.util.spec_from_file_location('profiles_replay', PREVIOUS / 'verify.py')
previous = importlib.util.module_from_spec(spec)
spec.loader.exec_module(previous)
algebra = previous.algebra
spec_population = importlib.util.spec_from_file_location('population_replay', SESSION / 'verify.py')
population = importlib.util.module_from_spec(spec_population)
spec_population.loader.exec_module(population)
spec_balancing = importlib.util.spec_from_file_location('balancing_replay', SESSION / 'verify_balancing.py')
balancing = importlib.util.module_from_spec(spec_balancing)
spec_balancing.loader.exec_module(balancing)
spec_global_pb = importlib.util.spec_from_file_location('global_pb_replay', SESSION / 'verify_global_pb.py')
global_pb = importlib.util.module_from_spec(spec_global_pb)
spec_global_pb.loader.exec_module(global_pb)
spec_tensor_objects = importlib.util.spec_from_file_location('tensor_objects_replay', SESSION / 'verify_tensor_objects.py')
tensor_objects = importlib.util.module_from_spec(spec_tensor_objects)
spec_tensor_objects.loader.exec_module(tensor_objects)
spec_tensor_balancing = importlib.util.spec_from_file_location('tensor_balancing_replay', SESSION / 'verify_tensor_balancing.py')
tensor_balancing = importlib.util.module_from_spec(spec_tensor_balancing)
spec_tensor_balancing.loader.exec_module(tensor_balancing)
spec_tensor_scalar = importlib.util.spec_from_file_location('tensor_scalar_replay', SESSION / 'verify_tensor_scalar.py')
tensor_scalar = importlib.util.module_from_spec(spec_tensor_scalar)
spec_tensor_scalar.loader.exec_module(tensor_scalar)
spec_cp = importlib.util.spec_from_file_location('cp_replay', SESSION / 'verify_cp.py')
cp = importlib.util.module_from_spec(spec_cp)
spec_cp.loader.exec_module(cp)
spec_rounding = importlib.util.spec_from_file_location('rounding_replay', SESSION / 'verify_rounding.py')
rounding = importlib.util.module_from_spec(spec_rounding)
spec_rounding.loader.exec_module(rounding)
spec_curvature = importlib.util.spec_from_file_location('curvature_replay', SESSION / 'verify_curvature.py')
curvature = importlib.util.module_from_spec(spec_curvature)
spec_curvature.loader.exec_module(curvature)
spec_stability = importlib.util.spec_from_file_location('stability_replay', SESSION / 'verify_stability.py')
stability = importlib.util.module_from_spec(spec_stability)
spec_stability.loader.exec_module(stability)
spec_smoothing = importlib.util.spec_from_file_location('smoothing_replay', SESSION / 'verify_smoothing.py')
smoothing = importlib.util.module_from_spec(spec_smoothing)
spec_smoothing.loader.exec_module(smoothing)
spec_centrality = importlib.util.spec_from_file_location('centrality_replay', SESSION / 'verify_centrality.py')
centrality = importlib.util.module_from_spec(spec_centrality)
spec_centrality.loader.exec_module(centrality)
spec_individual_balance = importlib.util.spec_from_file_location('individual_balance_replay', SESSION / 'verify_individual_balance.py')
individual_balance = importlib.util.module_from_spec(spec_individual_balance)
spec_individual_balance.loader.exec_module(individual_balance)
spec_amplitude_tests = importlib.util.spec_from_file_location('amplitude_tests_replay', SESSION / 'verify_amplitude_tests.py')
amplitude_tests = importlib.util.module_from_spec(spec_amplitude_tests)
spec_amplitude_tests.loader.exec_module(amplitude_tests)
spec_minimizer = importlib.util.spec_from_file_location('minimizer_extraction_replay', SESSION / 'verify_minimizer_extraction.py')
minimizer_extraction = importlib.util.module_from_spec(spec_minimizer)
spec_minimizer.loader.exec_module(minimizer_extraction)
NEW = ['UnitAmplitudeRescaling', 'MaximizerAmplitudes', 'UnitAmplitudeLimits', 'PositiveMaximizerCompactness', 'CentralMaximizerValueLimit', 'PositiveCentralGapUpper', 'CentralFiniteEnergyLimit', 'PositiveCentralEnergy', 'PositiveCentralLimitAudit']
MODULES = minimizer_extraction.MODULES + ['DegreeSix.' + name for name in NEW]
SPLIT = 50
ALLOWED_CHANGES = {'AGENTS.md', 'README.md', 'STATE.md', 'RESEARCH_QUESTION.md',
                   'formal/degree_six/README.md', 'manuscripts/degree_six/README.md',
                   'reports/claims.json'}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    if len(sys.argv)==1:
        partial=None
        ids=[int(p.name.split('_')[1]) for p in SESSION.glob('validation_[0-9][0-9][0-9]')]
        folder=SESSION/f'validation_{max(ids,default=0)+1:03d}'
        folder.mkdir()
    else:
        assert len(sys.argv)==4 and sys.argv[1]=='--resume', 'Use --resume validation_NNN PHASE1_SHA256'
        assert re.fullmatch(r'validation_[0-9]{3}',sys.argv[2])
        folder=SESSION/sys.argv[2]
        checkpoint=folder/'replay_phase1.json'
        assert sha(checkpoint)==sys.argv[3], 'Phase-one checkpoint changed'
        partial=json.loads(checkpoint.read_text())
        assert partial['status']=='PASS_FROZEN_REPLAY_PHASE1'
        assert list(partial['builds'])==MODULES[:SPLIT]
    start=time.monotonic()
    sources = list((ROOT / 'DegreeSix').glob('*.lean')) + [ROOT / 'DegreeSix.lean']
    assert {str(p.relative_to(ROOT)) for p in sources} == {
        module.replace('.', '/') + '.lean' for module in MODULES}, 'Unregistered Lean module'
    inputs = sources + [ROOT / name for name in [
        'lakefile.toml', 'lake-manifest.json', 'lean-toolchain']]
    inputs += list(SESSION.glob('*.py')) + [SESSION / 'baseline_sha256.json',
        SESSION / 'balancing_baseline.json', SESSION / 'global_pb_baseline.json',
        SESSION / 'tensor_objects_baseline.json', SESSION / 'tensor_balancing_baseline.json', SESSION / 'tensor_scalar_baseline.json', SESSION / 'cp_baseline.json', SESSION / 'rounding_baseline.json', SESSION / 'curvature_baseline.json', SESSION / 'stability_baseline.json', SESSION / 'smoothing_baseline.json', SESSION / 'centrality_baseline.json', SESSION / 'individual_balance_baseline.json', SESSION / 'amplitude_tests_baseline.json', SESSION / 'minimizer_extraction_baseline.json', SESSION / 'positive_limit_baseline.json', SESSION / 'curvature_upper_recheck_20261012.json',
        SESSION / 'validation_001/verification.json', SESSION / 'validation_002/verification.json',
        SESSION / 'validation_003/verification.json', SESSION / 'validation_004/verification.json', SESSION / 'validation_005/verification.json', SESSION / 'validation_006/verification.json', SESSION / 'validation_007/verification.json', SESSION / 'validation_008/verification.json', SESSION / 'validation_009/verification.json', SESSION / 'validation_010/verification.json', SESSION / 'validation_011/verification.json', SESSION / 'validation_012/verification.json', SESSION / 'validation_013/verification.json', SESSION / 'validation_014/verification.json', SESSION / 'validation_015/verification.json']
    before = {str(p.relative_to(REPO)): sha(p) for p in inputs}
    if partial is None:
        for p in inputs:
            dest=folder/'sources'/p.relative_to(REPO)
            dest.parent.mkdir(parents=True,exist_ok=True)
            dest.write_bytes(p.read_bytes())
    else:
        assert before==partial['source_sha256'], 'Replay inputs changed between batches'
        assert all(sha(folder/'sources'/p)==h for p,h in before.items()), 'Frozen snapshot changed'
    for p in sources:
        source = p.read_text()
        assert 'set_option autoImplicit false' in source, p
        clean = re.sub(r'/-.*?-/|--[^\n]*', '', source, flags=re.S)
        assert not re.search(r'\b(sorry|admit|axiom|native_decide|unsafe)\b', clean), p
    env = os.environ.copy()
    env['PATH'] = str(ROOT / '.tools/lean-4.34.1-linux/bin') + ':' + env['PATH']
    env['LEAN_NUM_THREADS'] = '2'
    version = subprocess.check_output(['lean', '--version'], cwd=ROOT, env=env, text=True).strip()
    assert 'version 4.34.1,' in version
    deps = {}
    for package in json.loads((ROOT / 'lake-manifest.json').read_text())['packages']:
        commit = subprocess.check_output(['git', '-C', str(ROOT / '.lake/packages' / package['name']),
                                         'rev-parse', 'HEAD'], text=True).strip()
        assert commit == package['rev']
        deps[package['name']] = commit
    assert deps['mathlib'] == 'd13f23b723b8a846827a245b89c10fc7d3f11612'
    generators = [ROOT / 'generate_certificates.py']
    generators += [previous.PREVIOUS / f'generate_{name}.py'
                   for name in ['data', 'signs', 'stationarity', 'dual', 'audit']]
    generators += [PREVIOUS / 'generate_integer.py', PREVIOUS / 'generate_audit.py',
                   SESSION / 'generate_audit.py', SESSION / 'generate_balancing_audit.py',
                   SESSION / 'generate_global_pb_audit.py', SESSION / 'generate_tensor_objects_audit.py', SESSION / 'generate_tensor_balancing_audit.py', SESSION / 'generate_tensor_scalar_audit.py', SESSION / 'generate_cp_audit.py', SESSION / 'generate_rounding_audit.py', SESSION / 'generate_curvature_audit.py', SESSION / 'generate_stability_audit.py', SESSION / 'generate_smoothing_audit.py', SESSION / 'generate_centrality_audit.py', SESSION / 'generate_individual_balance_audit.py', SESSION / 'generate_amplitude_tests_audit.py', SESSION / 'generate_minimizer_extraction_audit.py', SESSION / 'generate_positive_limit_audit.py']
    if partial is None:
        generation={}
        for p in generators:
            name=p.parent.name+'_'+p.stem
            generation[name]=algebra.run(['python3','-B',str(p),'--check'],env,folder,name)
        builds={}
        selected=MODULES[:SPLIT]
    else:
        assert partial['lean']==version and partial['dependencies']==deps
        generation=partial['generation']
        for name,result in generation.items():
            assert result['returncode']==0 and sha(folder/(name+'.log'))==result['log_sha256']
        builds=partial['builds']
        for module,result in builds.items():
            output=ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean')
            assert sha(output)==result['olean_sha256'], 'Earlier compiled object changed'
            assert sha(folder/(module.replace('.','_')+'.log'))==result['log_sha256']
        selected=MODULES[SPLIT:]
    for module in selected:
        source = ROOT / (module.replace('.', '/') + '.lean')
        output = ROOT / '.lake/build/lib/lean' / (module.replace('.', '/') + '.olean')
        output.parent.mkdir(parents=True, exist_ok=True)
        name = module.replace('.', '_')
        builds[module] = algebra.run(['lake', 'env', 'lean', '-j2', '-T4000000',
                                     '-o', str(output), str(source)], env, folder, name)
        builds[module]['olean_sha256'] = sha(output)
        log = (folder / (name + '.log')).read_text()
        assert 'warning:' not in log and 'error:' not in log, module
        print(f'PASS {module}: {builds[module]["elapsed_seconds"]:.3f}s', flush=True)
    assert all(sha(REPO/p)==h for p,h in before.items())
    for module,result in builds.items():
        output=ROOT/'.lake/build/lib/lean'/(module.replace('.','/')+'.olean')
        assert sha(output)==result['olean_sha256']
        assert sha(folder/(module.replace('.','_')+'.log'))==result['log_sha256']
    batch_elapsed=time.monotonic()-start
    assert batch_elapsed<590
    if partial is None:
        checkpoint=folder/'replay_phase1.json'
        checkpoint.write_text(json.dumps({'status':'PASS_FROZEN_REPLAY_PHASE1',
            'lean':version,'dependencies':deps,'source_sha256':before,
            'generation':generation,'builds':builds,'elapsed_seconds':batch_elapsed},indent=2)+'\n')
        print(json.dumps({'status':'PASS_FROZEN_REPLAY_PHASE1','folder':folder.name,
            'compiled_modules':len(builds),'elapsed_seconds':batch_elapsed,
            'phase1_sha256':sha(checkpoint)}))
        return
    assert list(builds)==MODULES
    audited = {}
    new_names = set()
    for name in ['Audit', 'CouplingAudit', 'ProfilesAudit', 'PopulationAudit', 'PopulationBalancingAudit', 'GlobalPBAudit', 'TensorObjectsAudit', 'TensorBalancingAudit', 'TensorScalarAudit', 'CPConstructionAudit', 'UniformRoundingAudit', 'GlobalCurvatureAudit', 'LocalizationStabilityAudit', 'FiniteSmoothingAudit', 'DerivedCentralityAudit', 'IndividualBalanceAudit', 'AmplitudeTestsAudit', 'MinimizerExtractionAudit', 'PositiveCentralLimitAudit']:
        log = (folder / ('DegreeSix_' + name + '.log')).read_text()
        entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
        entries += [(n, '') for n in re.findall(r"'([^']+)' does not depend on any axioms", log)]
        expected = set(re.findall(r'#print axioms (\S+)', (ROOT / 'DegreeSix' / (name+'.lean')).read_text()))
        assert {n for n, _ in entries} == expected
        if name == 'PositiveCentralLimitAudit':
            new_names = expected
        for theorem, axioms in entries:
            actual = set(a.strip() for a in axioms.split(',') if a.strip())
            assert actual <= algebra.ALLOWED_AXIOMS, (theorem, actual)
            audited[theorem] = sorted(actual)
    assert all(sha(REPO / path) == digest for path, digest in before.items())
    prior_report = json.loads((SESSION / 'validation_015/verification.json').read_text())
    prior_protected = prior_report['source_sha256']
    assert all(sha(REPO / p) == h for p, h in prior_protected.items()), 'Earlier Lean milestone changed'
    global_baseline = json.loads((SESSION / 'positive_limit_baseline.json').read_text())
    assert sha(REPO / 'reports/claims.json') == global_baseline['registry_sha256'], 'Registry changed during replay'
    baseline = json.loads((SESSION / 'baseline_sha256.json').read_text())
    preserved = {p: h for p, h in baseline['files'].items() if p not in ALLOWED_CHANGES}
    assert all(sha(REPO / p) == h for p, h in preserved.items())
    registry_before = json.loads(subprocess.check_output([
        'git', 'show', baseline['base_commit'] + ':reports/claims.json'], cwd=REPO, text=True))
    registry = json.loads((REPO / 'reports/claims.json').read_text())
    for field in ['claims', 'external_source_audits', 'manuscript_drafts', 'manuscript_outputs']:
        assert registry[field] == registry_before[field], field
    assert registry['formal_verifications'][:len(registry_before['formal_verifications'])] == \
        registry_before['formal_verifications']
    report = {
        'status': 'PASS_LEAN_POSITIVE_CENTRAL_NORM_GAP_LIMIT',
        'base_commit': baseline['base_commit'], 'lean': version, 'dependencies': deps,
        'source_sha256': before, 'source_preservation': True,
        'historical_files_preserved': len(preserved), 'previous_milestone_inputs_preserved': len(prior_protected),
        'registry_before_sha256': global_baseline['registry_sha256'], 'generation': generation, 'builds': builds,
        'audited_declarations': len(audited), 'new_audited_declarations': len(new_names),
        'axiom_audit': audited, 'allowed_logical_axioms': sorted(algebra.ALLOWED_AXIOMS),
        'population_aggregation_and_uniform_lift_formalized': True,
        'extended_energy_equality_formalized': True,
        'replication_finite_certificates_formalized': True,
        'canonical_d6_population_connection_formalized': True,
        'centered_unrestricted_energy_equality_formalized': True,
        'terminating_rational_population_balancing_formalized': True,
        'denominator_clearing_and_finite_label_realization_formalized': True,
        'terminating_integer_block_energy_balancing_formalized': True,
        'balanced_clone_composite_certificate_formalized': True,
        'two_level_block_count_and_divisibility_formalized': True,
        'global_pb_formalized': True,
        'global_pb_scope': 'D6, q%45=7, all explicit CP degree profiles and all realized integer-plan profiles',
        'canonical_global_minimum_attained_formalized': True,
        'realized_profile_conditions_derived_formalized': True,
        'singular_and_infinite_energy_competitors_included': True,
        'tensor_norm_maximum_and_continuity_formalized': True,
        'integer_and_integral_margin_relaxed_domains_formalized': True,
        'actual_integer_and_relaxed_minima_attained_formalized': True,
        'actual_relaxed_le_integer_formalized': True,
        'scalar_positive_maximizer_constructed_unique_formalized': True,
        'constructed_scalar_parameter_slope_limit_formalized': True,
        'integer_plan_to_actual_tensor_bridge_formalized': True,
        'tensor_norm_margin_bound_formalized': True,
        'reference_tensor_relaxed_feasibility_and_upper_bound_formalized': True,
        'tensor_independent_label_permutations_and_mix_contraction_formalized': True,
        'actual_tensor_unit_margin_transfers_formalized': True,
        'terminating_actual_tensor_margin_balancing_formalized': True,
        'six_low_ten_high_margins_derived_formalized': True,
        'actual_relaxed_minimum_attained_at_balanced_tensor_formalized': True,
        'two_level_test_lower_bound_for_actual_relaxation_formalized': True,
        'weighted_am_gm_norm_certificate_formalized': True,
        'reference_tensor_norm_scalar_equality_formalized': True,
        'actual_relaxation_scalar_formula_formalized': True,
        'actual_relaxed_minimum_first_order_formalized': True,
        'general_cp_iff_formalized': True,
        'general_cp_scope': 'All real D6 profiles, every natural q with q%45=7; no large-q or positive-degree assumption',
        'general_cp_actual_integer_tensor_bridge_formalized': True,
        'universal_integer_rounding_all_q_ge_7200_formalized': True,
        'exact_rounding_total_margins_and_central_support_formalized': True,
        'rounding_central_lower_bound_q_over_7200_formalized': True,
        'rounding_cell_and_first_layer_degree_errors_lt_2880_formalized': True,
        'global_curvature_closed_domain_formalized': True,
        'exact_residual_tangent_and_uniform_bound_formalized': True,
        'integer_norm_gap_upper_q_minus_three_formalized': True,
        'integer_norm_gap_constant': '26488523603312640000',
        'integer_norm_gap_scope': 'Every natural q>=7200; three independent nonnegative l3 unit vectors, boundary included',
        'all_central_maximizers_localized_formalized': True,
        'positive_central_limit_uniform_cell_lower_derived_formalized': True,
        'positive_limit_maximizers_eventually_interior_formalized': True,
        'actual_scalar_mean_error_bound_formalized': True,
        'actual_scalar_scaled_mean_limit_formalized': True,
        'global_tensor_margin_variance_control_formalized': True,
        'all_near_integer_tensors_total_margin_offsets_bounded_formalized': True,
        'finite_total_margin_offset_family_formalized': True,
        'translated_degree_energy_descent_formalized': True,
        'explicit_smoothing_histories_and_length_bound_formalized': True,
        'finite_smoothing_words_and_actual_operators_formalized': True,
        'all_near_integer_tensors_finite_smoothing_constructed_formalized': True,
        'exact_smoothing_adjoint_and_modewise_cube_contraction_formalized': True,
        'bistochastic_smoothing_matrices_and_positive_entry_floor_formalized': True,
        'weighted_cubic_jensen_and_pair_defect_formalized': True,
        'actual_relaxation_test_pulled_back_through_smoothing_formalized': True,
        'independent_profile_normalization_boundary_formalized': True,
        'explicit_scalar_level_gap_q_ge_40_formalized': True,
        'uniform_cubic_loss_threshold_constructed_formalized': True,
        'no_cross_level_mixing_eventually_formalized': True,
        'transpose_margin_matrix_action_formalized': True,
        'derived_original_six_ten_level_groups_formalized': True,
        'derived_original_group_degree_sums_formalized': True,
        'outer_integer_cell_q_minus_two_norm_loss_formalized': True,
        'all_near_integer_tensors_derived_centrality_formalized': True,
        'all_integer_minimizers_derived_centrality_formalized': True,
        'canonical_relabeling_of_derived_groups_formalized': True,
        'all_near_integer_tensors_individual_balance_formalized': True,
        'all_near_integer_tensors_central_balanced_formalized': True,
        'finite_first_layer_profile_family_formalized': True,
        'one_mode_polynomial_residual_gain_formalized': True,
        'uniform_residual_square_control_formalized': True,
        'constructed_canonical_two_layer_decomposition_formalized': True,
        'stationary_first_layer_profile_bound_formalized': True,
        'exact_first_layer_profile_grid_forty_five_formalized': True,
        'all_integer_minimizers_structural_stability_formalized': True,
        'all_near_integer_tensors_central_balanced_scope': 'Uniform eventual statement after independent norm-preserving canonical relabeling; no initial balance or positive-cell assumption',
        'residual_square_bound': '131072*K/q^2',
        'first_layer_profile_square_bound': '33554432*K',
        'exact_amplitude_polynomial_with_cubic_remainder_formalized': True,
        'actual_independent_normalizer_correction_formalized': True,
        'actual_centered_reference_tests_constructed_formalized': True,
        'actual_reference_test_limits_and_domination_formalized': True,
        'singular_limiting_coupling_cluster_energy_bound_formalized': True,
        'arbitrary_diverging_natural_subsequences_test_scope_formalized': True,
        'amplitude_test_scope': 'Central balanced layer sequences with convergent scaled merged cells and first-layer profiles; limiting coupling feasibility explicit. All centered potentials, no strictly positive limiting cells, actual normalized tests and norm domination derived.',
        'limiting_layer_coupling_feasibility_derived_formalized': True,
        'actual_integer_profiles_cp_conditions_derived_formalized': True,
        'actual_minimizer_sequence_constructed_formalized': True,
        'exact_constant_profile_subsequence_formalized': True,
        'joint_actual_layers_and_minimum_gap_compact_extraction_formalized': True,
        'actual_minimum_gap_pb_cluster_lower_formalized': True,
        'entire_congruence_class_asymptotic_lower_formalized': True,
        'minimizer_extraction_scope': 'Every diverging natural parameter sequence; exact minimizers chosen and canonically relabeled. Fixed finite profile, compact normalized layers and actual gap cluster extracted; feasibility and CP derived, including singular limits. For every epsilon>0, eventually on q%45=7, q^3*(M_q-lambda_q)>gamma*E_theta-epsilon. No structural, coupling or cluster assumption on the final theorem.',
        'exact_unit_amplitude_constraint_and_cubic_remainder_formalized': True,
        'actual_maximizer_scaled_amplitude_bound_formalized': True,
        'positive_limit_actual_maximizer_amplitude_compactness_formalized': True,
        'limiting_maximizer_amplitude_centering_derived_formalized': True,
        'actual_maximizer_value_polynomial_limit_formalized': True,
        'positive_central_full_sequence_upper_asymptotic_formalized': True,
        'positive_central_variational_energy_finiteness_derived_formalized': True,
        'positive_central_actual_norm_gap_limit_formalized': True,
        'positive_central_limit_scope': 'Every diverging natural sequence, real or integer nonnegative central balanced layers with convergent scaled cells and first-layer errors, and strictly positive merged central limiting cells. Feasibility, positive cell floor, bounded scaled actual-maximizer amplitudes, centering and finite variational energy are derived. Actual q^3*(norm-lambda) converges to gamma*energy; upper asymptotic against every explicit finite energy bound. No symmetry, initial maximizer interiority, Taylor-limit, amplitude-cluster or inverse hypothesis.',
        'full_tensor_norm_asymptotic_formalized': False,
        'remaining_obligations': [
            'explicit derivative/Hessian correspondence in cubic coordinates, beyond the exact polynomial route already compiled',
            'rational positive candidate approximation and exact-profile integer recovery',
            'full-class asymptotic limit, causal reduction and remaining historical claims'],
        'novelty_established': False, 'external_publication': False,
        'maximum_simultaneous_lean_processes': 1, 'lean_threads': 2,
        'per_command_timeout_seconds': 540,
        'replay_batches': [{'modules':SPLIT,'elapsed_seconds':partial['elapsed_seconds']},
                          {'modules':len(MODULES)-SPLIT,'elapsed_seconds':time.monotonic()-start}],
        'phase1_sha256':sys.argv[3],
        'elapsed_seconds':partial['elapsed_seconds']+time.monotonic()-start}
    (folder / 'verification.json').write_text(json.dumps(report, indent=2)+'\n')
    print(json.dumps({k: report[k] for k in [
        'status', 'audited_declarations', 'new_audited_declarations', 'elapsed_seconds']}))


if __name__ == '__main__':
    main()
