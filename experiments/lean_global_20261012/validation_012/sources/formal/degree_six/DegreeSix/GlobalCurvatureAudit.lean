import DegreeSix.TensorIntegerNormUpper

set_option autoImplicit false

#check @DegreeSix.Tensor.cube_difference_control
#check @DegreeSix.Tensor.quantitative_three_product
#check @DegreeSix.Tensor.high_indicator_binary
#check @DegreeSix.Tensor.high_indicator_low_zero
#check @DegreeSix.Tensor.high_indicator_high_six
#check @DegreeSix.Tensor.allowed_high_iff
#check @DegreeSix.Tensor.central_cell_iff
#check @DegreeSix.Tensor.binary_pair_completion
#check @DegreeSix.Tensor.edge_energy_nonnegative
#check @DegreeSix.Tensor.central_graph_energy_nonnegative
#check @DegreeSix.Tensor.edge_energy_le_graph
#check @DegreeSix.Tensor.pair01_le_graph
#check @DegreeSix.Tensor.pair12_le_graph
#check @DegreeSix.Tensor.pair20_le_graph
#check @DegreeSix.Tensor.cross_pair_le_graph
#check @DegreeSix.Tensor.any_pair_le_graph
#check @DegreeSix.Tensor.normalized_reference_mem
#check @DegreeSix.Tensor.normalized_reference_positive
#check @DegreeSix.Tensor.scalar_denominator_le_thirty_two
#check @DegreeSix.Tensor.normalized_reference_cube_lower
#check @DegreeSix.Tensor.reference_ratio_bounds
#check @DegreeSix.Tensor.scalar_parameter_small_bounds
#check @DegreeSix.Tensor.normalized_reference_product
#check @DegreeSix.Tensor.normalized_reference_product_lower
#check @DegreeSix.Tensor.weighted_variance_three
#check @DegreeSix.Tensor.centered_vertex_graph_bound
#check @DegreeSix.Tensor.centered_graph_coercivity
#check @DegreeSix.Tensor.squared_displacement_nonnegative
#check @DegreeSix.Tensor.ratio_displacement_identity
#check @DegreeSix.Tensor.unit_cube_sum
#check @DegreeSix.Tensor.reference_displacement_graph_bound
#check @DegreeSix.Tensor.amgm_defect_nonnegative
#check @DegreeSix.Tensor.amgm_defect_edge_bound
#check @DegreeSix.Tensor.weighted_defect_identity
#check @DegreeSix.Tensor.weighted_margin_total
#check @DegreeSix.Tensor.amgm_tangent_ratio_identity
#check @DegreeSix.Tensor.amgm_tangent_displacement_identity
#check @DegreeSix.Tensor.weighted_central_cell_lower
#check @DegreeSix.Tensor.weighted_global_defect_lower
#check @DegreeSix.Tensor.global_curvature_closed_domain
#check @DegreeSix.Tensor.global_curvature_manuscript_constant
#check @DegreeSix.Tensor.weighted_central_layers
#check @DegreeSix.Tensor.weighted_central_margin
#check @DegreeSix.Tensor.central_second_layer_mass
#check @DegreeSix.Tensor.evaluate_central_reference
#check @DegreeSix.Tensor.normalized_reference_cube
#check @DegreeSix.Tensor.stationary_central_margin
#check @DegreeSix.Tensor.stationary_central_coefficient
#check @DegreeSix.Tensor.central_tangent_exact
#check @DegreeSix.Tensor.central_residual_bound
#check @DegreeSix.Tensor.quadratic_envelope
#check @DegreeSix.Tensor.bounded_quadratic_envelope
#check @DegreeSix.Tensor.norm_le_curved_tangent
#check @DegreeSix.Tensor.merged_central_lower
#check @DegreeSix.Tensor.central_norm_gap_upper
#check @DegreeSix.Tensor.integer_gap_constant_value
#check @DegreeSix.Tensor.integer_norm_gap_upper

#print axioms DegreeSix.Tensor.cube_difference_control
#print axioms DegreeSix.Tensor.quantitative_three_product
#print axioms DegreeSix.Tensor.high_indicator_binary
#print axioms DegreeSix.Tensor.high_indicator_low_zero
#print axioms DegreeSix.Tensor.high_indicator_high_six
#print axioms DegreeSix.Tensor.allowed_high_iff
#print axioms DegreeSix.Tensor.central_cell_iff
#print axioms DegreeSix.Tensor.binary_pair_completion
#print axioms DegreeSix.Tensor.edge_energy_nonnegative
#print axioms DegreeSix.Tensor.central_graph_energy_nonnegative
#print axioms DegreeSix.Tensor.edge_energy_le_graph
#print axioms DegreeSix.Tensor.pair01_le_graph
#print axioms DegreeSix.Tensor.pair12_le_graph
#print axioms DegreeSix.Tensor.pair20_le_graph
#print axioms DegreeSix.Tensor.cross_pair_le_graph
#print axioms DegreeSix.Tensor.any_pair_le_graph
#print axioms DegreeSix.Tensor.normalized_reference_mem
#print axioms DegreeSix.Tensor.normalized_reference_positive
#print axioms DegreeSix.Tensor.scalar_denominator_le_thirty_two
#print axioms DegreeSix.Tensor.normalized_reference_cube_lower
#print axioms DegreeSix.Tensor.reference_ratio_bounds
#print axioms DegreeSix.Tensor.scalar_parameter_small_bounds
#print axioms DegreeSix.Tensor.normalized_reference_product
#print axioms DegreeSix.Tensor.normalized_reference_product_lower
#print axioms DegreeSix.Tensor.weighted_variance_three
#print axioms DegreeSix.Tensor.centered_vertex_graph_bound
#print axioms DegreeSix.Tensor.centered_graph_coercivity
#print axioms DegreeSix.Tensor.squared_displacement_nonnegative
#print axioms DegreeSix.Tensor.ratio_displacement_identity
#print axioms DegreeSix.Tensor.unit_cube_sum
#print axioms DegreeSix.Tensor.reference_displacement_graph_bound
#print axioms DegreeSix.Tensor.amgm_defect_nonnegative
#print axioms DegreeSix.Tensor.amgm_defect_edge_bound
#print axioms DegreeSix.Tensor.weighted_defect_identity
#print axioms DegreeSix.Tensor.weighted_margin_total
#print axioms DegreeSix.Tensor.amgm_tangent_ratio_identity
#print axioms DegreeSix.Tensor.amgm_tangent_displacement_identity
#print axioms DegreeSix.Tensor.weighted_central_cell_lower
#print axioms DegreeSix.Tensor.weighted_global_defect_lower
#print axioms DegreeSix.Tensor.global_curvature_closed_domain
#print axioms DegreeSix.Tensor.global_curvature_manuscript_constant
#print axioms DegreeSix.Tensor.weighted_central_layers
#print axioms DegreeSix.Tensor.weighted_central_margin
#print axioms DegreeSix.Tensor.central_second_layer_mass
#print axioms DegreeSix.Tensor.evaluate_central_reference
#print axioms DegreeSix.Tensor.normalized_reference_cube
#print axioms DegreeSix.Tensor.stationary_central_margin
#print axioms DegreeSix.Tensor.stationary_central_coefficient
#print axioms DegreeSix.Tensor.central_tangent_exact
#print axioms DegreeSix.Tensor.central_residual_bound
#print axioms DegreeSix.Tensor.quadratic_envelope
#print axioms DegreeSix.Tensor.bounded_quadratic_envelope
#print axioms DegreeSix.Tensor.norm_le_curved_tangent
#print axioms DegreeSix.Tensor.merged_central_lower
#print axioms DegreeSix.Tensor.central_norm_gap_upper
#print axioms DegreeSix.Tensor.integer_gap_constant_value
#print axioms DegreeSix.Tensor.integer_norm_gap_upper
