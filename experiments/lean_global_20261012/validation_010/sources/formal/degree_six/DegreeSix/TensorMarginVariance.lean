import DegreeSix.TensorOneModeTest
import DegreeSix.MarginPerturbation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Quantitative margin lower bound for every nonnegative tensor, with no
    central-support, balanced-margin or positive-margin assumption. -/
theorem norm_margin_variance_lower {A : RealTensor} (hA : ∀ e, 0 ≤ A e)
    {n : ℝ} (hn : 0 < n) (hm : mass A=n) (r : Fin 3) :
    n/16+n*marginVariance (fun i => margin A r i/n)/32 ≤ norm A := by
  let u : Labels → ℝ := fun i => margin A r i/n
  have hu : ∀ i, 0 ≤ u i := fun i => div_nonneg (margin_bounds hA r i).1 hn.le
  have hs : (∑ i, u i)=1 := by
    dsimp [u]
    rw [← Finset.sum_div,sum_margins,hm,div_self (ne_of_gt hn)]
  let v := marginTrial u
  have hv : ∀ i, 0 < v i := margin_trial_positive u hu
  have hz : 0 < 256*vectorCubeMass v := by positivity [vector_cube_mass_positive v hv]
  have hw : (∑ i, margin A r i*v i)=n*(1+marginVariance u) := by
    rw [← margin_trial_weighted_sum u hs,Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    dsimp [u,v]
    field_simp
  let L := n*(1/16+marginVariance u/32)
  have hV := margin_variance_bounds u hu hs
  have hV0 : 0 ≤ marginVariance u := hV.1
  have hL : 0 ≤ L := by dsimp [L]; positivity
  have hE : 0 ≤ evaluate A (oneModeProfile r v) := by
    apply Finset.sum_nonneg
    intro e _
    exact mul_nonneg (hA e) (mul_nonneg
      (mul_nonneg ((one_mode_profile_mem r v hv).1 0 _) ((one_mode_profile_mem r v hv).1 1 _))
      ((one_mode_profile_mem r v hv).1 2 _))
  have hcube : L^3 ≤ (evaluate A (oneModeProfile r v))^3 := by
    rw [evaluate_one_mode_cube A r v hv,hw]
    apply (le_div_iff₀ hz).mpr
    have h := mul_le_mul_of_nonneg_left (margin_trial_polynomial_bound u hu hs) (pow_nonneg hn.le 3)
    change (n*(1/16+marginVariance u/32))^3*(256*(∑ i, (marginTrial u i)^3)) ≤
      (n*(1+marginVariance u))^3
    convert h using 1 <;> ring
  have hle := (pow_le_pow_iff_left₀ hL hE (by decide : (3 : ℕ) ≠ 0)).mp hcube
  have hnorm := hle.trans (evaluate_le_norm A (one_mode_profile_mem r v hv))
  dsimp [L,u] at hnorm
  nlinarith only [hnorm]

theorem margin_variance_rescaling (A : RealTensor) {n : ℝ} (hn : n ≠ 0) (r : Fin 3) :
    (∑ i, (margin A r i-n/16)^2)=n^2*marginVariance (fun i => margin A r i/n) := by
  unfold marginVariance
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  unfold marginDeviation
  field_simp

/-- Global variance bound around the mean mass per label, valid when some
    margins are zero. This is the first structural stability estimate. -/
theorem margin_variance_norm_control {A : RealTensor} (hA : ∀ e, 0 ≤ A e)
    {n : ℝ} (hn : 0 < n) (hm : mass A=n) (r : Fin 3) :
    (∑ i, (margin A r i-n/16)^2) ≤ 32*n*(norm A-n/16) := by
  have h := mul_le_mul_of_nonneg_left (norm_margin_variance_lower hA hn hm r)
    (show 0 ≤ 32*n by positivity)
  rw [margin_variance_rescaling A (ne_of_gt hn) r]
  nlinarith only [h]

end DegreeSix.Tensor
