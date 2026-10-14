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
    (hVle : V ≤ M^2*TT^2) (hPow : 0 ≤ Pow)
    (hroot : |y-c| ≤ 3*M*TT^3*Pow/Q) :
    V/(2*M^2)*(y-c)^2 ≤
      (9/2)*M^2*TT^8*Pow^2/Q^2 := by
  have hMpos : 0 < M := by linarith
  have hQpos : 0 < Q := by linarith
  have hcoef : V/(2*M^2) ≤ TT^2/2 := by
    calc
      _ ≤ (M^2*TT^2)/(2*M^2) :=
        div_le_div_of_nonneg_right hVle (by positivity)
      _ = TT^2/2 := by field_simp [ne_of_gt hMpos]
  have hB0 : 0 ≤ 3*M*TT^3*Pow/Q := by positivity
  have hsq : (y-c)^2 ≤ (3*M*TT^3*Pow/Q)^2 := by
    apply sq_le_sq.mpr
    simpa only [abs_of_nonneg hB0] using hroot
  calc
    _ ≤ (TT^2/2)*(3*M*TT^3*Pow/Q)^2 :=
      mul_le_mul hcoef hsq (sq_nonneg _) (by positivity)
    _ = _ := by ring

/-- The square loss of the GH parabola under a quantitative root rate. -/
theorem scalar_stable_parabola_error_of_root_rate {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) (y : ℝ)
    (hrootrate : |y-scalarRootSlope m T r| ≤
      3*(m : ℝ)*(T : ℝ)^3*(2 : ℝ)^T/(q : ℝ)) :
    |scalarStableParabola m T r y / ((m : ℝ)^2*(q : ℝ)) -
      scalarMeanCorrection m T r/(q : ℝ)| ≤
      ((9 : ℝ)/2)*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^3 := by
  have hqN : 0 < q := lt_of_lt_of_le (by positivity : 0 < 2*m*T) hq
  have hqpos : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hqN
  have hmone : (1 : ℝ) ≤ (m : ℝ) := by
    exact_mod_cast (show 1 ≤ m by omega)
  have hTone : (1 : ℝ) ≤ (T : ℝ) := by
    exact_mod_cast (show 1 ≤ T by omega)
  have hqone : (1 : ℝ) ≤ (q : ℝ) := by
    exact_mod_cast (show 1 ≤ q by omega)
  have hV0 : (0 : ℝ) ≤ (scalarVarianceNumerator m T r : ℝ) :=
    Nat.cast_nonneg _
  have hVle := scalar_variance_numerator_le_m2T2 hm hT hr hrm
  have hpow0 : (0 : ℝ) ≤ (2 : ℝ)^T := by positivity
  have hnumeric := scalar_parabola_square_numeric
    (m : ℝ) (T : ℝ) (q : ℝ)
    (scalarVarianceNumerator m T r : ℝ) ((2 : ℝ)^T)
    y (scalarRootSlope m T r) hmone hTone hqone hVle hpow0 hrootrate
  have hpow : ((2 : ℝ)^T)^2 = (4 : ℝ)^T := by
    calc
      ((2 : ℝ)^T)^2 = (2 : ℝ)^(T*2) := by rw [pow_mul]
      _ = (2 : ℝ)^(2*T) := by rw [Nat.mul_comm]
      _ = (4 : ℝ)^T := by rw [pow_mul]; norm_num
  have hcoef0 : 0 ≤
      (scalarVarianceNumerator m T r : ℝ)/(2*(m : ℝ)^2) := by positivity
  have hterm0 : 0 ≤
      (scalarVarianceNumerator m T r : ℝ)/(2*(m : ℝ)^2) *
        (y-scalarRootSlope m T r)^2 :=
    mul_nonneg hcoef0 (sq_nonneg _)
  have heq : scalarStableParabola m T r y / ((m : ℝ)^2*(q : ℝ)) -
      scalarMeanCorrection m T r/(q : ℝ) =
      -( (scalarVarianceNumerator m T r : ℝ)/(2*(m : ℝ)^2) *
          (y-scalarRootSlope m T r)^2 )/(q : ℝ) := by
    have hs := scalar_stable_parabola_complete_square hm hT hr hrm y
    calc
      _ = (scalarStableParabola m T r y / (m : ℝ)^2 -
        scalarMeanCorrection m T r)/(q : ℝ) := by ring
      _ = _ := by rw [hs]; ring
  rw [heq, abs_div, abs_neg, abs_of_nonneg hterm0, abs_of_pos hqpos]
  calc
    _ ≤ (((9 : ℝ)/2)*(m : ℝ)^2*(T : ℝ)^8*((2 : ℝ)^T)^2 /
      (q : ℝ)^2)/(q : ℝ) :=
        div_le_div_of_nonneg_right hnumeric hqpos.le
    _ = _ := by rw [hpow]; ring

end DegreeSix.GeneralTensor
