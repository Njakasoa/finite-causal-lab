"""One-command, dependency-free, bounded reproduction of the archived research."""

from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parent


def command(arguments, echo_output=True):
    print("RUN", " ".join(arguments), flush=True)
    result = subprocess.run([sys.executable, *arguments], cwd=ROOT,
                            env={**os.environ, "PYTHONPATH": str(ROOT / "src")},
                            capture_output=True, text=True, timeout=600)
    if result.stdout and echo_output:
        print(result.stdout, end="")
    if result.stderr:
        print(result.stderr, end="")
    if result.returncode:
        raise RuntimeError(f"command failed with exit status {result.returncode}")
    return result.stdout


def main():
    started = time.perf_counter()
    print("Python", sys.version.split()[0], "| one child process at a time | 600s timeout per command")
    command(["-m", "unittest", "discover", "-s", "tests", "-v"])
    archived = ROOT / "experiments/results/certificate.json"
    run = json.loads(archived.with_name("run.json").read_text())
    for relative, expected in run["source_sha256"].items():
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT) or sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError("archived generator source provenance differs: " + relative)
    with tempfile.TemporaryDirectory(prefix="finite-causal-reproduction-") as directory:
        command(["-m", "experiments.run", "--output", directory])
        fresh = Path(directory) / "certificate.json"
        if fresh.read_bytes() != archived.read_bytes():
            raise RuntimeError("regenerated certificate differs byte-for-byte from the archive")
        result = json.loads(command(["certificates/verify.py", str(fresh)]))
    round_two = json.loads(command(["-m", "experiments.round2.reproduce"]))
    round_three = command(["-m", "experiments.round3.check_four_symbols"], echo_output=False)
    if round_three.encode() != (ROOT / "experiments/round3/four_symbol_witness.json").read_bytes():
        raise RuntimeError("four-symbol witness differs byte-for-byte from the archive")
    print("Four-symbol extension: byte-identical witness and independent check PASS")
    round_four = json.loads(command(["-B", "-m", "experiments.round4.reproduce"], echo_output=False))
    entropy_manifest = json.loads((ROOT / "experiments/round4/entropy_provenance.json").read_text())
    for relative, expected in entropy_manifest["sha256"].items():
        path = (ROOT / relative).resolve()
        if not path.is_relative_to(ROOT) or sha256(path.read_bytes()).hexdigest() != expected:
            raise RuntimeError("entropy certificate provenance differs: " + relative)
    entropy_fresh = command(["-B", "-c", "import json; "
                             "from experiments.round4.entropy_certificate import build; "
                             "print(json.dumps(build(), indent=2, sort_keys=True))"], echo_output=False)
    if entropy_fresh.encode() != (ROOT / "experiments/round4/entropy_lower_bound.json").read_bytes():
        raise RuntimeError("entropy lower bound differs byte-for-byte from the archive")
    entropy_result = json.loads(command(["certificates/diagonal_capacity.py",
                                         "experiments/round4/entropy_lower_bound.json"]))
    print("Partition witnesses and entropy exclusions: provenance and independent checks PASS")
    round_five = json.loads(command(["-B", "-m", "experiments.round5.reproduce"], echo_output=False))
    print("Nonuniform witnesses and global count optima: independent exact checks PASS")
    round_six = json.loads(command(["-B", "-m", "experiments.round6.reproduce"], echo_output=False))
    print("Common-encoder preparations, adaptive policies and spectral witnesses: exact checks PASS")
    round_seven = json.loads(command(["-B", "-m", "experiments.round7.reproduce"], echo_output=False))
    print("Integer spectral optima, exhaustive matrix coverage and rational models: exact checks PASS")
    round_eight = json.loads(command(["-B", "-m", "experiments.round8.reproduce"], echo_output=False))
    print("Four-state optima and rounded spectral-gap constructions: exact checks PASS")
    round_ten = json.loads(command(["-B", "-m", "experiments.round10.reproduce"], echo_output=False))
    print("Sharp asymptotic constructions and rational spectral brackets: exact checks PASS")
    round_eleven = json.loads(command(["-B", "-m", "experiments.round11.reproduce"], echo_output=False))
    print("Sparse memory models and dense three-round calendar exclusions: exact checks PASS")
    round_twelve = json.loads(command(["-B", "-m", "experiments.round12.reproduce"], echo_output=False))
    print("Binary three-round calendar classifications through thirteen labels: exact checks PASS")
    round_thirteen = json.loads(command(["-B", "-m", "experiments.round13.reproduce"], echo_output=False))
    print("General-horizon rational models and four finite calendar classifications: exact checks PASS")
    round_fourteen = json.loads(command(["-B", "-m", "experiments.round14.reproduce"], echo_output=False))
    print("Binary four-round models, small witnesses and calendar classifications: exact checks PASS")
    round_fifteen = json.loads(command(["-B", "-m", "experiments.round15.reproduce"], echo_output=False))
    print("Eventual-layer compressed calendars and rational kernels: exact checks PASS")
    round_sixteen = json.loads(command(["-B", "-m", "experiments.round16.reproduce"], echo_output=False))
    print("Integer-gap quadratic constants, singular limits and exact coverage: checks PASS")
    round_seventeen = json.loads(command(["-B", "-m", "experiments.round17.reproduce"], echo_output=False))
    print("Binary odd-horizon constants, seeds and variance counterexample: exact checks PASS")
    round_eighteen = json.loads(command(["-B", "-m", "experiments.round18.reproduce"], echo_output=False))
    print("Ternary four-round constants, seeds and arithmetic curvature: exact checks PASS")
    round_nineteen = json.loads(command(["-B", "-m", "experiments.round19.reproduce"], echo_output=False))
    print("Variance obstruction, exact global dual and ternary five-round witnesses: checks PASS")
    round_twenty = json.loads(command(["-B", "-m", "experiments.round20.reproduce"], echo_output=False))
    print("Infinite forced-covariance family, universal rational optimum and stability: checks PASS")
    round_twenty_one = json.loads(command(["-B", "-m", "experiments.round21.reproduce"], echo_output=False))
    print("Central degree feasibility and constrained-profile variance escapes: checks PASS")
    round_twenty_two = json.loads(command(["-B", "-m", "experiments.round22.reproduce"], echo_output=False))
    print("Block balancing, category compression and rational circuit closure: checks PASS")
    round_twenty_three = json.loads(command(["-B", "-m", "experiments.round23.reproduce"], echo_output=False))
    print("Two-round rational profiles and minimal-support circuit certificates: checks PASS")
    round_twenty_four = json.loads(command(["-B", "-m", "experiments.round24.reproduce"], echo_output=False))
    round_twenty_five = json.loads(command(["-B", "-m", "experiments.round25.reproduce"], echo_output=False))
    round_twenty_six = json.loads(command(["-B", "-m", "experiments.round26.reproduce"], echo_output=False))
    round_twenty_seven = json.loads(command(["-B", "-m", "experiments.round27.reproduce"], echo_output=False))
    round_twenty_eight = json.loads(command(["-B", "-m", "experiments.round28.reproduce"], echo_output=False))
    round_twenty_nine = json.loads(command(["-B", "-m", "experiments.round29.reproduce"], echo_output=False))
    round_thirty = json.loads(command(["-B", "-m", "experiments.round30.reproduce"], echo_output=False))
    round_thirty_one = json.loads(command(["-B", "-m", "experiments.round31.reproduce"], echo_output=False))
    round_thirty_two = json.loads(command(["-B", "-m", "experiments.round32.reproduce"], echo_output=False))
    round_thirty_three = json.loads(command(["-B", "-m", "experiments.round33.reproduce"], echo_output=False))
    round_thirty_four = json.loads(command(["-B", "-m", "experiments.round34.reproduce"], echo_output=False))
    round_thirty_five = json.loads(command(["-B", "-m", "experiments.round35.reproduce"], echo_output=False))
    round_thirty_six = json.loads(command(["-B", "-m", "experiments.round36.reproduce"], echo_output=False))
    round_thirty_seven = json.loads(command(["-B", "-m", "experiments.round37.reproduce"], echo_output=False))
    round_thirty_eight = json.loads(command(["-B", "-m", "experiments.round38.reproduce"], echo_output=False))
    # Each universal round39 domain is a separate experiment with its own
    # 570-second alarm and this launcher's 600-second subprocess limit.
    round_thirty_nine = json.loads(command(["-B", "-m", "experiments.round39.reproduce"], echo_output=False))
    round_thirty_nine_baseline = json.loads(command(["-B", "experiments/round39_central/reproduce.py", "--baseline"], echo_output=False))
    round_thirty_nine_domains = [
        json.loads(command(["-B", "experiments/round39_central/reproduce.py",
                            "--s", str(sign), "--triangle", triangle], echo_output=False))
        for sign, triangle in ((-1, "low"), (-1, "high"), (1, "low"), (1, "high"))
    ]
    round_forty = json.loads(command(["-B", "-m", "experiments.round40.reproduce"], echo_output=False))
    round_forty_baseline = json.loads(command(["-B", "experiments/round40_central/reproduce.py", "--baseline"], echo_output=False))
    round_forty_domains = [
        json.loads(command(["-B", "experiments/round40_central/reproduce.py",
                            "--s", str(sign), "--triangle", triangle], echo_output=False))
        for sign, triangle in ((-1, "low"), (-1, "high"), (1, "low"), (1, "high"))
    ]
    round_forty_one = json.loads(command(["-B", "-m", "experiments.round41.reproduce"], echo_output=False))
    round_forty_one_central = json.loads(command(["-B", "experiments/round41_central/reproduce.py", "--all"], echo_output=False))
    round_forty_two = json.loads(command(["-B", "-m", "experiments.round42.reproduce"], echo_output=False))
    round_forty_two_lower = json.loads(command(["-B", "experiments/round42_lower/reproduce.py", "--all"], echo_output=False))
    round_forty_three = json.loads(command(["-B", "-m", "experiments.round43.reproduce"], echo_output=False))
    round_forty_three_terminal = json.loads(command(["-B", "experiments/round43_lower/reproduce.py", "--all"], echo_output=False))
    round_forty_four = json.loads(command(["-B", "-m", "experiments.round44.reproduce"], echo_output=False))
    round_forty_five = json.loads(command(["-B", "-m", "experiments.round45.reproduce"], echo_output=False))
    round_forty_six = json.loads(command(["-B", "-m", "experiments.round46.reproduce"], echo_output=False))
    round_forty_seven = json.loads(command(["-B", "-m", "experiments.round47.reproduce"], echo_output=False))
    round_forty_eight = json.loads(command(["-B", "-m", "experiments.round48.reproduce"], echo_output=False))
    round_forty_nine = json.loads(command(["-B", "-m", "experiments.round49.reproduce"], echo_output=False))
    round_fifty = json.loads(command(["-B", "-m", "experiments.round50.reproduce"], echo_output=False))
    round_fifty_one = json.loads(command(["-B", "-m", "experiments.round51.reproduce"], echo_output=False))
    round_fifty_two = json.loads(command(["-B", "-m", "experiments.round52.reproduce"], echo_output=False))
    round_fifty_three = json.loads(command(["-B", "-m", "experiments.round53.reproduce"], echo_output=False))
    round_fifty_four = json.loads(command(["-B", "-m", "experiments.round54.reproduce"], echo_output=False))
    round_fifty_six = json.loads(command(["-B", "-m", "experiments.round56.reproduce"], echo_output=False))
    round_fifty_seven = json.loads(command(["-B", "-m", "experiments.round57.reproduce"], echo_output=False))
    round_fifty_eight = json.loads(command(["-B", "-m", "experiments.round58.reproduce"], echo_output=False))
    round_fifty_nine = json.loads(command(["-B", "-m", "experiments.round59.reproduce"], echo_output=False))
    round_sixty = json.loads(command(["-B", "-m", "experiments.round60.reproduce"], echo_output=False))
    round_sixty_one = json.loads(command(["-B", "-m", "experiments.round61.reproduce"], echo_output=False))
    round_sixty_two = json.loads(command(["-B", "-m", "experiments.round62.reproduce"], echo_output=False))
    round_sixty_three = json.loads(command(["-B", "-m", "experiments.round63.reproduce"], echo_output=False))
    round_sixty_five = json.loads(command(["-B", "-m", "experiments.round65.reproduce"], echo_output=False))
    round_sixty_six = json.loads(command(["-B", "-m", "experiments.round66.reproduce"], echo_output=False))
    round_sixty_seven = json.loads(command(["-B", "-m", "experiments.round67.reproduce"], echo_output=False))
    round_sixty_eight = json.loads(command(["-B", "-m", "experiments.round68.reproduce"], echo_output=False))
    round_sixty_nine = json.loads(command(["-B", "-m", "experiments.round69.reproduce"], echo_output=False))
    round_seventy = json.loads(command(["-B", "-m", "experiments.round70_final.reproduce"], echo_output=False))
    round_seventy_one = json.loads(command(["-B", "-m", "experiments.round71.reproduce"], echo_output=False))
    round_seventy_two = json.loads(command(["-B", "-m", "experiments.round72.reproduce"], echo_output=False))
    round_seventy_three = json.loads(command(["-B", "-m", "experiments.round73.reproduce"], echo_output=False))
    round_seventy_four = json.loads(command(["-B", "-m", "experiments.round74.reproduce"], echo_output=False))
    round_seventy_five_mass = json.loads(command(["-B", "-m", "experiments.round75.reproduce_mass"], echo_output=False))
    round_seventy_five_pb_first = json.loads(command(["-B", "-m", "experiments.round75.reproduce_aux", "--part", "first"], echo_output=False))
    round_seventy_five_pb_second = json.loads(command(["-B", "-m", "experiments.round75.reproduce_aux", "--part", "second"], echo_output=False))
    round_seventy_six_g188 = json.loads(command(["-B", "-m", "experiments.round76.reproduce_group", "--group", "g188"], echo_output=False))
    round_seventy_six_g190 = json.loads(command(["-B", "-m", "experiments.round76.reproduce_group", "--group", "g190"], echo_output=False))
    round_seventy_six_g206 = json.loads(command(["-B", "-m", "experiments.round76.reproduce_group", "--group", "g206"], echo_output=False))
    round_seventy_six_auxiliary = json.loads(command(["-B", "-m", "experiments.round76.reproduce_aux"], echo_output=False))
    round_seventy_seven_g48 = json.loads(command(["-B", "-m", "experiments.round77.reproduce_group", "--group", "g48"], echo_output=False))
    round_seventy_seven_g109 = json.loads(command(["-B", "-m", "experiments.round77.reproduce_group", "--group", "g109"], echo_output=False))
    round_seventy_seven_g162 = json.loads(command(["-B", "-m", "experiments.round77.reproduce_group", "--group", "g162"], echo_output=False))
    round_seventy_seven_auxiliary = json.loads(command(["-B", "-m", "experiments.round77.reproduce_aux"], echo_output=False))
    round_seventy_eight = json.loads(command(["-B", "-m", "experiments.round78.reproduce"], echo_output=False))
    round_seventy_nine = json.loads(command(["-B", "-m", "experiments.round79.reproduce"], echo_output=False))
    round_fifty_five = json.loads(command(["-B", "-m", "experiments.round55.reproduce"], echo_output=False))
    print("Irrational fixed-profile energy, uniqueness and rational bounds: checks PASS")
    print(json.dumps({"status": "PASS", "certificate_sha256": result["certificate_sha256"],
                      "first_round_verified_cases": len(result["verified_cases"]),
                      "second_round_verified_cases": sum(len(item.get("verified_cases", [item]))
                                                         for item in round_two["verified"]),
                      "third_round_verified_cases": 1,
                      "fourth_round_verified": round_four["verified"],
                      "fourth_round_verified_cases": round_four["verified_cases"],
                      "verified_star_regimes": round_four["verified_star_regimes"],
                      "global_lower_bound": entropy_result,
                      "nonuniform_verified_witnesses": round_five["verified_witnesses"],
                      "nonuniform_balanced_exclusions": round_five["verified_balanced_exclusions"],
                      "nonuniform_certified_optima": round_five["certified_global_optima"],
                      "nonuniform_static_optima": round_five["optimal_count_check"]["static_optimal_instances"],
                      "nonuniform_strict_dynamic_gains": round_five["optimal_count_check"]["strict_dynamic_gain_instances"],
                      "robust_preparation_laws": round_six["preparation_laws_verified"],
                      "robust_controlled_extrema": round_six["controlled_extrema_verified"],
                      "external_seed_counterexamples": round_six["shared_seed_counterexamples"],
                      "spectral_models": round_six["spectral_models"],
                      "spectral_preparation_laws": round_six["spectral_preparation_laws_verified"],
                      "integer_matrix_optima": round_seven["verified_global_matrix_optima"],
                      "integer_matrices_covered": round_seven["covered_matrices"],
                      "integer_matrix_model_laws": round_seven["preparation_laws_verified"],
                      "four_state_matrix_optima": round_eight["verified_global_matrix_optima"],
                      "four_state_matrices_covered": round_eight["covered_integer_matrices"],
                      "four_state_tables_enumerated": round_eight["enumerated_fixed_margin_matrices"],
                      "rounded_gap_instances": round_eight["verified_rounded_gap_instances"],
                      "double_rounded_witnesses": round_ten["verified_witnesses"],
                      "double_rounded_positive_minors": round_ten["positive_leading_minors"],
                      "sparse_memory_models": round_eleven["sparse_models"],
                      "sparse_memory_complete_laws": round_eleven["complete_laws"],
                      "three_round_calendar_types": round_eleven["dense_calendar_types"],
                      "three_round_calendar_exclusions": round_eleven["dense_calendar_exclusions"],
                      "three_round_integer_tensors": round_eleven["dense_integer_tensors"],
                      "binary_three_round_new_types": round_twelve["verified_types"],
                      "binary_three_round_new_exclusions": round_twelve["excluded_types"],
                      "binary_three_round_new_tensors": round_twelve["covered_tensors"],
                      "general_horizon_models": round_thirteen["verified_models"],
                      "general_horizon_kernels": round_thirteen["kernels_checked"],
                      "general_horizon_constant_words": round_thirteen["constant_words_checked"],
                      "binary_higher_horizon_types": round_thirteen["verified_types"],
                      "binary_higher_horizon_exclusions": round_thirteen["excluded_types"],
                      "binary_higher_horizon_tensors": round_thirteen["covered_tensors"],
                      "binary_four_round_models": round_fourteen["verified_models"],
                      "binary_four_round_kernels": round_fourteen["kernels_checked"],
                      "binary_four_round_constant_words": round_fourteen["constant_words_checked"],
                      "binary_four_round_types": round_fourteen["verified_types"],
                      "binary_four_round_exclusions": round_fourteen["excluded_types"],
                      "binary_four_round_tensors": round_fourteen["covered_tensors"],
                      "binary_four_round_small_attempts": round_fourteen["small_attempts"],
                      "eventual_layer_models": round_fifteen["verified_models"],
                      "eventual_layer_compressed_cells": round_fifteen["compressed_cells"],
                      "eventual_layer_represented_labels": round_fifteen["represented_labels"],
                      "eventual_layer_residual_rows": round_fifteen["residual_rows"],
                      "eventual_layer_kernels": round_fifteen["kernels_checked"],
                      "commensurate_models": round_sixteen["commensurate_models"],
                      "commensurate_dominant_cells": round_sixteen["commensurate_dominant_cells"],
                      "commensurate_seed_cells": round_sixteen["commensurate_seed_cells"],
                      "integer_gap_finite_controls": round_sixteen["finite_controls"],
                      "integer_gap_divergent_controls": round_sixteen["divergent_controls"],
                      "integer_gap_upper_patterns": round_sixteen["upper_patterns"],
                      "integer_gap_primary_constants": round_sixteen["primary_constants"],
                      "binary_odd_gap_models": round_seventeen["models"],
                      "binary_odd_gap_dominant_cells": round_seventeen["dominant_cells"],
                      "binary_odd_gap_seed_cells": round_seventeen["seed_cells"],
                      "binary_odd_gap_counterexample": round_seventeen["counterexample"],
                      "ternary_four_gap": round_eighteen["constants"],
                      "ternary_recovery_calendars": round_eighteen["recovery_calendars"],
                      "variance_obstruction": round_nineteen["obstruction"],
                      "ternary_five_gap": round_nineteen["ternary"],
                      "attainment_scan": round_nineteen["scans"]["expanded_scan.jsonl"],
                      "forced_covariance_family": round_twenty["universal"],
                      "covariance_stability": round_twenty["claude_audit"],
                      "central_profile_and_variance_checks": {k:v for k,v in round_twenty_one.items() if k not in ("sha256", "elapsed_seconds")},
                      "block_and_circuit_checks": {k:v for k,v in round_twenty_two.items() if k not in ("sha256", "elapsed_seconds")},
                      "exhaustive_pairs": 256,
                      "verifier_sha256": sha256((ROOT / "certificates/verify.py").read_bytes()).hexdigest(),
                      "rational_profiles_and_supports": {k:v for k,v in round_twenty_three.items() if k not in ("sha256", "elapsed_seconds")},
                      "irrational_profile": {k:v for k,v in round_twenty_four.items() if k not in ("sha256", "elapsed_seconds")},
                      "global_profile_radius": {k:v for k,v in round_twenty_five.items() if k not in ("sha256", "elapsed_seconds")},
                      "scalar_equality_classification": {k:v for k,v in round_twenty_six.items() if k not in ("sha256", "elapsed_seconds")},
                      "exchangeable_rationality_and_extreme_layers": {k:v for k,v in round_twenty_seven.items() if k not in ("sha256", "elapsed_seconds")},
                      "global_canonical_profile_and_uniform_dimension": {k:v for k,v in round_twenty_eight.items() if k not in ("sha256", "elapsed_seconds")},
                      "constant_support_and_sparse_marking": {k:v for k,v in round_twenty_nine.items() if k not in ("sha256", "elapsed_seconds")},
                      "binary_complexity_oracles_and_central_faces": {k:v for k,v in round_thirty.items() if k not in ("sha256", "elapsed_seconds")},
                      "canonical_variance_feasibility_and_contrasts": {k:v for k,v in round_thirty_one.items() if k not in ("sha256", "elapsed_seconds")},
                      "rational_optimal_polytopes_and_odd_horizons": {k:v for k,v in round_thirty_two.items() if k not in ("sha256", "elapsed_seconds")},
                      "covariance_intervals_and_full_circuits": {k:v for k,v in round_thirty_three.items() if k not in ("sha256", "elapsed_seconds")},
                      "algebraic_witnesses_and_hard_face_margins": {k:v for k,v in round_thirty_four.items() if k not in ("sha256", "elapsed_seconds")},
                      "singleton_and_central_stationarity": {k:v for k,v in round_thirty_five.items() if k not in ("sha256", "elapsed_seconds")},
                      "outer_stationarity_and_rare_projection": {k:v for k,v in round_thirty_six.items() if k not in ("sha256", "elapsed_seconds")},
                      "universal_outer_rationality": {k:v for k,v in round_thirty_seven.items() if k not in ("sha256", "elapsed_seconds")},
                      "central_order_and_branch_obstructions": {k:v for k,v in round_thirty_eight.items() if k not in ("sha256", "elapsed_seconds")},
                      "two_pair_soft_phase_audit": {k:v for k,v in round_thirty_nine.items() if k not in ("sha256", "elapsed_seconds")},
                      "two_pair_soft_phase_baseline": round_thirty_nine_baseline,
                      "soft_cube_price_event_exclusion": round_thirty_nine_domains,
                      "extreme_and_line_support_audit": {k:v for k,v in round_forty.items() if k not in ("sha256", "elapsed_seconds")},
                      "line_support_model_baseline": round_forty_baseline,
                      "line_support_exclusion": round_forty_domains,
                      "p01_order_obstruction_audit": {k:v for k,v in round_forty_one.items() if k not in ("sha256", "elapsed_seconds")},
                      "p01_order_obstruction_certificates": round_forty_one_central,
                      "lower_support_audit": {k:v for k,v in round_forty_two.items() if k not in ("sha256", "elapsed_seconds")},
                      "lower_critical_certificates": round_forty_two_lower,
                      "lower_physical_obstruction_audit": {k:v for k,v in round_forty_three.items() if k not in ("sha256", "elapsed_seconds")},
                      "lower_terminal_certificates": round_forty_three_terminal,
                      "middle_determinant_audit": {k:v for k,v in round_forty_four.items() if k not in ("sha256", "elapsed_seconds")},
                      "middle_planar_obstruction_audit": {k:v for k,v in round_forty_five.items() if k not in ("sha256", "elapsed_seconds")},
                      "middle_regional_obstruction_audit": {k:v for k,v in round_forty_six.items() if k not in ("sha256", "elapsed_seconds")},
                      "middle_low_plus_obstruction_audit": {k:v for k,v in round_forty_seven.items() if k not in ("sha256", "elapsed_seconds")},
                      "critical_high_and_p11_obstructions": {k:v for k,v in round_forty_eight.items() if k not in ("sha256", "elapsed_seconds")},
                      "strict_rank_five_exposure": {k:v for k,v in round_fifty_six.items() if k not in ("sha256", "elapsed_seconds")},
                      "four_round_scalar_and_ef56_exclusion": {k:v for k,v in round_fifty_seven.items() if k not in ("sha256", "elapsed_seconds")},
                      "central_nonscalar_five_round": {k:v for k,v in round_fifty_eight.items() if k not in ("sha256", "elapsed_seconds")},
                      "nonzero_intergroup_offset": {k:v for k,v in round_fifty_nine.items() if k not in ("sha256", "elapsed_seconds")},
                      "conditional_alignment_and_stationarity": {k:v for k,v in round_sixty.items() if k not in ("sha256", "elapsed_seconds")},
                      "positive_ray_stationarity_exclusion": {k:v for k,v in round_sixty_one.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_cube_finite_and_margin_reduction": {k:v for k,v in round_sixty_two.items() if k not in ("sha256", "elapsed_seconds")},
                      "uniform_pure_cube_exclusion": {k:v for k,v in round_sixty_three.items() if k not in ("sha256", "elapsed_seconds")},
                      "uniform_double_link_exclusion": {k:v for k,v in round_sixty_five.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_line_halfline_exclusion": {k:v for k,v in round_sixty_six.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_line_full_mass_exclusion": {k:v for k,v in round_sixty_seven.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_line_54_55_exclusion": {k:v for k,v in round_sixty_eight.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_line_asymmetric_reduction": {k:v for k,v in round_sixty_nine.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_line_positive_resultant_obstruction": {k:v for k,v in round_seventy.items() if k not in ("sha256", "elapsed_seconds")},
                      "pure_line_last_card_obstruction": {k:v for k,v in round_seventy_one.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_co_obstructions": {k:v for k,v in round_seventy_two.items() if k not in ("sha256", "elapsed_seconds")},
                      "public_openai_math_transfer_audit": {k:v for k,v in round_seventy_three.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_obstructions": {k:v for k,v in round_seventy_four.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_obstructions_75": {k:v for k,v in round_seventy_five_mass.items() if k not in ("sha256", "elapsed_seconds")},
                      "pb_swap_first": {k:v for k,v in round_seventy_five_pb_first.items() if k not in ("sha256", "elapsed_seconds", "records")},
                      "pb_swap_second_and_public_method": {k:v for k,v in round_seventy_five_pb_second.items() if k not in ("sha256", "elapsed_seconds", "records")},
                      "mixed_mass_76_g188": {k:v for k,v in round_seventy_six_g188.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_76_g190": {k:v for k,v in round_seventy_six_g190.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_76_g206": {k:v for k,v in round_seventy_six_g206.items() if k not in ("sha256", "elapsed_seconds")},
                      "independent_supports_and_public_method_76": {k:v for k,v in round_seventy_six_auxiliary.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_77_g48": {k:v for k,v in round_seventy_seven_g48.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_77_g109": {k:v for k,v in round_seventy_seven_g109.items() if k not in ("sha256", "elapsed_seconds")},
                      "mixed_mass_77_g162": {k:v for k,v in round_seventy_seven_g162.items() if k not in ("sha256", "elapsed_seconds")},
                      "cp_connectivity_and_public_method_77": {k:v for k,v in round_seventy_seven_auxiliary.items() if k not in ("sha256", "elapsed_seconds")},
                      "independent_obstructions_and_population_boundary_78": {k:v for k,v in round_seventy_eight.items() if k not in ("sha256", "elapsed_seconds")},
                      "four_soft_circuit_degree_and_claude_recovery_79": {k:v for k,v in round_seventy_nine.items() if k not in ("sha256", "elapsed_seconds")},
                      "universal_algebraic_witness_audit": {k:v for k,v in round_fifty_five.items() if k not in ("sha256", "elapsed_seconds")},
                      "universal_algebraic_degree_audit": {k:v for k,v in round_fifty_four.items() if k not in ("sha256", "elapsed_seconds")},
                      "nonperiodic_sharp_integer_gap": {k:v for k,v in round_fifty_three.items() if k not in ("sha256", "elapsed_seconds")},
                      "degree_six_integer_gap": {k:v for k,v in round_fifty_two.items() if k not in ("sha256", "elapsed_seconds")},
                      "single_hard_pair_structure": {k:v for k,v in round_fifty_one.items() if k not in ("sha256", "elapsed_seconds")},
                      "two_hard_pair_branch_closure": {k:v for k,v in round_fifty.items() if k not in ("sha256", "elapsed_seconds")},
                      "off_collision_catalogue_closure": {k:v for k,v in round_forty_nine.items() if k not in ("sha256", "elapsed_seconds")},
                      "total_seconds": round(time.perf_counter() - started, 3)}, indent=2))


if __name__ == "__main__":
    main()
