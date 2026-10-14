import DegreeSix.ScalarReferenceExpansion

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem scalar_parameter_half_bound (q : ℕ) (hq : 48 ≤ q) :
    scalarParameter q ≤ 1+1/(2*(q : ℝ)) := by
  have hqr : (48 : ℝ) ≤ q := by exact_mod_cast hq
  have hqp : 0 < (q : ℝ) := by linarith
  have hfrac : 7/(q : ℝ) ≤ 19/128 := by
    apply (div_le_iff₀ hqp).mpr
    linarith
  have h := (scalar_parameter_slope_bound q (by omega)).2
  unfold scalarSlope at h
  have hs : (q : ℝ)*(scalarParameter q-1) ≤ 1/2 := by linarith
  have hb : scalarParameter q-1 ≤ 1/(2*(q : ℝ)) := by
    apply (le_div_iff₀ (by positivity : 0<2*(q : ℝ))).mpr
    nlinarith only [hs]
  linarith

theorem relaxed_minimum_three_quarter_upper (q : ℕ) (hq : 16 ≤ q) :
    relaxedMinimum q ≤ (q : ℝ)+3/4 := by
  have hqr : (16 : ℝ) ≤ q := by exact_mod_cast hq
  have hfrac : 2/(q : ℝ) ≤ 1/8 := by
    apply (div_le_iff₀ (by linarith : 0<(q : ℝ))).mpr
    linarith
  have h := (relaxed_minimum_mean_bounds q (by omega)).2
  linarith

theorem half_level_low_degree_upper (q t : ℝ) (hq : 48 ≤ q)
    (ht : 1 ≤ t) (hu : t ≤ 1+1/(2*q)) : t^2*(q-1) ≤ q := by
  have hp : 0 < q := by linarith
  have hpow := pow_le_pow_left₀ (by linarith : 0 ≤ t) hu 2
  have he : (1+1/(2*q))^2*(q-1)=(4*q^3-3*q-1)/(4*q^2) := by field_simp; ring
  calc
    _ ≤ (1+1/(2*q))^2*(q-1) := mul_le_mul_of_nonneg_right hpow (by linarith)
    _ = _ := he
    _ ≤ q := by apply (div_le_iff₀ (by positivity : 0<4*q^2)).mpr; nlinarith only [hq]

theorem half_level_high_degree_lower (q t : ℝ) (hq : 48 ≤ q)
    (ht : 1 ≤ t) (hu : t ≤ 1+1/(2*q)) : (q+7/8)*t^2 ≤ q+2 := by
  have hp : 0 < q := by linarith
  have hpow := pow_le_pow_left₀ (by linarith : 0 ≤ t) hu 2
  have he : (q+7/8)*(1+1/(2*q))^2=(q+7/8)*(4*q^2+4*q+1)/(4*q^2) := by field_simp; ring
  calc
    _ ≤ (q+7/8)*(1+1/(2*q))^2 := mul_le_mul_of_nonneg_left hpow (by linarith)
    _ = _ := he
    _ ≤ q+2 := by
      apply (div_le_iff₀ (by positivity : 0<4*q^2)).mpr
      have h := mul_nonneg (show 0 ≤ q-48 by linarith) hp.le
      nlinarith only [hq,h]

/-- Integrality of D leaves a fixed residual gap whenever D differs from
    q+σ. Only 0<=F<=D, scalar intervals, and the central weighted formula
    are assumed; no prior balance or bounded first-layer profile is used. -/
theorem integer_degree_residual_gap (q D σ : ℕ) (hq : 48 ≤ q) (hσ : σ ≤ 1)
    (t F value ρ : ℝ) (ht : 1 ≤ t) (hu : t ≤ 1+1/(2*(q : ℝ)))
    (hF : 0 ≤ F) (hFD : F ≤ (D : ℝ))
    (hvalueL : (q : ℝ)+5/8 ≤ value) (hvalueU : value ≤ (q : ℝ)+3/4)
    (hform : value+ρ=(t*F+t^2*((D : ℝ)-F))/t^(3*σ)) (hbad : D ≠ q+σ) :
    1/8 ≤ |ρ| := by
  have hqr : (48 : ℝ) ≤ q := by exact_mod_cast hq
  have htp : 0 < t := by linarith
  have htsq : t ≤ t^2 := by nlinarith only [ht]
  have hD : 0 ≤ (D : ℝ) := Nat.cast_nonneg _
  have hnumL : t*(D : ℝ) ≤ t*F+t^2*((D : ℝ)-F) := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr htsq) (sub_nonneg.mpr hFD)]
  have hnumU : t*F+t^2*((D : ℝ)-F) ≤ t^2*(D : ℝ) := by
    nlinarith only [mul_nonneg (sub_nonneg.mpr htsq) hF]
  have hs : σ=0 ∨ σ=1 := by omega
  rcases hs with hs | hs
  · subst σ
    simp only [Nat.mul_zero,pow_zero,div_one,Nat.add_zero] at hform hbad
    rcases lt_or_gt_of_ne hbad with hlt | hgt
    · have hd : (D : ℝ) ≤ (q : ℝ)-1 := by
        have hh : (D : ℝ)+1 ≤ q := by exact_mod_cast (show D+1 ≤ q by omega)
        linarith
      have hb := half_level_low_degree_upper q t hqr ht hu
      have hmul := mul_le_mul_of_nonneg_left hd (sq_nonneg t)
      have hr : ρ ≤ -5/8 := by linarith
      linarith [neg_le_abs ρ]
    · have hd : (q : ℝ)+1 ≤ (D : ℝ) := by exact_mod_cast (show q+1 ≤ D by omega)
      have hmul := mul_le_mul_of_nonneg_right ht hD
      have hr : 1/4 ≤ ρ := by linarith
      linarith [le_abs_self ρ]
  · subst σ
    simp only [Nat.mul_one] at hform
    rcases lt_or_gt_of_ne hbad with hlt | hgt
    · have hd : (D : ℝ) ≤ (q : ℝ) := by exact_mod_cast (show D ≤ q by omega)
      have ht3 : t^2 ≤ t^3 := by nlinarith only [mul_nonneg (sq_nonneg t) (sub_nonneg.mpr ht)]
      have hmul := mul_le_mul_of_nonneg_right ht3 hD
      have hquot : (t*F+t^2*((D : ℝ)-F))/t^3 ≤ (D : ℝ) :=
        (div_le_iff₀ (pow_pos htp 3)).mpr (by nlinarith only [hnumU,hmul])
      have hr : ρ ≤ -5/8 := by linarith
      linarith [neg_le_abs ρ]
    · have hd : (q : ℝ)+2 ≤ (D : ℝ) := by exact_mod_cast (show q+2 ≤ D by omega)
      have hb := half_level_high_degree_lower q t hqr ht hu
      have hmul := mul_le_mul_of_nonneg_left (hb.trans hd) htp.le
      have hquot : (q : ℝ)+7/8 ≤ (t*F+t^2*((D : ℝ)-F))/t^3 :=
        (le_div_iff₀ (pow_pos htp 3)).mpr (by nlinarith only [hnumL,hmul])
      have hr : 1/8 ≤ ρ := by linarith
      exact hr.trans (le_abs_self ρ)

end DegreeSix.Tensor
