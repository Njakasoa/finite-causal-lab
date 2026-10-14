import DegreeSix.NearIntegerCentrality

set_option autoImplicit false

#check @DegreeSix.Tensor.vector_cube_mass_nonnegative
#check @DegreeSix.Tensor.vector_cube_zero_coordinates
#check @DegreeSix.Tensor.vector_normalizer_positive_of_mass
#check @DegreeSix.Tensor.vector_normalizer_cube_of_mass
#check @DegreeSix.Tensor.normalize_profile_mem
#check @DegreeSix.Tensor.evaluate_profile_scale
#check @DegreeSix.Tensor.evaluate_normalize_profile
#check @DegreeSix.Tensor.evaluate_zero_mode
#check @DegreeSix.Tensor.evaluate_nonnegative
#check @DegreeSix.Tensor.profile_cube_product_nonnegative
#check @DegreeSix.Tensor.evaluate_cube_le_norm_product
#check @DegreeSix.Tensor.profile_cube_product_le_mode
#check @DegreeSix.Tensor.cube_normalizer_quarter_lower
#check @DegreeSix.Tensor.two_level_profile_quarter_lower
#check @DegreeSix.Tensor.scalar_parameter_slope_lower_forty
#check @DegreeSix.Tensor.scalar_two_level_gap_lower
#check @DegreeSix.Tensor.scalar_two_level_pair_gap_square
#check @DegreeSix.Tensor.near_value_cubic_difference_upper
#check @DegreeSix.Tensor.cubic_gap_loss_incompatible
#check @DegreeSix.Tensor.uniform_cubic_loss_threshold
#check @DegreeSix.Tensor.cross_level_loss_constant_positive
#check @DegreeSix.Tensor.matrix_profile_lower
#check @DegreeSix.Tensor.matrix_profile_cube_contraction
#check @DegreeSix.Tensor.matrix_unit_profile_subunit
#check @DegreeSix.Tensor.stochastic_two_level_loss
#check @DegreeSix.Tensor.matrix_test_norm_cube_loss
#check @DegreeSix.Tensor.no_cross_level_mixing_of_floor
#check @DegreeSix.Tensor.finite_family_no_cross_level_mixing
#check @DegreeSix.Tensor.smoothing_history_no_cross_level_mixing
#check @DegreeSix.Tensor.near_integer_no_cross_level_smoothing
#check @DegreeSix.Tensor.integer_minimizer_no_cross_level_smoothing
#check @DegreeSix.Tensor.smoothing_step_matrix_symmetric
#check @DegreeSix.Tensor.margin_smoothing_step_matrix
#check @DegreeSix.Tensor.margin_smoothing_word_matrix
#check @DegreeSix.Tensor.smoothing_history_degree_matrix
#check @DegreeSix.Tensor.pulled_high_binary
#check @DegreeSix.Tensor.pulled_high_support
#check @DegreeSix.Tensor.pulled_high_profile
#check @DegreeSix.Tensor.pulled_high_matrix_identity
#check @DegreeSix.Tensor.pulled_high_sum
#check @DegreeSix.Tensor.pulled_high_counts
#check @DegreeSix.Tensor.pulled_high_two_level_profile
#check @DegreeSix.Tensor.pulled_high_degree_moment
#check @DegreeSix.Tensor.smoothing_history_valid_gaps
#check @DegreeSix.Tensor.degree_high_degree_sum
#check @DegreeSix.Tensor.history_pulled_high_counts
#check @DegreeSix.Tensor.history_pulled_high_degree_sum
#check @DegreeSix.Tensor.history_pulled_level_degree_sums
#check @DegreeSix.Tensor.history_pulled_scalar_test
#check @DegreeSix.Tensor.near_integer_separated_groups
#check @DegreeSix.Tensor.layer_chord_gap_nonnegative
#check @DegreeSix.Tensor.layer_chord_gap_outer_lower
#check @DegreeSix.Tensor.layer_chord_sum_identity
#check @DegreeSix.Tensor.layer_gap_sum_identity
#check @DegreeSix.Tensor.noncentral_cell_numerator_gap
#check @DegreeSix.Tensor.outer_cell_loss_constant_positive
#check @DegreeSix.Tensor.noncentral_cell_norm_gap
#check @DegreeSix.Tensor.integer_central_support_of_moments
#check @DegreeSix.Tensor.uniform_outer_loss_threshold
#check @DegreeSix.Tensor.cell_high_moment_from_margins
#check @DegreeSix.Tensor.near_integer_central_groups
#check @DegreeSix.Tensor.integer_minimizer_central_groups

#print axioms DegreeSix.Tensor.vector_cube_mass_nonnegative
#print axioms DegreeSix.Tensor.vector_cube_zero_coordinates
#print axioms DegreeSix.Tensor.vector_normalizer_positive_of_mass
#print axioms DegreeSix.Tensor.vector_normalizer_cube_of_mass
#print axioms DegreeSix.Tensor.normalize_profile_mem
#print axioms DegreeSix.Tensor.evaluate_profile_scale
#print axioms DegreeSix.Tensor.evaluate_normalize_profile
#print axioms DegreeSix.Tensor.evaluate_zero_mode
#print axioms DegreeSix.Tensor.evaluate_nonnegative
#print axioms DegreeSix.Tensor.profile_cube_product_nonnegative
#print axioms DegreeSix.Tensor.evaluate_cube_le_norm_product
#print axioms DegreeSix.Tensor.profile_cube_product_le_mode
#print axioms DegreeSix.Tensor.cube_normalizer_quarter_lower
#print axioms DegreeSix.Tensor.two_level_profile_quarter_lower
#print axioms DegreeSix.Tensor.scalar_parameter_slope_lower_forty
#print axioms DegreeSix.Tensor.scalar_two_level_gap_lower
#print axioms DegreeSix.Tensor.scalar_two_level_pair_gap_square
#print axioms DegreeSix.Tensor.near_value_cubic_difference_upper
#print axioms DegreeSix.Tensor.cubic_gap_loss_incompatible
#print axioms DegreeSix.Tensor.uniform_cubic_loss_threshold
#print axioms DegreeSix.Tensor.cross_level_loss_constant_positive
#print axioms DegreeSix.Tensor.matrix_profile_lower
#print axioms DegreeSix.Tensor.matrix_profile_cube_contraction
#print axioms DegreeSix.Tensor.matrix_unit_profile_subunit
#print axioms DegreeSix.Tensor.stochastic_two_level_loss
#print axioms DegreeSix.Tensor.matrix_test_norm_cube_loss
#print axioms DegreeSix.Tensor.no_cross_level_mixing_of_floor
#print axioms DegreeSix.Tensor.finite_family_no_cross_level_mixing
#print axioms DegreeSix.Tensor.smoothing_history_no_cross_level_mixing
#print axioms DegreeSix.Tensor.near_integer_no_cross_level_smoothing
#print axioms DegreeSix.Tensor.integer_minimizer_no_cross_level_smoothing
#print axioms DegreeSix.Tensor.smoothing_step_matrix_symmetric
#print axioms DegreeSix.Tensor.margin_smoothing_step_matrix
#print axioms DegreeSix.Tensor.margin_smoothing_word_matrix
#print axioms DegreeSix.Tensor.smoothing_history_degree_matrix
#print axioms DegreeSix.Tensor.pulled_high_binary
#print axioms DegreeSix.Tensor.pulled_high_support
#print axioms DegreeSix.Tensor.pulled_high_profile
#print axioms DegreeSix.Tensor.pulled_high_matrix_identity
#print axioms DegreeSix.Tensor.pulled_high_sum
#print axioms DegreeSix.Tensor.pulled_high_counts
#print axioms DegreeSix.Tensor.pulled_high_two_level_profile
#print axioms DegreeSix.Tensor.pulled_high_degree_moment
#print axioms DegreeSix.Tensor.smoothing_history_valid_gaps
#print axioms DegreeSix.Tensor.degree_high_degree_sum
#print axioms DegreeSix.Tensor.history_pulled_high_counts
#print axioms DegreeSix.Tensor.history_pulled_high_degree_sum
#print axioms DegreeSix.Tensor.history_pulled_level_degree_sums
#print axioms DegreeSix.Tensor.history_pulled_scalar_test
#print axioms DegreeSix.Tensor.near_integer_separated_groups
#print axioms DegreeSix.Tensor.layer_chord_gap_nonnegative
#print axioms DegreeSix.Tensor.layer_chord_gap_outer_lower
#print axioms DegreeSix.Tensor.layer_chord_sum_identity
#print axioms DegreeSix.Tensor.layer_gap_sum_identity
#print axioms DegreeSix.Tensor.noncentral_cell_numerator_gap
#print axioms DegreeSix.Tensor.outer_cell_loss_constant_positive
#print axioms DegreeSix.Tensor.noncentral_cell_norm_gap
#print axioms DegreeSix.Tensor.integer_central_support_of_moments
#print axioms DegreeSix.Tensor.uniform_outer_loss_threshold
#print axioms DegreeSix.Tensor.cell_high_moment_from_margins
#print axioms DegreeSix.Tensor.near_integer_central_groups
#print axioms DegreeSix.Tensor.integer_minimizer_central_groups
