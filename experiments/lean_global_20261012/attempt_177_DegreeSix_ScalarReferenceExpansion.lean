import DegreeSix.TensorRelaxationScalar
import DegreeSix.TensorReferenceCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling Filter
open scoped Topology

theorem scalar_reference_offset_identity (q t : ℝ) :
    scalarNumerator q t-(q+5/8)*scalarDenominator t=
      -2*q*(t-1)^2*(5*t+3)+(t-1)*(-25*t^2+55*t+15)/4 := by
  unfold scalarNumerator scalarDenominator
  ring

/-- Uniform scalar upper estimate around the mean mass per label. -/
theorem scalar_quotient_mean_upper {q t : ℝ} (hq : 0 ≤ q) (ht : 1 ≤ t) (hu : t ≤ 2) :
    scalarQuotient q t ≤ q+5/8+2*(t-1) := by
  have ht0 : 0 ≤ t := by linarith
  apply (div_le_iff₀ (scalar_denominator_positive ht0)).mpr
  have hd : 16 ≤ scalarDenominator t := by
    have hp : (1 : ℝ) ≤ t^3 := one_le_pow₀ ht
    unfold scalarDenominator
    linarith
  have hrest : -25*t^2+55*t+15 ≤ 128 := by nlinarith only [hu,sq_nonneg t]
  have hmul := mul_le_mul_of_nonneg_left hrest (show 0 ≤ t-1 by linarith)
  have hden := mul_le_mul_of_nonneg_left hd (show 0 ≤ 2*(t-1) by linarith)
  have hneg : 0 ≤ 2*q*(t-1)^2*(5*t+3) := by positivity
  have he := scalar_reference_offset_identity q t
  change scalarNumerator q t ≤ (q+5/8+2*(t-1))*scalarDenominator t
  nlinarith only [he,hmul,hden,hneg]

/-- The actual relaxation differs from q+5/8 by at most 2/q, for all q≥6. -/
theorem relaxed_minimum_mean_bounds (q : ℕ) (hq : 6 ≤ q) :
    0 ≤ relaxedMinimum q-((q : ℝ)+5/8) ∧
      relaxedMinimum q-((q : ℝ)+5/8) ≤ 2/(q : ℝ) := by
  have ht := scalar_parameter_small_bounds q hq
  have hs := scalar_parameter_spec q hq
  have hu := scalar_quotient_mean_upper (q := (q : ℝ)) (by positivity) ht.1 (by linarith [ht.2])
  rw [relaxed_minimum_eq_scalar q hq]
  change 0 ≤ scalarQuotient q (scalarParameter q)-((q : ℝ)+5/8) ∧ _
  constructor
  · have hl := relaxed_minimum_lower q
    rw [relaxed_minimum_eq_scalar q hq] at hl
    exact sub_nonneg.mpr hl
  · change scalarQuotient q (scalarParameter q)-((q : ℝ)+5/8) ≤ 2/(q : ℝ)
    have hd := mul_le_mul_of_nonneg_left
      (show scalarParameter q-1 ≤ 1/(q : ℝ) by linarith [hs.2.1])
      (show (0 : ℝ) ≤ 2 by norm_num)
    rw [mul_one_div] at hd
    linarith

theorem scalar_parameter_tends_to_one : Tendsto scalarParameter atTop (𝓝 (1 : ℝ)) := by
  have hi : Tendsto (fun q : ℕ => 1+1/(q : ℝ)) atTop (𝓝 (1 : ℝ)) := by
    simpa only [one_div,add_zero,Function.comp_def] using tendsto_const_nhds.add
      (tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop :
        Tendsto (fun q : ℕ => (q : ℝ)⁻¹) atTop (𝓝 (0 : ℝ)))
  apply tendsto_const_nhds.squeeze' hi
  · filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    exact (scalar_parameter_spec q hq).1.le
  · filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    exact (scalar_parameter_spec q hq).2.1

theorem scalar_scaled_mean_offset_identity (q t : ℝ) (ht : 0 ≤ t) :
    q*(scalarQuotient q t-(q+5/8))=
      (-2*(q*(t-1))^2*(5*t+3)+(q*(t-1))*(-25*t^2+55*t+15)/4)/scalarDenominator t := by
  unfold scalarQuotient scalarNumerator scalarDenominator
  have hd : 6+10*t^3 ≠ 0 := ne_of_gt (scalar_denominator_positive ht)
  field_simp; ring

/-- Second-order value matching for the actual relaxation, with the scalar
    maximizer already constructed. The limit is not assumed. -/
theorem relaxed_minimum_scaled_mean_limit :
    Tendsto (fun q : ℕ => (q : ℝ)*(relaxedMinimum q-((q : ℝ)+5/8))) atTop
      (𝓝 (2025/16384 : ℝ)) := by
  have ht := scalar_parameter_tends_to_one
  have hs := scalar_parameter_slope_limit
  have hd : Tendsto (fun q => scalarDenominator (scalarParameter q)) atTop (𝓝 (16 : ℝ)) := by
    simpa only [scalarDenominator,one_pow,mul_one,show (6 : ℝ)+10=16 by norm_num] using
      (tendsto_const_nhds.add (tendsto_const_nhds.mul (ht.pow 3)) :
        Tendsto (fun q => (6 : ℝ)+10*(scalarParameter q)^3) atTop (𝓝 (6+10*(1 : ℝ)^3)))
  have hA : Tendsto (fun q : ℕ => -2*((q : ℝ)*(scalarParameter q-1))^2*(5*scalarParameter q+3))
      atTop (𝓝 (-2*scalarSlope^2*(5*(1 : ℝ)+3))) :=
    (tendsto_const_nhds.mul (hs.pow 2)).mul ((tendsto_const_nhds.mul ht).add tendsto_const_nhds)
  have hB : Tendsto (fun q : ℕ =>
      ((q : ℝ)*(scalarParameter q-1))*(-25*(scalarParameter q)^2+55*scalarParameter q+15)/4)
      atTop (𝓝 (scalarSlope*(-25*(1 : ℝ)^2+55*1+15)/4)) :=
    (hs.mul (((tendsto_const_nhds.mul (ht.pow 2)).add
      (tendsto_const_nhds.mul ht)).add tendsto_const_nhds)).div_const 4
  have hnum : Tendsto (fun q : ℕ =>
      -2*((q : ℝ)*(scalarParameter q-1))^2*(5*scalarParameter q+3)+
      ((q : ℝ)*(scalarParameter q-1))*(-25*(scalarParameter q)^2+55*scalarParameter q+15)/4)
      atTop (𝓝 (2025/1024 : ℝ)) := by
    convert hA.add hB using 1 <;> norm_num [scalarSlope]
  have hlim := hnum.div hd (by norm_num : (16 : ℝ) ≠ 0)
  have heq : (fun q : ℕ => (q : ℝ)*(relaxedMinimum q-((q : ℝ)+5/8))) =ᶠ[atTop]
      (fun q : ℕ =>
        (-2*((q : ℝ)*(scalarParameter q-1))^2*(5*scalarParameter q+3)+
        ((q : ℝ)*(scalarParameter q-1))*(-25*(scalarParameter q)^2+55*scalarParameter q+15)/4)/
        scalarDenominator (scalarParameter q)) := by
    filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    rw [relaxed_minimum_eq_scalar q hq]
    exact scalar_scaled_mean_offset_identity q (scalarParameter q)
      (by linarith [(scalar_parameter_spec q hq).1])
  apply (tendsto_congr' heq).mpr
  convert hlim using 1 <;> norm_num

end DegreeSix.Tensor
