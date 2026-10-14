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

end DegreeSix.GeneralTensor
