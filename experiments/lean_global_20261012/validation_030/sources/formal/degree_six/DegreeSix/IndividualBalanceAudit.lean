import DegreeSix.FiniteFirstLayerProfiles

set_option autoImplicit false

#check @DegreeSix.Tensor.weighted_square_nonnegative
#check @DegreeSix.Tensor.weighted_square_scaled
#check @DegreeSix.Tensor.weighted_cube_expansion
#check @DegreeSix.Tensor.scaled_weighted_square_quarter
#check @DegreeSix.Tensor.weighted_cube_upper
#check @DegreeSix.Tensor.polynomial_half_gain
#check @DegreeSix.Tensor.perturb_mode_cell
#check @DegreeSix.Tensor.evaluate_perturb_mode
#check @DegreeSix.Tensor.perturb_mode_cube_mass
#check @DegreeSix.Tensor.perturb_mode_cube_product
#check @DegreeSix.Tensor.mode_residual_identity
#check @DegreeSix.Tensor.mode_residual_mean_zero
#check @DegreeSix.Tensor.evaluate_residual_perturbation
#check @DegreeSix.Tensor.norm_mode_residual_gain
#check @DegreeSix.Tensor.mode_residual_abs_bound
#check @DegreeSix.Tensor.near_mode_residual_square
#check @DegreeSix.Tensor.first_type_margin_bounds
#check @DegreeSix.Tensor.two_level_cell_product
#check @DegreeSix.Tensor.central_type_cell_weight
#check @DegreeSix.Tensor.central_type_weighted_margin
#check @DegreeSix.Tensor.central_type_evaluation
#check @DegreeSix.Tensor.two_level_profile_positive
#check @DegreeSix.Tensor.two_level_profile_cube_lower
#check @DegreeSix.Tensor.central_type_residual_formula
#check @DegreeSix.Tensor.scalar_parameter_half_bound
#check @DegreeSix.Tensor.relaxed_minimum_three_quarter_upper
#check @DegreeSix.Tensor.half_level_low_degree_upper
#check @DegreeSix.Tensor.half_level_high_degree_lower
#check @DegreeSix.Tensor.integer_degree_residual_gap
#check @DegreeSix.Tensor.near_central_type_residual_square
#check @DegreeSix.Tensor.central_integer_individual_balance
#check @DegreeSix.Tensor.uniform_individual_balance_threshold
#check @DegreeSix.Tensor.near_integer_balanced_central_groups
#check @DegreeSix.Tensor.integer_minimizer_balanced_central_groups
#check @DegreeSix.Tensor.canonical_high_type_counts
#check @DegreeSix.Tensor.exists_canonical_group_permutations
#check @DegreeSix.Tensor.cast_permute_integer
#check @DegreeSix.Tensor.natural_margin_permute_integer
#check @DegreeSix.Tensor.integer_domain_permute
#check @DegreeSix.Tensor.integer_norm_permute
#check @DegreeSix.Tensor.central_type_permute
#check @DegreeSix.Tensor.near_integer_canonical_central_balance
#check @DegreeSix.Tensor.integer_minimizer_canonical_central_balance
#check @DegreeSix.Tensor.split_central_nonnegative
#check @DegreeSix.Tensor.split_central_supported
#check @DegreeSix.Tensor.merged_split_central
#check @DegreeSix.Tensor.split_central_total_margins
#check @DegreeSix.Tensor.split_central_margin_cast
#check @DegreeSix.Tensor.canonical_type_high_moment
#check @DegreeSix.Tensor.canonical_stationary_residual
#check @DegreeSix.Tensor.scaled_residual_controls_first_layer
#check @DegreeSix.Tensor.central_balanced_first_layer_bound
#check @DegreeSix.Tensor.near_integer_bounded_first_layer_profiles
#check @DegreeSix.Tensor.scaled_first_layer_profile_cast
#check @DegreeSix.Tensor.bounded_first_layer_integer_family_finite
#check @DegreeSix.Tensor.first_layer_profile_family_finite
#check @DegreeSix.Tensor.first_layer_profile_family_mem
#check @DegreeSix.Tensor.all_near_integer_finite_first_layer_profiles
#check @DegreeSix.Tensor.all_integer_minimizers_finite_first_layer_profiles

#print axioms DegreeSix.Tensor.weighted_square_nonnegative
#print axioms DegreeSix.Tensor.weighted_square_scaled
#print axioms DegreeSix.Tensor.weighted_cube_expansion
#print axioms DegreeSix.Tensor.scaled_weighted_square_quarter
#print axioms DegreeSix.Tensor.weighted_cube_upper
#print axioms DegreeSix.Tensor.polynomial_half_gain
#print axioms DegreeSix.Tensor.perturb_mode_cell
#print axioms DegreeSix.Tensor.evaluate_perturb_mode
#print axioms DegreeSix.Tensor.perturb_mode_cube_mass
#print axioms DegreeSix.Tensor.perturb_mode_cube_product
#print axioms DegreeSix.Tensor.mode_residual_identity
#print axioms DegreeSix.Tensor.mode_residual_mean_zero
#print axioms DegreeSix.Tensor.evaluate_residual_perturbation
#print axioms DegreeSix.Tensor.norm_mode_residual_gain
#print axioms DegreeSix.Tensor.mode_residual_abs_bound
#print axioms DegreeSix.Tensor.near_mode_residual_square
#print axioms DegreeSix.Tensor.first_type_margin_bounds
#print axioms DegreeSix.Tensor.two_level_cell_product
#print axioms DegreeSix.Tensor.central_type_cell_weight
#print axioms DegreeSix.Tensor.central_type_weighted_margin
#print axioms DegreeSix.Tensor.central_type_evaluation
#print axioms DegreeSix.Tensor.two_level_profile_positive
#print axioms DegreeSix.Tensor.two_level_profile_cube_lower
#print axioms DegreeSix.Tensor.central_type_residual_formula
#print axioms DegreeSix.Tensor.scalar_parameter_half_bound
#print axioms DegreeSix.Tensor.relaxed_minimum_three_quarter_upper
#print axioms DegreeSix.Tensor.half_level_low_degree_upper
#print axioms DegreeSix.Tensor.half_level_high_degree_lower
#print axioms DegreeSix.Tensor.integer_degree_residual_gap
#print axioms DegreeSix.Tensor.near_central_type_residual_square
#print axioms DegreeSix.Tensor.central_integer_individual_balance
#print axioms DegreeSix.Tensor.uniform_individual_balance_threshold
#print axioms DegreeSix.Tensor.near_integer_balanced_central_groups
#print axioms DegreeSix.Tensor.integer_minimizer_balanced_central_groups
#print axioms DegreeSix.Tensor.canonical_high_type_counts
#print axioms DegreeSix.Tensor.exists_canonical_group_permutations
#print axioms DegreeSix.Tensor.cast_permute_integer
#print axioms DegreeSix.Tensor.natural_margin_permute_integer
#print axioms DegreeSix.Tensor.integer_domain_permute
#print axioms DegreeSix.Tensor.integer_norm_permute
#print axioms DegreeSix.Tensor.central_type_permute
#print axioms DegreeSix.Tensor.near_integer_canonical_central_balance
#print axioms DegreeSix.Tensor.integer_minimizer_canonical_central_balance
#print axioms DegreeSix.Tensor.split_central_nonnegative
#print axioms DegreeSix.Tensor.split_central_supported
#print axioms DegreeSix.Tensor.merged_split_central
#print axioms DegreeSix.Tensor.split_central_total_margins
#print axioms DegreeSix.Tensor.split_central_margin_cast
#print axioms DegreeSix.Tensor.canonical_type_high_moment
#print axioms DegreeSix.Tensor.canonical_stationary_residual
#print axioms DegreeSix.Tensor.scaled_residual_controls_first_layer
#print axioms DegreeSix.Tensor.central_balanced_first_layer_bound
#print axioms DegreeSix.Tensor.near_integer_bounded_first_layer_profiles
#print axioms DegreeSix.Tensor.scaled_first_layer_profile_cast
#print axioms DegreeSix.Tensor.bounded_first_layer_integer_family_finite
#print axioms DegreeSix.Tensor.first_layer_profile_family_finite
#print axioms DegreeSix.Tensor.first_layer_profile_family_mem
#print axioms DegreeSix.Tensor.all_near_integer_finite_first_layer_profiles
#print axioms DegreeSix.Tensor.all_integer_minimizers_finite_first_layer_profiles
