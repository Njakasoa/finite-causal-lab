#!/usr/bin/env python3
"""Complete frozen-source replay of controlled transport and original operational minimax, in two bounded batches."""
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
# Reuse only the bounded command runner. The previous module order comes
# from its hash-checked complete report; importing every old replay would
# recursively reload the same scripts many thousands of times.
spec = importlib.util.spec_from_file_location('algebra_replay', ROOT / 'verify.py')
algebra = importlib.util.module_from_spec(spec)
spec.loader.exec_module(algebra)
prior_path = SESSION / 'validation_021/verification.json'
recovery_baseline = json.loads((SESSION / 'causal_transport_baseline.json').read_text())
assert hashlib.sha256(prior_path.read_bytes()).hexdigest() == recovery_baseline['previous_validation_sha256']
prior_modules = list(json.loads(prior_path.read_text())['builds'])
assert len(prior_modules) == len(set(prior_modules)) == 225
NEW = ['CausalControlledHistory', 'CausalControlledCalendar', 'CausalD6ControlledCalendar', 'CausalD6OperationalMinimax', 'CausalD6OptimalMachine', 'CausalD6PreparationMinimax', 'CausalD6OperationalLimits', 'CausalTransportAudit']
MODULES = prior_modules + ['DegreeSix.' + name for name in NEW]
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
        SESSION / 'tensor_objects_baseline.json', SESSION / 'tensor_balancing_baseline.json', SESSION / 'tensor_scalar_baseline.json', SESSION / 'cp_baseline.json', SESSION / 'rounding_baseline.json', SESSION / 'curvature_baseline.json', SESSION / 'stability_baseline.json', SESSION / 'smoothing_baseline.json', SESSION / 'centrality_baseline.json', SESSION / 'individual_balance_baseline.json', SESSION / 'amplitude_tests_baseline.json', SESSION / 'minimizer_extraction_baseline.json', SESSION / 'positive_limit_baseline.json', SESSION / 'rational_recovery_baseline.json', SESSION / 'curvature_upper_recheck_20261012.json', SESSION / 'inverse_cube_causal_baseline.json', SESSION / 'curvature_upper_recheck_20261013.json', SESSION / 'curvature_upper_recheck_baseline_20261013.json', SESSION / 'policy_mixture_baseline.json', SESSION / 'policy_mixture_registry_before.json', SESSION / 'causal_normal_form_baseline.json', SESSION / 'causal_normal_form_registry_before.json',
        SESSION / 'validation_001/verification.json', SESSION / 'validation_002/verification.json',
        SESSION / 'validation_003/verification.json', SESSION / 'validation_004/verification.json', SESSION / 'validation_005/verification.json', SESSION / 'validation_006/verification.json', SESSION / 'validation_007/verification.json', SESSION / 'validation_008/verification.json', SESSION / 'validation_009/verification.json', SESSION / 'validation_010/verification.json', SESSION / 'validation_011/verification.json', SESSION / 'validation_012/verification.json', SESSION / 'validation_013/verification.json', SESSION / 'validation_014/verification.json', SESSION / 'validation_015/verification.json', SESSION / 'validation_016/verification.json', SESSION / 'validation_017/verification.json', SESSION / 'validation_018/verification.json', SESSION / 'validation_019/verification.json']
    inputs += [SESSION / 'causal_spectral_baseline.json', SESSION / 'causal_spectral_registry_before.json', SESSION / 'validation_020/verification.json']
    inputs += [SESSION / 'causal_transport_baseline.json', SESSION / 'causal_transport_registry_before.json', SESSION / 'validation_021/verification.json']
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
    generators += [REPO / 'experiments/lean_coupling_20261012' / f'generate_{name}.py'
                   for name in ['data', 'signs', 'stationarity', 'dual', 'audit']]
    generators += [PREVIOUS / 'generate_integer.py', PREVIOUS / 'generate_audit.py',
                   SESSION / 'generate_audit.py', SESSION / 'generate_balancing_audit.py',
                   SESSION / 'generate_global_pb_audit.py', SESSION / 'generate_tensor_objects_audit.py', SESSION / 'generate_tensor_balancing_audit.py', SESSION / 'generate_tensor_scalar_audit.py', SESSION / 'generate_cp_audit.py', SESSION / 'generate_rounding_audit.py', SESSION / 'generate_curvature_audit.py', SESSION / 'generate_stability_audit.py', SESSION / 'generate_smoothing_audit.py', SESSION / 'generate_centrality_audit.py', SESSION / 'generate_individual_balance_audit.py', SESSION / 'generate_amplitude_tests_audit.py', SESSION / 'generate_minimizer_extraction_audit.py', SESSION / 'generate_positive_limit_audit.py', SESSION / 'generate_integer_minimum_limit_audit.py', SESSION / 'generate_inverse_cube_causal_audit.py', SESSION / 'generate_policy_mixture_audit.py', SESSION / 'generate_causal_normal_form_audit.py']
    generators += [SESSION / 'generate_causal_spectral_audit.py', SESSION / 'generate_causal_transport_audit.py']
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
    for name in ['Audit', 'CouplingAudit', 'ProfilesAudit', 'PopulationAudit', 'PopulationBalancingAudit', 'GlobalPBAudit', 'TensorObjectsAudit', 'TensorBalancingAudit', 'TensorScalarAudit', 'CPConstructionAudit', 'UniformRoundingAudit', 'GlobalCurvatureAudit', 'LocalizationStabilityAudit', 'FiniteSmoothingAudit', 'DerivedCentralityAudit', 'IndividualBalanceAudit', 'AmplitudeTestsAudit', 'MinimizerExtractionAudit', 'PositiveCentralLimitAudit', 'IntegerMinimumLimitAudit', 'InverseCubeCausalAudit', 'PolicyMixtureAudit', 'CausalNormalFormAudit', 'CausalSpectralAudit', 'CausalTransportAudit']:
        log = (folder / ('DegreeSix_' + name + '.log')).read_text()
        entries = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", log)
        entries += [(n, '') for n in re.findall(r"'([^']+)' does not depend on any axioms", log)]
        expected = set(re.findall(r'#print axioms (\S+)', (ROOT / 'DegreeSix' / (name+'.lean')).read_text()))
        assert {n for n, _ in entries} == expected
        if name == 'CausalTransportAudit':
            new_names = expected
        for theorem, axioms in entries:
            actual = set(a.strip() for a in axioms.split(',') if a.strip())
            assert actual <= algebra.ALLOWED_AXIOMS, (theorem, actual)
            audited[theorem] = sorted(actual)
    assert all(sha(REPO / path) == digest for path, digest in before.items())
    assert len(builds) == 233 and len(audited) == 1252 and len(new_names) == 38
    prior_report = json.loads((SESSION / 'validation_021/verification.json').read_text())
    prior_protected = prior_report['source_sha256']
    assert all(sha(REPO / p) == h for p, h in prior_protected.items()), 'Earlier Lean milestone changed'
    global_baseline = json.loads((SESSION / 'causal_transport_baseline.json').read_text())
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
        'status': 'PASS_LEAN_ORIGINAL_D6_MINIMAX_CONTROLLED_TRANSPORT',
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
        'rational_positive_candidate_approximation_formalized': True,
        'cell_denominator_clearing_multiple_of_forty_five_formalized': True,
        'exact_profile_integer_recovery_all_indices_formalized': True,
        'whole_recovery_sequence_cell_convergence_formalized': True,
        'entire_congruence_class_asymptotic_upper_formalized': True,
        'actual_integer_minimum_gap_full_class_limit_formalized': True,
        'actual_minimum_limit_degree_six_certificate_formalized': True,
        'full_tensor_norm_asymptotic_formalized': True,
        'actual_minimum_limit_scope': 'Actual minima M_q and lambda_q, every sufficiently large q with q%45=7, explicit epsilon threshold and every divergent natural parameter sequence eventually in the class. The limit is gamma*pencilEnergy(theta), whose minimal polynomial over Q has degree six. Only theta in the isolating interval and thetaPoly(theta)=0 are hypotheses in the final convergence theorem. Rational positive approximation, exact-profile integer recovery, support, mass, margins, cell convergence and comparison to the true integer minimum are derived. No minimizer, coupling, positivity, profile, Taylor or cluster hypothesis remains in the final theorem.',
        'actual_integer_minimum_first_order_all_q_formalized': True,
        'actual_minima_positivity_all_q_including_zero_formalized': True,
        'exact_inverse_cube_factorizations_formalized': True,
        'actual_inverse_cube_full_class_limits_formalized': True,
        'inverse_cube_common_epsilon_threshold_formalized': True,
        'finite_causal_probability_tv_foundations_formalized': True,
        'three_round_causal_transcript_law_formalized': True,
        'sixteen_state_operational_minimax_defined_formalized': True,
        'causal_operational_minimax_zero_one_bounds_formalized': True,
        'causal_common_preparation_mixture_bound_formalized': True,
        'deterministic_policy_tv_failure_identity_formalized': True,
        'independent_seeded_policy_behavioral_reduction_formalized': True,
        'causal_operational_spectral_reduction_formalized': True,
        'operational_success_inverse_cube_limits_formalized': True,
        'inverse_cube_scope': 'Actual tensor minima: M_q/q tends to one on all natural q, both minima are positive including q=0. Exact factorizations and q^4*(1-M_q^-3/lambda_q^-3), q^7*(lambda_q^-3-M_q^-3) tend to 3*gamma*pencilEnergy(theta) on the whole class q%45=7, with a common epsilon threshold and every divergent natural sequence eventually in the class. The optimal success is defined as one minus the original operational minimax and proved equal to M_q^-3. Its q^3 normalization tends to one on all q; both benchmark discrepancies have the displayed limits. The relaxed inverse cube remains a tensor benchmark, without a separately defined relaxed causal model.',
        'causal_contract_scope': 'Finite real normalized laws; full observable action/observation histories for three rounds; action first; encode reads the label once; transition has only time, current state and action; sixteen persistent states and external clock. Infimum over one common machine then supremum over point labels and independent behavioral adaptive policies. TV bounds, deterministic ideal transcript and preparation mixture bound proved. Independent finite and general measurable seed spaces have the same worst-case value as deterministic testers. Constant-action normal form, calendar tensor realization, calendar spectral optimality including singular supports and operational minimax lower bound proved; controlled action transport and attained original minimax equality are now proved, also for the supremum over all mixed preparations. One fixed optimal machine works for all independent finite and measurable tester seed spaces and all preparation mixtures.',
        'finite_independent_table_law_and_marginals_formalized': True,
        'exact_behavioral_common_table_transcript_mixture_formalized': True,
        'finite_persistent_tester_seed_execution_formalized': True,
        'arbitrary_probability_seed_finite_table_projection_formalized': True,
        'measurable_seed_transcript_expectation_identity_formalized': True,
        'worst_behavioral_tester_deterministically_attained_formalized': True,
        'seeded_behavioral_deterministic_worst_case_equality_formalized': True,
        'tester_randomization_scope': 'Every finite machine and preparation, three action-before-observation rounds, full tester history. A normalized law on deterministic tables depends only on the behavioral tester and reproduces the original transcript law simultaneously for every machine. Finite persistent tester seeds are modeled by actual seeded execution and an exact conditioning identity. Arbitrary probability seed spaces with explicitly measurable table fibers project to a finite law; transcript probabilities equal integrals of the fixed-program transcript probabilities. For every D6 machine and every natural q, the behavioral supremum is attained by a deterministic label/table and equals the seeded supremum on every independent probability space. The seed belongs solely to the tester and is never an input to a machine kernel. Tester randomization alone makes no normal-form or spectral assertion.',
        'constant_transcript_hidden_path_expansion_formalized': True,
        'simultaneous_encoder_purification_redirection_formalized': True,
        'normalized_block_pruning_zero_mass_and_empty_blocks_formalized': True,
        'causal_constant_action_normal_form_formalized': True,
        'd6_calendar_success_from_original_worst_case_formalized': True,
        'calendar_natural_tensor_exact_mass_formalized': True,
        'every_d6_integer_tensor_calendar_realization_formalized': True,
        'normal_form_scope': 'Every finite nonempty state type, three constant-action rounds, full original transcript law. Exact hidden-path expansion, common deterministic encoder and output-dependent redirection, and normalized block pruning prove simultaneous improvement for every label. Empty blocks retain arbitrary normalized rows; zero initial block masses require no division. For D6, every natural q including zero, a supported calendar has zero-action error no larger than any given machine labelwise and success at least one minus its original worst-case error. Calendars yield natural tensors of mass 16q+10 and every such tensor is realized with label multiplicities. The normal-form theorem alone makes no spectral assertion. Calendar spectral optimality, controlled action transport and the operational inverse-cube identity are proved separately from the constant-action normal-form theorem.',
        'calendar_spectral_bound_closed_profiles_formalized': True,
        'actual_positive_tensor_maximizer_stationarity_formalized': True,
        'normalized_incidence_completion_formalized': True,
        'positive_majorant_calendar_construction_formalized': True,
        'calendar_row_compactness_and_supported_limit_formalized': True,
        'calendar_spectral_attainment_singular_supports_formalized': True,
        'calendar_spectral_optimality_formalized': True,
        'every_d6_integer_tensor_spectral_realization_formalized': True,
        'original_causal_worst_case_spectral_lower_bound_formalized': True,
        'original_causal_minimax_spectral_lower_bound_formalized': True,
        'spectral_scope': 'Every finite nonempty label type, three maps into Fin16, and genuine normalized finite row laws. For A counting calendar intersections with multiplicities, the guaranteed constant-action success is exactly 1/norm(castTensor A)^3: one supported calendar attains the uniform lower bound and every row-normalized calendar has a label at or below it. All cell zeros, disconnected supports, empty blocks and parallel labels are included. The norm uses three independent nonnegative l3 unit profiles, including boundary vectors. Stationarity and strict positivity are derived for actual maximizers of strictly positive majorants. Rational positive regularization, row compactness and norm continuity remove all support assumptions without adding labels or states. Every D6 integer tensor is realized for every natural q including zero. The original operational minimax and every machine worst-case error are at least 1-1/integerMinimum(q)^3. Controlled action transport, the opposite operational inequality, the attained minimax identity and operational inverse-cube limits are proved in separate modules of this replay.',
        'generic_injective_response_causal_history_identity_formalized': True,
        'controlled_calendar_full_transcript_law_formalized': True,
        'controlled_action_transport_without_added_state_formalized': True,
        'original_d6_minimax_attained_spectral_formula_formalized': True,
        'one_optimal_machine_all_private_seed_preparation_mixtures_formalized': True,
        'all_preparation_supremum_and_minimax_equal_point_versions_formalized': True,
        'operational_success_normalized_first_order_all_q_formalized': True,
        'operational_benchmark_deficit_full_class_limits_formalized': True,
        'transport_scope': 'Finite label, state, action and observation types; three action-before-observation rounds; response injective in the proposal at each fixed action. A single controlled calendar machine draws proposals from its current-state row, emits response(proposal,action), and updates from the proposal, with the same persistent state type and no preparation/history/seed input. For every deterministic adaptive policy the original full ideal-transcript probability equals the three incidence weights. D6 modular addition is injective; for every natural q including zero the actual operational infimum over common machines is attained and equals 1-1/integerMinimum(q)^3. The same value holds after taking the supremum over all mixed preparations. One fixed chosen optimal machine satisfies the bound for every behavioral policy, every independent finite or arbitrary probability tester seed with measurable table fibers, and every preparation mixture. Success is defined from this original minimax, is strictly positive, and q^3 times success tends to one on all q. Its relative and absolute deficits against the relaxed tensor inverse-cube benchmark converge at q^4 and q^7 scales to 3*gamma*pencilEnergy(theta), on every divergent sequence eventually in q%45=7 and on the whole congruence class with a common epsilon threshold, under only the isolating interval and thetaPoly root hypotheses. No relaxed causal optimization model, general number of rounds/states or new priority claim is concluded.',
        'remaining_obligations': [
            'explicit derivative/Hessian correspondence in cubic coordinates, beyond the exact polynomial route already compiled',
            'general-round/state/weighted spectral and operational claims beyond the D6 specialization, including historical norm-normalization correspondence',
            'arithmetic and rigidity consequences beyond the tensor inverse-cube limits, and the complete historical-claim catchup'],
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
