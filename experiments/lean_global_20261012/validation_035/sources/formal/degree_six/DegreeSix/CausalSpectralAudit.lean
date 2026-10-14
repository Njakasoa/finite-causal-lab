import DegreeSix.CausalD6SpectralLowerBound

set_option autoImplicit false

#check @DegreeSix.Causal.cubic_amgm_nonnegative
#check @DegreeSix.Causal.calendar_incidence_amgm
#check @DegreeSix.Causal.calendar_mode_weighted_sum_le_one
#check @DegreeSix.Causal.calendar_evaluate
#check @DegreeSix.Causal.calendar_spectral_bound
#check @DegreeSix.Tensor.other_mode_product_identity
#check @DegreeSix.Tensor.additive_variation_cell
#check @DegreeSix.Tensor.evaluate_additive_variation
#check @DegreeSix.Tensor.additive_variation_nonnegative
#check @DegreeSix.Tensor.additive_variation_cube_mass
#check @DegreeSix.Tensor.additive_variation_cube_product
#check @DegreeSix.Tensor.cubic_maximum_first_variation
#check @DegreeSix.Tensor.maximizer_mode_slope_le
#check @DegreeSix.Tensor.cell_basis_mem
#check @DegreeSix.Tensor.evaluate_cell_basis
#check @DegreeSix.Tensor.cell_le_norm
#check @DegreeSix.Tensor.norm_positive_of_cell
#check @DegreeSix.Tensor.unit_mode_positive_coordinate
#check @DegreeSix.Tensor.other_mode_product_nonnegative
#check @DegreeSix.Tensor.mode_slope_positive
#check @DegreeSix.Tensor.positive_tensor_maximizer_positive
#check @DegreeSix.Tensor.slope_weighted_margin
#check @DegreeSix.Tensor.slope_euler_identity
#check @DegreeSix.Tensor.positive_tensor_maximizer_stationarity
#check @DegreeSix.Tensor.positive_tensor_maximizer_weighted_margins
#check @DegreeSix.Tensor.positive_tensor_spectral_certificate
#check @DegreeSix.Causal.fill_probability_dominates
#check @DegreeSix.Causal.fill_probability_zero
#check @DegreeSix.Causal.block_representative_mem
#check @DegreeSix.Causal.completed_calendar_dominates
#check @DegreeSix.Causal.completed_calendar_supported
#check @DegreeSix.Causal.calendar_cell_coordinate
#check @DegreeSix.Causal.calendar_weighted_margin
#check @DegreeSix.Causal.calendar_weighted_margin_le
#check @DegreeSix.Causal.spectral_proposal_nonnegative
#check @DegreeSix.Causal.spectral_proposal_row_sum
#check @DegreeSix.Causal.spectral_proposal_product
#check @DegreeSix.Causal.positive_majorant_calendar
#check @DegreeSix.Causal.array_of_emissions_mem
#check @DegreeSix.Causal.emission_array_domain_closed
#check @DegreeSix.Causal.emission_array_domain_compact
#check @DegreeSix.Causal.calendar_emissions_compact_subsequence
#check @DegreeSix.Causal.calendar_supported_limit
#check @DegreeSix.Tensor.positive_regularization_positive
#check @DegreeSix.Tensor.positive_regularization_majorizes
#check @DegreeSix.Tensor.positive_regularization_tendsto
#check @DegreeSix.Tensor.positive_regularization_norm_tendsto
#check @DegreeSix.Causal.calendar_tensor_occupied_cell_positive
#check @DegreeSix.Causal.calendar_tensor_norm_positive
#check @DegreeSix.Causal.calendar_spectral_attainment
#check @DegreeSix.Causal.calendar_uniform_success_le_inverse_cube
#check @DegreeSix.Causal.calendar_spectral_upper_label
#check @DegreeSix.Causal.calendar_spectral_optimality
#check @DegreeSix.Causal.d6_integer_tensor_spectral_realization
#check @DegreeSix.Causal.d6_calendar_inverse_cube_le_minimum
#check @DegreeSix.Causal.d6_worst_case_spectral_lower_bound
#check @DegreeSix.Causal.d6_minimax_spectral_lower_bound

#print axioms DegreeSix.Causal.cubic_amgm_nonnegative
#print axioms DegreeSix.Causal.calendar_incidence_amgm
#print axioms DegreeSix.Causal.calendar_mode_weighted_sum_le_one
#print axioms DegreeSix.Causal.calendar_evaluate
#print axioms DegreeSix.Causal.calendar_spectral_bound
#print axioms DegreeSix.Tensor.other_mode_product_identity
#print axioms DegreeSix.Tensor.additive_variation_cell
#print axioms DegreeSix.Tensor.evaluate_additive_variation
#print axioms DegreeSix.Tensor.additive_variation_nonnegative
#print axioms DegreeSix.Tensor.additive_variation_cube_mass
#print axioms DegreeSix.Tensor.additive_variation_cube_product
#print axioms DegreeSix.Tensor.cubic_maximum_first_variation
#print axioms DegreeSix.Tensor.maximizer_mode_slope_le
#print axioms DegreeSix.Tensor.cell_basis_mem
#print axioms DegreeSix.Tensor.evaluate_cell_basis
#print axioms DegreeSix.Tensor.cell_le_norm
#print axioms DegreeSix.Tensor.norm_positive_of_cell
#print axioms DegreeSix.Tensor.unit_mode_positive_coordinate
#print axioms DegreeSix.Tensor.other_mode_product_nonnegative
#print axioms DegreeSix.Tensor.mode_slope_positive
#print axioms DegreeSix.Tensor.positive_tensor_maximizer_positive
#print axioms DegreeSix.Tensor.slope_weighted_margin
#print axioms DegreeSix.Tensor.slope_euler_identity
#print axioms DegreeSix.Tensor.positive_tensor_maximizer_stationarity
#print axioms DegreeSix.Tensor.positive_tensor_maximizer_weighted_margins
#print axioms DegreeSix.Tensor.positive_tensor_spectral_certificate
#print axioms DegreeSix.Causal.fill_probability_dominates
#print axioms DegreeSix.Causal.fill_probability_zero
#print axioms DegreeSix.Causal.block_representative_mem
#print axioms DegreeSix.Causal.completed_calendar_dominates
#print axioms DegreeSix.Causal.completed_calendar_supported
#print axioms DegreeSix.Causal.calendar_cell_coordinate
#print axioms DegreeSix.Causal.calendar_weighted_margin
#print axioms DegreeSix.Causal.calendar_weighted_margin_le
#print axioms DegreeSix.Causal.spectral_proposal_nonnegative
#print axioms DegreeSix.Causal.spectral_proposal_row_sum
#print axioms DegreeSix.Causal.spectral_proposal_product
#print axioms DegreeSix.Causal.positive_majorant_calendar
#print axioms DegreeSix.Causal.array_of_emissions_mem
#print axioms DegreeSix.Causal.emission_array_domain_closed
#print axioms DegreeSix.Causal.emission_array_domain_compact
#print axioms DegreeSix.Causal.calendar_emissions_compact_subsequence
#print axioms DegreeSix.Causal.calendar_supported_limit
#print axioms DegreeSix.Tensor.positive_regularization_positive
#print axioms DegreeSix.Tensor.positive_regularization_majorizes
#print axioms DegreeSix.Tensor.positive_regularization_tendsto
#print axioms DegreeSix.Tensor.positive_regularization_norm_tendsto
#print axioms DegreeSix.Causal.calendar_tensor_occupied_cell_positive
#print axioms DegreeSix.Causal.calendar_tensor_norm_positive
#print axioms DegreeSix.Causal.calendar_spectral_attainment
#print axioms DegreeSix.Causal.calendar_uniform_success_le_inverse_cube
#print axioms DegreeSix.Causal.calendar_spectral_upper_label
#print axioms DegreeSix.Causal.calendar_spectral_optimality
#print axioms DegreeSix.Causal.d6_integer_tensor_spectral_realization
#print axioms DegreeSix.Causal.d6_calendar_inverse_cube_le_minimum
#print axioms DegreeSix.Causal.d6_worst_case_spectral_lower_bound
#print axioms DegreeSix.Causal.d6_minimax_spectral_lower_bound
