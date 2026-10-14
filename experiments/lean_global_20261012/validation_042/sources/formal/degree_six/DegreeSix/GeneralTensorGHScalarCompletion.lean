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

/-- Second-order expansion at any explicit true GH root. The stationarity
and value identities are hypotheses here and are constructed below. -/
theorem finite_gh_relaxed_second_order_bound_of_root {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) (z : ℝ) (hz : 1 < z)
    (hroot : ghStationarity T (finiteGHK m T r q) (m-r) r
      (finiteGHA m T r q) (finiteGHB m T r q) z = 0)
    (hvalue : finiteGHScalar m T r q z = relaxedMinimum m T q r) :
    |relaxedMinimum m T q r-(q : ℝ)-(r : ℝ)/(m : ℝ)-
      scalarMeanCorrection m T r/(q : ℝ)| ≤
      19*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 := by
  have hqN : 0 < q := lt_of_lt_of_le (by positivity : 0 < 2*m*T) hq
  have hqpos : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hqN
  have hqone : (1 : ℝ) ≤ (q : ℝ) := by
    exact_mod_cast (show 1 ≤ q by omega)
  have hmone : (1 : ℝ) ≤ (m : ℝ) := by
    exact_mod_cast (show 1 ≤ m by omega)
  have hTone : (1 : ℝ) ≤ (T : ℝ) := by
    exact_mod_cast (show 1 ≤ T by omega)
  let y : ℝ := (q : ℝ)*(z-1)
  have hy0 : 0 ≤ y := mul_nonneg hqpos.le (by linarith)
  have hzupper := finite_gh_root_lt_one_add_inv hm hT
    (show 1 ≤ q by omega) hr hrm z hz hroot hvalue
  have hy1 : y ≤ 1 := by
    have hlt : z-1 < 1/(q : ℝ) := by linarith
    have hmul := mul_lt_mul_of_pos_left hlt hqpos
    have hcancel : (q : ℝ)*(1/(q : ℝ)) = 1 := by
      field_simp [ne_of_gt hqpos]
    dsimp [y]
    linarith
  have hzexpr : 1 + y/(q : ℝ) = z := by
    dsimp [y]
    field_simp [ne_of_gt hqpos]
    ring
  have hquot := finite_gh_centered_quotient_error hm hT hr hrm hq y hy0 hy1
  rw [hzexpr, hvalue] at hquot
  have hrate := finite_gh_root_scaled_error_bound hm hT hr hrm hq
    z hz hroot hvalue
  have hsquare := scalar_stable_parabola_error_of_root_rate
    hm hT hr hrm hq y hrate
  have hQ2Q3 : (q : ℝ)^2 ≤ (q : ℝ)^3 := by
    nlinarith [sq_nonneg (q : ℝ)]
  have hsq2 : |scalarStableParabola m T r y / ((m : ℝ)^2*(q : ℝ)) -
      scalarMeanCorrection m T r/(q : ℝ)| ≤
      ((9 : ℝ)/2)*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 :=
    hsquare.trans (div_le_div_of_nonneg_left
      (by positivity) (sq_pos_of_pos hqpos) hQ2Q3)
  have hT4 : (1 : ℝ) ≤ (T : ℝ)^4 := one_le_pow₀ hTone
  have hT48 : (T : ℝ)^4 ≤ (T : ℝ)^8 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hT4)
      (by positivity : 0 ≤ (T : ℝ)^4)]
  have hM2 : (1 : ℝ) ≤ (m : ℝ)^2 := one_le_pow₀ hmone
  have hT8 : (T : ℝ)^8 ≤ (m : ℝ)^2*(T : ℝ)^8 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hM2)
      (by positivity : 0 ≤ (T : ℝ)^8)]
  have hcoef : (T : ℝ)^4*(4 : ℝ)^T ≤
      (m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T :=
    mul_le_mul_of_nonneg_right (hT48.trans hT8) (by positivity)
  have hqcoef : 14*(T : ℝ)^4*(4 : ℝ)^T/(q : ℝ)^2 ≤
      14*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 := by
    apply div_le_div_of_nonneg_right _ (sq_nonneg _)
    nlinarith [hcoef]
  calc
    |relaxedMinimum m T q r-(q : ℝ)-(r : ℝ)/(m : ℝ)-
        scalarMeanCorrection m T r/(q : ℝ)| =
      |(relaxedMinimum m T q r-(q : ℝ)-(r : ℝ)/(m : ℝ)-
          scalarStableParabola m T r y/((m : ℝ)^2*(q : ℝ))) +
        (scalarStableParabola m T r y/((m : ℝ)^2*(q : ℝ))-
          scalarMeanCorrection m T r/(q : ℝ))| := by congr 1; ring
    _ ≤ |relaxedMinimum m T q r-(q : ℝ)-(r : ℝ)/(m : ℝ)-
          scalarStableParabola m T r y/((m : ℝ)^2*(q : ℝ))| +
        |scalarStableParabola m T r y/((m : ℝ)^2*(q : ℝ))-
          scalarMeanCorrection m T r/(q : ℝ)| := abs_add_le _ _
    _ ≤ 14*(T : ℝ)^4*(4 : ℝ)^T/(q : ℝ)^2 +
        ((9 : ℝ)/2)*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 :=
      add_le_add hquot hsq2
    _ ≤ 14*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 +
        ((9 : ℝ)/2)*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 :=
      add_le_add hqcoef (le_refl _)
    _ ≤ _ := by
      have hnonneg : 0 ≤
          (m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 := by positivity
      calc
        _ = ((37 : ℝ)/2)*
            ((m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2) := by ring
        _ ≤ 19*((m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2) := by
          nlinarith
        _ = _ := by ring

/-- Unconditional second-order bound for the genuine relaxed minimum;
the positive root is explicitly constructed by `finiteGHPositiveRoot`. -/
theorem finite_gh_relaxed_second_order_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) :
    |relaxedMinimum m T q r-(q : ℝ)-(r : ℝ)/(m : ℝ)-
      scalarMeanCorrection m T r/(q : ℝ)| ≤
      19*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T/(q : ℝ)^2 := by
  have hs := finite_gh_positive_root_spec hm hT hr hrm
    (show 1 ≤ q by
      have hqpos : 0 < q := lt_of_lt_of_le
        (by positivity : 0 < 2*m*T) hq
      omega)
  exact finite_gh_relaxed_second_order_bound_of_root hm hT hr hrm hq
    (finiteGHPositiveRoot hm hT hr hrm q) hs.1 hs.2.1 hs.2.2

end DegreeSix.GeneralTensor
