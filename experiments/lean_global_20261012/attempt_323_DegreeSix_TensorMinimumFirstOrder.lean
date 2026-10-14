import DegreeSix.IntegerMinimumLimit
import DegreeSix.TensorIntegerNormUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

/-- The lower uniform test makes both actual minima strictly positive,
    including q=0. Positivity is derived, not an asymptotic hypothesis. -/
theorem relaxed_minimum_positive (q : ℕ) : 0 < relaxedMinimum q := by
  have h := relaxed_minimum_lower q
  have hn : 0 ≤ (q : ℝ) := Nat.cast_nonneg q
  linarith

theorem integer_minimum_positive (q : ℕ) : 0 < integerMinimum q :=
  (relaxed_minimum_positive q).trans_le (relaxed_le_integer q)

/-- The universal q^-3 bound, without a congruence restriction, controls
    the difference of the two minima after division by q. -/
theorem minimum_gap_over_parameter_limit :
    Tendsto (fun q : ℕ => (integerMinimum q-relaxedMinimum q)/(q : ℝ))
      atTop (𝓝 (0 : ℝ)) := by
  have hi := (tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop :
    Tendsto (fun q : ℕ => (q : ℝ)⁻¹) atTop (𝓝 (0 : ℝ)))
  have hu : Tendsto (fun q : ℕ => integerGapConstant*(q : ℝ)⁻¹^4)
      atTop (𝓝 (0 : ℝ)) := by
    simpa using (hi.pow 4).const_mul integerGapConstant
  apply squeeze_zero' _ _ hu
  · exact Filter.Eventually.of_forall (fun q =>
      div_nonneg (sub_nonneg.mpr (relaxed_le_integer q)) (Nat.cast_nonneg q))
  · filter_upwards [eventually_ge_atTop (7200 : ℕ)] with q hq
    have hp : 0 < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
    have hb := div_le_div_of_nonneg_right (integer_norm_gap_upper q hq).2 hp.le
    have he : (integerGapConstant/(q : ℝ)^3)/(q : ℝ)=integerGapConstant*(q : ℝ)⁻¹^4 := by
      field_simp
      ring
    rwa [he] at hb

/-- First-order limit of the actual integer minimum on all natural q. -/
theorem integer_minimum_first_order :
    Tendsto (fun q : ℕ => integerMinimum q/(q : ℝ)) atTop (𝓝 (1 : ℝ)) := by
  have h := relaxed_minimum_first_order.add minimum_gap_over_parameter_limit
  have he (q : ℕ) : relaxedMinimum q/(q : ℝ)+
      (integerMinimum q-relaxedMinimum q)/(q : ℝ)=integerMinimum q/(q : ℝ) := by ring
  simpa only [he,add_zero] using h

/-- The two normalized inverse cubes have limits on every parameter
    sequence, independently of the D6 congruence class. -/
theorem normalized_minimum_inverse_cube_limit (q : ℕ → ℕ) (hq : Tendsto q atTop atTop) :
    Tendsto (fun n => (integerMinimum (q n)/(q n : ℝ))⁻¹^3) atTop (𝓝 (1 : ℝ)) ∧
      Tendsto (fun n => (relaxedMinimum (q n)/(q n : ℝ))⁻¹^3) atTop (𝓝 (1 : ℝ)) := by
  constructor
  · simpa using ((integer_minimum_first_order.comp hq).inv₀ (by norm_num : (1 : ℝ) ≠ 0)).pow 3
  · simpa using ((relaxed_minimum_first_order.comp hq).inv₀ (by norm_num : (1 : ℝ) ≠ 0)).pow 3

end DegreeSix.Tensor
