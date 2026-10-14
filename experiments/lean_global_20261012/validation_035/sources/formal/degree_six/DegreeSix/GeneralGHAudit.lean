import DegreeSix.GeneralTensorGHRoot
import DegreeSix.GeneralTensorRelaxedDomain
import DegreeSix.GeneralTensorGHMasses
import DegreeSix.GeneralTensorMarginBalancing
import DegreeSix.GeneralTensorScalarLower
import DegreeSix.GeneralTensorGHFiniteMasses
import DegreeSix.GeneralTensorGHMinimum
import DegreeSix.GeneralTensorGHScalarMaximum

set_option autoImplicit false

#check @DegreeSix.GeneralTensor.gh_root_exists_gt_one
#print axioms DegreeSix.GeneralTensor.gh_root_exists_gt_one
#check @DegreeSix.GeneralTensor.gh_root_unique_positive
#print axioms DegreeSix.GeneralTensor.gh_root_unique_positive
#check @DegreeSix.GeneralTensor.mass_continuous
#print axioms DegreeSix.GeneralTensor.mass_continuous
#check @DegreeSix.GeneralTensor.margin_continuous
#print axioms DegreeSix.GeneralTensor.margin_continuous
#check @DegreeSix.GeneralTensor.margin_bounds
#print axioms DegreeSix.GeneralTensor.margin_bounds
#check @DegreeSix.GeneralTensor.sum_margins
#print axioms DegreeSix.GeneralTensor.sum_margins
#check @DegreeSix.GeneralTensor.integer_to_real_mass
#print axioms DegreeSix.GeneralTensor.integer_to_real_mass
#check @DegreeSix.GeneralTensor.integer_to_real_margin
#print axioms DegreeSix.GeneralTensor.integer_to_real_margin
#check @DegreeSix.GeneralTensor.natural_margin_le
#print axioms DegreeSix.GeneralTensor.natural_margin_le
#check @DegreeSix.GeneralTensor.spike_tensor_mem
#print axioms DegreeSix.GeneralTensor.spike_tensor_mem
#check @DegreeSix.GeneralTensor.cast_integer_mem_relaxed
#print axioms DegreeSix.GeneralTensor.cast_integer_mem_relaxed
#check @DegreeSix.GeneralTensor.relaxed_domain_nonempty
#print axioms DegreeSix.GeneralTensor.relaxed_domain_nonempty
#check @DegreeSix.GeneralTensor.relaxed_iff_integer_margins
#print axioms DegreeSix.GeneralTensor.relaxed_iff_integer_margins
#check @DegreeSix.GeneralTensor.relaxed_domain_closed
#print axioms DegreeSix.GeneralTensor.relaxed_domain_closed
#check @DegreeSix.GeneralTensor.relaxed_domain_compact
#print axioms DegreeSix.GeneralTensor.relaxed_domain_compact
#check @DegreeSix.GeneralTensor.unit_cell_bounds
#print axioms DegreeSix.GeneralTensor.unit_cell_bounds
#check @DegreeSix.GeneralTensor.evaluate_difference_bound
#print axioms DegreeSix.GeneralTensor.evaluate_difference_bound
#check @DegreeSix.GeneralTensor.norm_difference_le
#print axioms DegreeSix.GeneralTensor.norm_difference_le
#check @DegreeSix.GeneralTensor.coefficient_distance_comm
#print axioms DegreeSix.GeneralTensor.coefficient_distance_comm
#check @DegreeSix.GeneralTensor.norm_difference_abs
#print axioms DegreeSix.GeneralTensor.norm_difference_abs
#check @DegreeSix.GeneralTensor.coefficient_distance_continuous
#print axioms DegreeSix.GeneralTensor.coefficient_distance_continuous
#check @DegreeSix.GeneralTensor.coefficient_distance_self
#print axioms DegreeSix.GeneralTensor.coefficient_distance_self
#check @DegreeSix.GeneralTensor.norm_continuous
#print axioms DegreeSix.GeneralTensor.norm_continuous
#check @DegreeSix.GeneralTensor.relaxed_minimum_attained
#print axioms DegreeSix.GeneralTensor.relaxed_minimum_attained
#check @DegreeSix.GeneralTensor.relaxed_minimum_le
#print axioms DegreeSix.GeneralTensor.relaxed_minimum_le
#check @DegreeSix.GeneralTensor.finite_layer_masses_positive
#print axioms DegreeSix.GeneralTensor.finite_layer_masses_positive
#check @DegreeSix.GeneralTensor.finite_layer_masses_positive_natural
#print axioms DegreeSix.GeneralTensor.finite_layer_masses_positive_natural
#check @DegreeSix.GeneralTensor.finite_ig_gh_stationarity_one
#print axioms DegreeSix.GeneralTensor.finite_ig_gh_stationarity_one
#check @DegreeSix.GeneralTensor.finite_ig_gh_root
#print axioms DegreeSix.GeneralTensor.finite_ig_gh_root
#check @DegreeSix.GeneralTensor.exists_high_partition
#print axioms DegreeSix.GeneralTensor.exists_high_partition
#check @DegreeSix.GeneralTensor.margin_eq_two_layer_margins
#print axioms DegreeSix.GeneralTensor.margin_eq_two_layer_margins
#check @DegreeSix.GeneralTensor.finite_ig_total_margin_formulas
#print axioms DegreeSix.GeneralTensor.finite_ig_total_margin_formulas
#check @DegreeSix.GeneralTensor.finite_ig_gh_cp_reference
#print axioms DegreeSix.GeneralTensor.finite_ig_gh_cp_reference
#check @DegreeSix.GeneralTensor.exists_natural_margin_table
#print axioms DegreeSix.GeneralTensor.exists_natural_margin_table
#check @DegreeSix.GeneralTensor.unit_domain_relabel
#print axioms DegreeSix.GeneralTensor.unit_domain_relabel
#check @DegreeSix.GeneralTensor.evaluate_permute
#print axioms DegreeSix.GeneralTensor.evaluate_permute
#check @DegreeSix.GeneralTensor.norm_permute
#print axioms DegreeSix.GeneralTensor.norm_permute
#check @DegreeSix.GeneralTensor.mass_permute
#print axioms DegreeSix.GeneralTensor.mass_permute
#check @DegreeSix.GeneralTensor.margin_permute
#print axioms DegreeSix.GeneralTensor.margin_permute
#check @DegreeSix.GeneralTensor.mix_tensor_nonnegative
#print axioms DegreeSix.GeneralTensor.mix_tensor_nonnegative
#check @DegreeSix.GeneralTensor.mass_mix
#print axioms DegreeSix.GeneralTensor.mass_mix
#check @DegreeSix.GeneralTensor.margin_mix
#print axioms DegreeSix.GeneralTensor.margin_mix
#check @DegreeSix.GeneralTensor.evaluate_mix
#print axioms DegreeSix.GeneralTensor.evaluate_mix
#check @DegreeSix.GeneralTensor.norm_mix_le
#print axioms DegreeSix.GeneralTensor.norm_mix_le
#check @DegreeSix.GeneralTensor.norm_permute_mix_le
#print axioms DegreeSix.GeneralTensor.norm_permute_mix_le
#check @DegreeSix.GeneralTensor.margin_transfer_mix
#print axioms DegreeSix.GeneralTensor.margin_transfer_mix
#check @DegreeSix.GeneralTensor.margin_certificate_transfer
#print axioms DegreeSix.GeneralTensor.margin_certificate_transfer
#check @DegreeSix.GeneralTensor.margin_certificate_moves
#print axioms DegreeSix.GeneralTensor.margin_certificate_moves
#check @DegreeSix.GeneralTensor.has_margins_sum
#print axioms DegreeSix.GeneralTensor.has_margins_sum
#check @DegreeSix.GeneralTensor.exists_balanced_tensor
#print axioms DegreeSix.GeneralTensor.exists_balanced_tensor
#check @DegreeSix.GeneralTensor.balanced_degrees_levels
#print axioms DegreeSix.GeneralTensor.balanced_degrees_levels
#check @DegreeSix.GeneralTensor.balanced_degrees_high_count
#print axioms DegreeSix.GeneralTensor.balanced_degrees_high_count
#check @DegreeSix.GeneralTensor.balanced_degree_eq
#print axioms DegreeSix.GeneralTensor.balanced_degree_eq
#check @DegreeSix.GeneralTensor.balanced_degree_high_sum
#print axioms DegreeSix.GeneralTensor.balanced_degree_high_sum
#check @DegreeSix.GeneralTensor.exists_two_level_tensor
#print axioms DegreeSix.GeneralTensor.exists_two_level_tensor
#check @DegreeSix.GeneralTensor.balanced_relaxed_minimum_attained
#print axioms DegreeSix.GeneralTensor.balanced_relaxed_minimum_attained
#check @DegreeSix.GeneralTensor.power_backward_bound
#print axioms DegreeSix.GeneralTensor.power_backward_bound
#check @DegreeSix.GeneralTensor.power_chord_lower
#print axioms DegreeSix.GeneralTensor.power_chord_lower
#check @DegreeSix.GeneralTensor.exists_high_subset
#print axioms DegreeSix.GeneralTensor.exists_high_subset
#check @DegreeSix.GeneralTensor.row_scalar_mem
#print axioms DegreeSix.GeneralTensor.row_scalar_mem
#check @DegreeSix.GeneralTensor.row_scalar_denominator
#print axioms DegreeSix.GeneralTensor.row_scalar_denominator
#check @DegreeSix.GeneralTensor.row_scalar_product
#print axioms DegreeSix.GeneralTensor.row_scalar_product
#check @DegreeSix.GeneralTensor.row_scalar_test_le_norm
#print axioms DegreeSix.GeneralTensor.row_scalar_test_le_norm
#check @DegreeSix.GeneralTensor.row_high_moment
#print axioms DegreeSix.GeneralTensor.row_high_moment
#check @DegreeSix.GeneralTensor.weighted_chord_lower
#print axioms DegreeSix.GeneralTensor.weighted_chord_lower
#check @DegreeSix.GeneralTensor.integral_margins_scalar_lower
#print axioms DegreeSix.GeneralTensor.integral_margins_scalar_lower
#check @DegreeSix.GeneralTensor.finite_gh_n_pos
#print axioms DegreeSix.GeneralTensor.finite_gh_n_pos
#check @DegreeSix.GeneralTensor.finite_gh_H_lt_n
#print axioms DegreeSix.GeneralTensor.finite_gh_H_lt_n
#check @DegreeSix.GeneralTensor.finite_gh_k_lt
#print axioms DegreeSix.GeneralTensor.finite_gh_k_lt
#check @DegreeSix.GeneralTensor.finite_gh_b_lt_n
#print axioms DegreeSix.GeneralTensor.finite_gh_b_lt_n
#check @DegreeSix.GeneralTensor.finite_gh_a_pos
#print axioms DegreeSix.GeneralTensor.finite_gh_a_pos
#check @DegreeSix.GeneralTensor.finite_gh_mass_sum
#print axioms DegreeSix.GeneralTensor.finite_gh_mass_sum
#check @DegreeSix.GeneralTensor.finite_gh_high_incidence
#print axioms DegreeSix.GeneralTensor.finite_gh_high_incidence
#check @DegreeSix.GeneralTensor.finite_gh_stationarity_one
#print axioms DegreeSix.GeneralTensor.finite_gh_stationarity_one
#check @DegreeSix.GeneralTensor.finite_gh_root
#print axioms DegreeSix.GeneralTensor.finite_gh_root
#check @DegreeSix.GeneralTensor.finite_gh_total_margin_formulas
#print axioms DegreeSix.GeneralTensor.finite_gh_total_margin_formulas
#check @DegreeSix.GeneralTensor.finite_gh_cp_reference
#print axioms DegreeSix.GeneralTensor.finite_gh_cp_reference
#check @DegreeSix.GeneralTensor.two_level_margins_mem_relaxed
#print axioms DegreeSix.GeneralTensor.two_level_margins_mem_relaxed
#check @DegreeSix.GeneralTensor.finite_ig_gh_relaxed_reference
#print axioms DegreeSix.GeneralTensor.finite_ig_gh_relaxed_reference
#check @DegreeSix.GeneralTensor.finite_ig_gh_relaxed_minimum
#print axioms DegreeSix.GeneralTensor.finite_ig_gh_relaxed_minimum
#check @DegreeSix.GeneralTensor.finite_gh_relaxed_minimum
#print axioms DegreeSix.GeneralTensor.finite_gh_relaxed_minimum
#check @DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup
#print axioms DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup
#check @DegreeSix.GeneralTensor.gh_scalar_maximizer_stationary
#print axioms DegreeSix.GeneralTensor.gh_scalar_maximizer_stationary
#check @DegreeSix.GeneralTensor.gh_scalar_unique_maximizer
#print axioms DegreeSix.GeneralTensor.gh_scalar_unique_maximizer
#check @DegreeSix.GeneralTensor.finite_gh_unique_scalar_maximizer
#print axioms DegreeSix.GeneralTensor.finite_gh_unique_scalar_maximizer
