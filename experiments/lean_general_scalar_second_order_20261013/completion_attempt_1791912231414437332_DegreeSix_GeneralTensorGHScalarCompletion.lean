import DegreeSix.GeneralTensorGHScalarSecondOrderBound
import DegreeSix.GeneralTensorGHRootSecondOrderBound

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

/-- Exact completed square for the stable centered GH numerator. -/
theorem scalar_stable_parabola_complete_square {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (y : ℝ) :
    scalarStableParabola m T r y / (m : ℝ)^2 -
      scalarMeanCorrection m T r =
      -((scalarVarianceNumerator m T r : ℝ) / (2*(m : ℝ)^2)) *
        (y - scalarRootSlope m T r)^2 := by
  have hm0 : (m : ℝ) ≠ 0 := by
    exact_mod_cast (show m ≠ 0 by omega)
  have hV : (scalarVarianceNumerator m T r : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt
      (scalar_variance_numerator_pos (by omega) hT hr hrm)
  unfold scalarStableParabola scalarMeanCorrection scalarRootSlope
    scalarFirstDerivative scalarVariance
  rw [Nat.cast_sub hrm.le]
  field_simp [hm0, hV]
  ring

/-- A numerical square-loss estimate, separated from the GH identities. -/
private theorem scalar_parabola_square_numeric
    (M TT Q V Pow y c : ℝ)
    (hM : 1 ≤ M) (hTT : 1 ≤ TT) (hQ : 1 ≤ Q)
    (hV : 0 ≤ V) (hVle : V ≤ M^2*TT^2) (hPow : 0 ≤ Pow)
    (hroot : |y-c| ≤ 3*M*TT^3*Pow/Q) :
    V/(2*M^2)*(y-c)^2 ≤
      (9/2)*M^2*TT^8*Pow^2/Q^2 := by
  have hMpos : 0 < M := by linarith
  have hQpos : 0 < Q := by linarith
  have hcoef : V/(2*M^2) ≤ TT^2/2 := by
    calc
      _ ≤ (M^2*TT^2)/(2*M^2) :=
        div_le_div_of_nonneg_right hVle (by positivity)
      _ = TT^2/2 := by field_simp [ne_of_gt hMpos]; ring
  have hB0 : 0 ≤ 3*M*TT^3*Pow/Q := by positivity
  have hsq : (y-c)^2 ≤ (3*M*TT^3*Pow/Q)^2 := by
    apply sq_le_sq.mpr
    simpa only [abs_of_nonneg hB0] using hroot
  calc
    _ ≤ (TT^2/2)*(3*M*TT^3*Pow/Q)^2 :=
      mul_le_mul hcoef hsq (sq_nonneg _) (by positivity)
    _ = _ := by ring

end DegreeSix.GeneralTensor
