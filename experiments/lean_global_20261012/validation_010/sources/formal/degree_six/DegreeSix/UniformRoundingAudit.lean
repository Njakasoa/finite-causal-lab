import DegreeSix.UniformRoundedTensor

set_option autoImplicit false

#check @DegreeSix.FiniteAssignment.split_high_sum
#check @DegreeSix.FiniteAssignment.split_high_bounds
#check @DegreeSix.FiniteAssignment.exists_mixed_binary_schedule
#check @DegreeSix.FiniteAssignment.exists_mixed_typed_schedule
#check @DegreeSix.Coupling.variable_schedule_margin
#check @DegreeSix.Coupling.variable_schedule_total_margin
#check @DegreeSix.Coupling.variable_schedule_central
#check @DegreeSix.Coupling.natural_fiber_count_sum
#check @DegreeSix.Coupling.variable_schedule_mass
#check @DegreeSix.Coupling.plan_cell_le_merged_mass
#check @DegreeSix.Tensor.rounding_residue_bounds
#check @DegreeSix.Tensor.rounding_degree_bounds
#check @DegreeSix.Tensor.rounding_deficit_identities
#check @DegreeSix.Tensor.rounding_floor_mass_identity
#check @DegreeSix.Tensor.rounding_floor_positive
#check @DegreeSix.Tensor.uniform_natural_degree_sum
#check @DegreeSix.Tensor.uniform_natural_high_sum
#check @DegreeSix.Tensor.floor_cast_tensor
#check @DegreeSix.Tensor.uniform_layer_value
#check @DegreeSix.Tensor.floor_weights_scalar
#check @DegreeSix.Tensor.floor_layer_margin
#check @DegreeSix.Tensor.floor_total_margin
#check @DegreeSix.Tensor.floor_mass
#check @DegreeSix.Tensor.floor_weights_nonnegative
#check @DegreeSix.Tensor.floor_weights_supported
#check @DegreeSix.Tensor.floor_below_reference
#check @DegreeSix.Tensor.floor_central_lower
#check @DegreeSix.Tensor.exists_uniform_residual_repair
#check @DegreeSix.Tensor.merged_nonnegative
#check @DegreeSix.Tensor.weights_margin_nonnegative
#check @DegreeSix.Tensor.weights_cell_le_mass
#check @DegreeSix.Tensor.weights_margin_le_mass
#check @DegreeSix.Tensor.reference_remainder_nonnegative
#check @DegreeSix.Tensor.reference_remainder_mass
#check @DegreeSix.Tensor.reference_remainder_bounds
#check @DegreeSix.Tensor.rounded_cast_tensor
#check @DegreeSix.Tensor.rounded_layers_integral
#check @DegreeSix.Tensor.rounded_layers_nonnegative
#check @DegreeSix.Tensor.rounded_layers_supported
#check @DegreeSix.Tensor.floor_deficit_total
#check @DegreeSix.Tensor.rounded_total_margin
#check @DegreeSix.Tensor.rounded_mem_integer_domain
#check @DegreeSix.Tensor.rounded_central_lower
#check @DegreeSix.Tensor.rounded_cell_error
#check @DegreeSix.Tensor.rounded_degree_error
#check @DegreeSix.Tensor.exists_uniform_rounded_tensor

#print axioms DegreeSix.FiniteAssignment.split_high_sum
#print axioms DegreeSix.FiniteAssignment.split_high_bounds
#print axioms DegreeSix.FiniteAssignment.exists_mixed_binary_schedule
#print axioms DegreeSix.FiniteAssignment.exists_mixed_typed_schedule
#print axioms DegreeSix.Coupling.variable_schedule_margin
#print axioms DegreeSix.Coupling.variable_schedule_total_margin
#print axioms DegreeSix.Coupling.variable_schedule_central
#print axioms DegreeSix.Coupling.natural_fiber_count_sum
#print axioms DegreeSix.Coupling.variable_schedule_mass
#print axioms DegreeSix.Coupling.plan_cell_le_merged_mass
#print axioms DegreeSix.Tensor.rounding_residue_bounds
#print axioms DegreeSix.Tensor.rounding_degree_bounds
#print axioms DegreeSix.Tensor.rounding_deficit_identities
#print axioms DegreeSix.Tensor.rounding_floor_mass_identity
#print axioms DegreeSix.Tensor.rounding_floor_positive
#print axioms DegreeSix.Tensor.uniform_natural_degree_sum
#print axioms DegreeSix.Tensor.uniform_natural_high_sum
#print axioms DegreeSix.Tensor.floor_cast_tensor
#print axioms DegreeSix.Tensor.uniform_layer_value
#print axioms DegreeSix.Tensor.floor_weights_scalar
#print axioms DegreeSix.Tensor.floor_layer_margin
#print axioms DegreeSix.Tensor.floor_total_margin
#print axioms DegreeSix.Tensor.floor_mass
#print axioms DegreeSix.Tensor.floor_weights_nonnegative
#print axioms DegreeSix.Tensor.floor_weights_supported
#print axioms DegreeSix.Tensor.floor_below_reference
#print axioms DegreeSix.Tensor.floor_central_lower
#print axioms DegreeSix.Tensor.exists_uniform_residual_repair
#print axioms DegreeSix.Tensor.merged_nonnegative
#print axioms DegreeSix.Tensor.weights_margin_nonnegative
#print axioms DegreeSix.Tensor.weights_cell_le_mass
#print axioms DegreeSix.Tensor.weights_margin_le_mass
#print axioms DegreeSix.Tensor.reference_remainder_nonnegative
#print axioms DegreeSix.Tensor.reference_remainder_mass
#print axioms DegreeSix.Tensor.reference_remainder_bounds
#print axioms DegreeSix.Tensor.rounded_cast_tensor
#print axioms DegreeSix.Tensor.rounded_layers_integral
#print axioms DegreeSix.Tensor.rounded_layers_nonnegative
#print axioms DegreeSix.Tensor.rounded_layers_supported
#print axioms DegreeSix.Tensor.floor_deficit_total
#print axioms DegreeSix.Tensor.rounded_total_margin
#print axioms DegreeSix.Tensor.rounded_mem_integer_domain
#print axioms DegreeSix.Tensor.rounded_central_lower
#print axioms DegreeSix.Tensor.rounded_cell_error
#print axioms DegreeSix.Tensor.rounded_degree_error
#print axioms DegreeSix.Tensor.exists_uniform_rounded_tensor
