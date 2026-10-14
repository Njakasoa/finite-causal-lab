import DegreeSix.TensorScalarLower
import DegreeSix.TensorReferenceWeighted

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling Filter
open scoped Topology

/-- Exact identification of the actual integral-margin real relaxation with
    the scalar maximum, with existence and stationarity already proved. -/
theorem relaxed_minimum_eq_scalar (q : ℕ) (hq : 6≤q) :
    relaxedMinimum q=scalarReference q := by
  apply le_antisymm
  · have ht := scalar_parameter_spec q hq
    have hN := reference_norm_le_scalar (by exact_mod_cast hq)
      (by linarith [ht.1] : 0<scalarParameter q) ht.2.2
    exact (relaxed_minimum_le q (reference_tensor_mem_relaxed q hq)).trans hN
  · exact scalar_reference_le_relaxed q hq

theorem reference_norm_eq_scalar (q : ℕ) (hq : 6≤q) :
    norm (referenceTensor q)=scalarReference q := by
  apply le_antisymm
  · have ht := scalar_parameter_spec q hq
    exact reference_norm_le_scalar (by exact_mod_cast hq)
      (by linarith [ht.1] : 0<scalarParameter q) ht.2.2
  · rw [← relaxed_minimum_eq_scalar q hq]
    exact relaxed_minimum_le q (reference_tensor_mem_relaxed q hq)

theorem relaxed_minimum_eq_reference (q : ℕ) (hq : 6≤q) :
    relaxedMinimum q=norm (referenceTensor q) := by
  rw [relaxed_minimum_eq_scalar q hq,reference_norm_eq_scalar q hq]

theorem relaxed_minimum_is_scalar_maximum (q : ℕ) (hq : 6≤q) :
    IsGreatest (scalarQuotient q '' Set.Ioi (0 : ℝ)) (relaxedMinimum q) := by
  rw [relaxed_minimum_eq_scalar q hq]
  exact scalar_reference_is_greatest q hq

theorem scalar_quotient_at_one (q : ℝ) : scalarQuotient q 1=q+5/8 := by
  norm_num [scalarQuotient,scalarNumerator,scalarDenominator]
  ring

theorem relaxed_minimum_lower (q : ℕ) : (q : ℝ)+5/8≤relaxedMinimum q := by
  rw [← scalar_quotient_at_one q]
  exact relaxed_minimum_scalar_lower q (by norm_num : (0 : ℝ)≤1)

theorem relaxed_minimum_first_order :
    Tendsto (fun q : ℕ => relaxedMinimum q/(q : ℝ)) atTop (𝓝 (1 : ℝ)) := by
  have hi (c : ℝ) : Tendsto (fun q : ℕ => c/(q : ℝ)) atTop (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv,mul_zero] using
      (tendsto_const_nhds.mul (tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop) :
        Tendsto (fun q : ℕ => c*(q : ℝ)⁻¹) atTop (𝓝 (c*0)))
  have hlo : Tendsto (fun q : ℕ => 1+(5/8 : ℝ)/(q : ℝ)) atTop (𝓝 (1 : ℝ)) := by
    simpa only [add_zero] using tendsto_const_nhds.add (hi (5/8))
  have hhi : Tendsto (fun q : ℕ => 1+1/(q : ℝ)) atTop (𝓝 (1 : ℝ)) := by
    simpa only [add_zero] using tendsto_const_nhds.add (hi 1)
  apply hlo.squeeze' hhi
  · filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    have hqp : 0<(q : ℝ) := by exact_mod_cast (show 0<q by omega)
    have h := div_le_div_of_nonneg_right (relaxed_minimum_lower q) hqp.le
    simpa only [add_div,div_self (ne_of_gt hqp)] using h
  · filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    have hqp : 0<(q : ℝ) := by exact_mod_cast (show 0<q by omega)
    have h := div_le_div_of_nonneg_right (relaxed_minimum_upper q hq) hqp.le
    simpa only [add_div,div_self (ne_of_gt hqp)] using h

/-- Complete scalar-relaxation certificate for the manuscript's actual
    minimum. No tensor formula or stationary maximizer is imported. -/
theorem scalar_relaxation_certificate (q : ℕ) (hq : 6≤q) :
    referenceTensor q∈relaxedDomain q ∧
    relaxedMinimum q=norm (referenceTensor q) ∧
    relaxedMinimum q=scalarQuotient q (scalarParameter q) ∧
    (∀ t : ℝ, 0<t → scalarQuotient q t≤relaxedMinimum q) ∧
    (1<scalarParameter q ∧ scalarParameter q≤1+1/(q : ℝ)) := by
  have ht := scalar_parameter_spec q hq
  exact ⟨reference_tensor_mem_relaxed q hq,relaxed_minimum_eq_reference q hq,
    relaxed_minimum_eq_scalar q hq,fun _ ht => relaxed_minimum_scalar_lower q ht.le,
    ht.1,ht.2.1⟩

end DegreeSix.Tensor
