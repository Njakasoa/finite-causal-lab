import DegreeSix.TensorReferenceCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def levelGapConstant : ℝ := 45/1024

theorem cube_normalizer_quarter_lower {t : ℝ} (ht : 1 ≤ t) (hu : t ≤ 7/6) :
    1/4 ≤ cubeNormalizer t := by
  have ht0 : 0 ≤ t := by linarith
  have hc : (1/4 : ℝ)^3 ≤ (cubeNormalizer t)^3 := by
    rw [cube_normalizer_cube ht0]
    apply (le_div_iff₀ (scalar_denominator_positive ht0)).mpr
    linarith [scalar_denominator_le_thirty_two ht hu]
  exact le_of_pow_le_pow_left₀ (n := 3) (by decide) (cube_normalizer_nonnegative ht0) hc

theorem two_level_profile_quarter_lower (σ : HighTypes) {t : ℝ}
    (ht : 1 ≤ t) (hu : t ≤ 7/6) (r : Fin 3) (i : Labels) :
    1/4 ≤ twoLevelProfile σ t r i := by
  have hc := cube_normalizer_quarter_lower ht hu
  have hp : 1 ≤ t^(σ r i) := one_le_pow₀ ht
  unfold twoLevelProfile
  nlinarith [mul_nonneg (show 0 ≤ cubeNormalizer t by linarith) (sub_nonneg.mpr hp)]

/-- A deterministic lower slope bound follows from the already compiled
    stationary equation estimate; no limit or sequence is assumed. -/
theorem scalar_parameter_slope_lower_forty (q : ℕ) (hq : 40 ≤ q) :
    (45/256 : ℝ) ≤ (q : ℝ)*(scalarParameter q-1) := by
  have hqr : (40 : ℝ) ≤ q := by exact_mod_cast hq
  have hqp : 0 < (q : ℝ) := by linarith
  have hi : 7/(q : ℝ) ≤ (45/256 : ℝ) := by
    apply (div_le_iff₀ hqp).mpr
    linarith
  have hs := (scalar_parameter_slope_bound q (by omega)).1
  unfold scalarSlope at hs
  linarith

theorem scalar_two_level_gap_lower (q : ℕ) (hq : 40 ≤ q) :
    levelGapConstant/(q : ℝ) ≤ cubeNormalizer (scalarParameter q)*(scalarParameter q-1) := by
  have ht := scalar_parameter_small_bounds q (by omega)
  have hc := cube_normalizer_quarter_lower ht.1 ht.2
  have hcn : 0 ≤ cubeNormalizer (scalarParameter q) := by linarith
  have hs := scalar_parameter_slope_lower_forty q hq
  have hm := mul_le_mul_of_nonneg_left hs hcn
  have hl := mul_le_mul_of_nonneg_right hc (by norm_num : (0 : ℝ) ≤ 45/256)
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  apply (div_le_iff₀ hqp).mpr
  unfold levelGapConstant
  nlinarith only [hm,hl]

theorem scalar_two_level_pair_gap_square (q : ℕ) (hq : 40 ≤ q) (σ : HighTypes)
    (r : Fin 3) (j k : Labels) (hj : σ r j=0) (hk : σ r k=1) :
    (levelGapConstant/(q : ℝ))^2 ≤
      (twoLevelProfile σ (scalarParameter q) r j-twoLevelProfile σ (scalarParameter q) r k)^2 := by
  have hl := scalar_two_level_gap_lower q hq
  have hnon : 0 ≤ levelGapConstant/(q : ℝ) := by unfold levelGapConstant; positivity
  simp only [twoLevelProfile,hj,hk,pow_zero,pow_one,mul_one]
  nlinarith only [sq_nonneg (cubeNormalizer (scalarParameter q)*(scalarParameter q-1)-
    levelGapConstant/(q : ℝ)),hl,hnon]

end DegreeSix.Tensor
