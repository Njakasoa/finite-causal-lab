import DegreeSix.StochasticCubicDefect
import DegreeSix.SmoothingScalarTest

set_option autoImplicit false

#check @DegreeSix.Blocks.window_energy_nonnegative
#check @DegreeSix.Blocks.transfer_window_energy
#check @DegreeSix.Blocks.transfer_window_energy_drop
#check @DegreeSix.Blocks.moves_window_energy_le
#check @DegreeSix.Blocks.degree_window_gap_bound
#check @DegreeSix.Blocks.degree_window_coordinate_square
#check @DegreeSix.Blocks.window_energy_window_bound
#check @DegreeSix.Tensor.smooth_tensor_nil
#check @DegreeSix.Tensor.smooth_tensor_append
#check @DegreeSix.Tensor.smooth_tensor_snoc
#check @DegreeSix.Tensor.smoothing_history_moves
#check @DegreeSix.Tensor.smoothing_history_append_transfer
#check @DegreeSix.Tensor.moves_smoothing_history
#check @DegreeSix.Tensor.smoothing_history_length_energy
#check @DegreeSix.Tensor.smoothing_history_letters_window
#check @DegreeSix.Tensor.smoothing_history_length_window
#check @DegreeSix.Tensor.exists_bounded_balanced_smoothing
#check @DegreeSix.Tensor.smoothing_step_weight
#check @DegreeSix.Tensor.smoothing_step_norm_le
#check @DegreeSix.Tensor.smoothing_step_margins
#check @DegreeSix.Tensor.smoothing_step_feasible
#check @DegreeSix.Tensor.smoothing_history_realizes
#check @DegreeSix.Tensor.exists_bounded_two_level_smoothing
#check @DegreeSix.Tensor.boundedSmoothingStepFinite
#check @DegreeSix.Tensor.bounded_smoothing_words_finite
#check @DegreeSix.Tensor.smoothing_history_mem_words
#check @DegreeSix.Tensor.finite_smoothing_operators_finite
#check @DegreeSix.Tensor.smoothing_history_operator_mem
#check @DegreeSix.Tensor.degree_window_of_square_bound
#check @DegreeSix.Tensor.near_integer_finite_smoothing
#check @DegreeSix.Tensor.cubic_mix_defect
#check @DegreeSix.Tensor.cubic_mix_le
#check @DegreeSix.Tensor.cubic_mix_defect_lower
#check @DegreeSix.Tensor.swap_relabel_involution
#check @DegreeSix.Tensor.evaluate_swapped
#check @DegreeSix.Tensor.evaluate_mix
#check @DegreeSix.Tensor.smoothing_profile_product
#check @DegreeSix.Tensor.evaluate_smoothing_step
#check @DegreeSix.Tensor.evaluate_smoothing_word
#check @DegreeSix.Tensor.smoothing_profile_step_nonnegative
#check @DegreeSix.Tensor.smoothing_profile_step_cubes_le
#check @DegreeSix.Tensor.smoothing_profile_contraction
#check @DegreeSix.Tensor.smoothing_unit_profile_subunit
#check @DegreeSix.Tensor.smoothing_step_matrix_nonnegative
#check @DegreeSix.Tensor.smoothing_step_matrix_rows
#check @DegreeSix.Tensor.smoothing_step_matrix_columns
#check @DegreeSix.Tensor.smoothing_step_matrix_action
#check @DegreeSix.Tensor.smoothing_matrices_bistochastic
#check @DegreeSix.Tensor.smoothing_matrices_action
#check @DegreeSix.Tensor.finite_smoothing_matrices_finite
#check @DegreeSix.Tensor.smoothing_history_matrices_mem
#check @DegreeSix.Tensor.finite_smoothing_matrix_positive_floor
#check @DegreeSix.Tensor.weighted_mean_lower
#check @DegreeSix.Tensor.weighted_variance_identity
#check @DegreeSix.Tensor.weighted_cubic_defect
#check @DegreeSix.Tensor.weighted_cubic_defect_lower
#check @DegreeSix.Tensor.pairwise_variance_identity
#check @DegreeSix.Tensor.weighted_cubic_pair_defect_lower
#check @DegreeSix.Tensor.matrix_profile_smoothing
#check @DegreeSix.Tensor.stochastic_cubic_total_defect
#check @DegreeSix.Tensor.stochastic_cubic_pair_defect_lower
#check @DegreeSix.Tensor.stochastic_cubic_positive_floor_defect
#check @DegreeSix.Tensor.balanced_scalar_evaluate_lower
#check @DegreeSix.Tensor.smoothing_scalar_test
#check @DegreeSix.Tensor.smoothing_scalar_test_matrix

#print axioms DegreeSix.Blocks.window_energy_nonnegative
#print axioms DegreeSix.Blocks.transfer_window_energy
#print axioms DegreeSix.Blocks.transfer_window_energy_drop
#print axioms DegreeSix.Blocks.moves_window_energy_le
#print axioms DegreeSix.Blocks.degree_window_gap_bound
#print axioms DegreeSix.Blocks.degree_window_coordinate_square
#print axioms DegreeSix.Blocks.window_energy_window_bound
#print axioms DegreeSix.Tensor.smooth_tensor_nil
#print axioms DegreeSix.Tensor.smooth_tensor_append
#print axioms DegreeSix.Tensor.smooth_tensor_snoc
#print axioms DegreeSix.Tensor.smoothing_history_moves
#print axioms DegreeSix.Tensor.smoothing_history_append_transfer
#print axioms DegreeSix.Tensor.moves_smoothing_history
#print axioms DegreeSix.Tensor.smoothing_history_length_energy
#print axioms DegreeSix.Tensor.smoothing_history_letters_window
#print axioms DegreeSix.Tensor.smoothing_history_length_window
#print axioms DegreeSix.Tensor.exists_bounded_balanced_smoothing
#print axioms DegreeSix.Tensor.smoothing_step_weight
#print axioms DegreeSix.Tensor.smoothing_step_norm_le
#print axioms DegreeSix.Tensor.smoothing_step_margins
#print axioms DegreeSix.Tensor.smoothing_step_feasible
#print axioms DegreeSix.Tensor.smoothing_history_realizes
#print axioms DegreeSix.Tensor.exists_bounded_two_level_smoothing
#print axioms DegreeSix.Tensor.boundedSmoothingStepFinite
#print axioms DegreeSix.Tensor.bounded_smoothing_words_finite
#print axioms DegreeSix.Tensor.smoothing_history_mem_words
#print axioms DegreeSix.Tensor.finite_smoothing_operators_finite
#print axioms DegreeSix.Tensor.smoothing_history_operator_mem
#print axioms DegreeSix.Tensor.degree_window_of_square_bound
#print axioms DegreeSix.Tensor.near_integer_finite_smoothing
#print axioms DegreeSix.Tensor.cubic_mix_defect
#print axioms DegreeSix.Tensor.cubic_mix_le
#print axioms DegreeSix.Tensor.cubic_mix_defect_lower
#print axioms DegreeSix.Tensor.swap_relabel_involution
#print axioms DegreeSix.Tensor.evaluate_swapped
#print axioms DegreeSix.Tensor.evaluate_mix
#print axioms DegreeSix.Tensor.smoothing_profile_product
#print axioms DegreeSix.Tensor.evaluate_smoothing_step
#print axioms DegreeSix.Tensor.evaluate_smoothing_word
#print axioms DegreeSix.Tensor.smoothing_profile_step_nonnegative
#print axioms DegreeSix.Tensor.smoothing_profile_step_cubes_le
#print axioms DegreeSix.Tensor.smoothing_profile_contraction
#print axioms DegreeSix.Tensor.smoothing_unit_profile_subunit
#print axioms DegreeSix.Tensor.smoothing_step_matrix_nonnegative
#print axioms DegreeSix.Tensor.smoothing_step_matrix_rows
#print axioms DegreeSix.Tensor.smoothing_step_matrix_columns
#print axioms DegreeSix.Tensor.smoothing_step_matrix_action
#print axioms DegreeSix.Tensor.smoothing_matrices_bistochastic
#print axioms DegreeSix.Tensor.smoothing_matrices_action
#print axioms DegreeSix.Tensor.finite_smoothing_matrices_finite
#print axioms DegreeSix.Tensor.smoothing_history_matrices_mem
#print axioms DegreeSix.Tensor.finite_smoothing_matrix_positive_floor
#print axioms DegreeSix.Tensor.weighted_mean_lower
#print axioms DegreeSix.Tensor.weighted_variance_identity
#print axioms DegreeSix.Tensor.weighted_cubic_defect
#print axioms DegreeSix.Tensor.weighted_cubic_defect_lower
#print axioms DegreeSix.Tensor.pairwise_variance_identity
#print axioms DegreeSix.Tensor.weighted_cubic_pair_defect_lower
#print axioms DegreeSix.Tensor.matrix_profile_smoothing
#print axioms DegreeSix.Tensor.stochastic_cubic_total_defect
#print axioms DegreeSix.Tensor.stochastic_cubic_pair_defect_lower
#print axioms DegreeSix.Tensor.stochastic_cubic_positive_floor_defect
#print axioms DegreeSix.Tensor.balanced_scalar_evaluate_lower
#print axioms DegreeSix.Tensor.smoothing_scalar_test
#print axioms DegreeSix.Tensor.smoothing_scalar_test_matrix
