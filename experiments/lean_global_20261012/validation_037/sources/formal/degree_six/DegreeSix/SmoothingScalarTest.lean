import DegreeSix.NearIntegerSmoothing
import DegreeSix.TensorSmoothingMatrices
import DegreeSix.TensorRelaxationScalar

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- The explicit two-level test already supplies the scalar lower bound;
    this statement retains the tested profile instead of replacing it by norm. -/
theorem balanced_scalar_evaluate_lower (q : ℕ) {A : RealTensor}
    (hA : A ∈ relaxedDomain q) {D : DegreeTable} (hD : HasMargins D A)
    (hb : BalancedDegrees D) {t : ℝ} (ht : 0 ≤ t) :
    scalarQuotient q t ≤ evaluate A (twoLevelProfile (degreeHigh q D) t) := by
  have hs := has_margins_sum hA hD
  have hl := balanced_degree_eq q D hs hb
  have hc := balanced_degree_high_sum q D hs hb
  have hnum := balanced_layer_numerator_lower q hA hD hl hc ht
  rw [evaluate_two_level,cube_normalizer_cube ht]
  have hden : 0 ≤ 1/scalarDenominator t := (one_div_pos.mpr (scalar_denominator_positive ht)).le
  simpa only [scalarQuotient,div_eq_mul_inv,one_mul,mul_comm] using
    mul_le_mul_of_nonneg_left hnum hden

/-- Pull the balanced tensor's test back to the original tensor through the
    exact adjoint. The scalar lower bound refers to the actual lambda_q. -/
theorem smoothing_scalar_test (q : ℕ) (hq : 6 ≤ q) {D E : DegreeTable}
    {L : List SmoothingStep} (h : SmoothingHistory D L E)
    {A : RealTensor} (hA : A ∈ relaxedDomain q) (hD : HasMargins D A)
    (hb : BalancedDegrees E) :
    relaxedMinimum q ≤ evaluate A
      (smoothingProfile L (twoLevelProfile (degreeHigh q E) (scalarParameter q))) := by
  have hr := smoothing_history_realizes h q hA hD
  have ht : 0 ≤ scalarParameter q := by linarith [(scalar_parameter_spec q hq).1]
  have htest := balanced_scalar_evaluate_lower q hr.1 hr.2.1 hb ht
  rw [evaluate_smoothing_word] at htest
  simpa only [relaxed_minimum_eq_scalar q hq,scalarReference] using htest

theorem smoothing_scalar_test_matrix (q : ℕ) (hq : 6 ≤ q) {D E : DegreeTable}
    {L : List SmoothingStep} (h : SmoothingHistory D L E)
    {A : RealTensor} (hA : A ∈ relaxedDomain q) (hD : HasMargins D A)
    (hb : BalancedDegrees E) :
    relaxedMinimum q ≤ evaluate A (fun r i =>
      ∑ j, smoothingMatrices L r i j*twoLevelProfile (degreeHigh q E) (scalarParameter q) r j) := by
  have he : (fun r i => ∑ j, smoothingMatrices L r i j*
      twoLevelProfile (degreeHigh q E) (scalarParameter q) r j)=
      smoothingProfile L (twoLevelProfile (degreeHigh q E) (scalarParameter q)) := by
    funext r i
    exact (smoothing_matrices_action L _ r i).symm
  rw [he]
  exact smoothing_scalar_test q hq h hA hD hb

end DegreeSix.Tensor
