import DegreeSix.TensorBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def marginDeviation (u : Labels → ℝ) (i : Labels) : ℝ := u i-1/16

def marginVariance (u : Labels → ℝ) : ℝ := ∑ i, (marginDeviation u i)^2

def marginTrial (u : Labels → ℝ) (i : Labels) : ℝ := 1+marginDeviation u i

theorem unit_mass_coordinate_bounds (u : Labels → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hs : (∑ i, u i)=1) (i : Labels) : 0 ≤ u i ∧ u i ≤ 1 := by
  exact ⟨hu i,by simpa only [hs] using
    (Finset.single_le_sum (fun j _ => hu j) (Finset.mem_univ i))⟩

theorem margin_deviation_sum (u : Labels → ℝ) (hs : (∑ i, u i)=1) :
    (∑ i, marginDeviation u i)=0 := by
  simp only [marginDeviation,Finset.sum_sub_distrib,hs,Finset.sum_const,
    Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  norm_num

theorem margin_variance_bounds (u : Labels → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hs : (∑ i, u i)=1) : 0 ≤ marginVariance u ∧ marginVariance u ≤ 16 := by
  constructor
  · exact Finset.sum_nonneg (fun i _ => sq_nonneg _)
  · calc
      _ ≤ ∑ _i : Labels, (1 : ℝ) := by
        apply Finset.sum_le_sum
        intro i _
        have h := unit_mass_coordinate_bounds u hu hs i
        unfold marginDeviation
        nlinarith only [h.1,h.2]
      _ = 16 := by norm_num

theorem margin_trial_positive (u : Labels → ℝ) (hu : ∀ i, 0 ≤ u i) (i : Labels) :
    0 < marginTrial u i := by unfold marginTrial marginDeviation; linarith [hu i]

theorem margin_trial_cube_sum (u : Labels → ℝ) (hs : (∑ i, u i)=1) :
    (∑ i, (marginTrial u i)^3)=16+3*marginVariance u+∑ i, (marginDeviation u i)^3 := by
  calc
    _ = ∑ i, (1+3*marginDeviation u i+3*(marginDeviation u i)^2+(marginDeviation u i)^3) := by
      apply Finset.sum_congr rfl
      intro i _
      unfold marginTrial
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib,← Finset.mul_sum,margin_deviation_sum u hs,
        mul_zero,add_zero,Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,marginVariance]
      norm_num

theorem margin_trial_cube_upper (u : Labels → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hs : (∑ i, u i)=1) : (∑ i, (marginTrial u i)^3) ≤ 16+4*marginVariance u := by
  have hb : (∑ i, (marginDeviation u i)^3) ≤ marginVariance u := by
    apply Finset.sum_le_sum
    intro i _
    have h := unit_mass_coordinate_bounds u hu hs i
    have he : marginDeviation u i ≤ 1 := by unfold marginDeviation; linarith
    have hm := mul_nonneg (sub_nonneg.mpr he) (sq_nonneg (marginDeviation u i))
    nlinarith only [hm]
  rw [margin_trial_cube_sum u hs]
  linarith

theorem margin_trial_weighted_sum (u : Labels → ℝ) (hs : (∑ i, u i)=1) :
    (∑ i, u i*marginTrial u i)=1+marginVariance u := by
  have he (i : Labels) : u i*marginTrial u i=
      (marginDeviation u i)^2+(17/16)*marginDeviation u i+1/16 := by
    unfold marginTrial marginDeviation
    ring
  simp only [he,Finset.sum_add_distrib,← Finset.mul_sum,margin_deviation_sum u hs,
    mul_zero,add_zero,Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  unfold marginVariance
  norm_num
  ring

/-- Polynomial lower estimate behind the margin variance bound. It avoids
    importing a differentiability assertion at zero margins. -/
theorem margin_trial_polynomial_bound (u : Labels → ℝ) (hu : ∀ i, 0 ≤ u i)
    (hs : (∑ i, u i)=1) :
    (1/16+marginVariance u/32)^3*256*(∑ i, (marginTrial u i)^3) ≤ (1+marginVariance u)^3 := by
  have hv := margin_variance_bounds u hu hs
  have hv0 : 0 ≤ marginVariance u := hv.1
  have hm := mul_le_mul_of_nonneg_left (margin_trial_cube_upper u hu hs)
    (show 0 ≤ (1/16+marginVariance u/32)^3*256 by positivity)
  have he : (1+marginVariance u)^3-
      (1/16+marginVariance u/32)^3*256*(16+4*marginVariance u)=
      marginVariance u*(40+60*marginVariance u+(marginVariance u)^2*(22-marginVariance u))/32 := by ring
  have hn : 0 ≤ marginVariance u*(40+60*marginVariance u+
      (marginVariance u)^2*(22-marginVariance u))/32 := by
    have h22 : 0 ≤ 22-marginVariance u := by linarith [hv.2]
    positivity
  linarith

end DegreeSix.Tensor
