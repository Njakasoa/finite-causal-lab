import DegreeSix.GeneralTensorGHMinimizerEquality
import DegreeSix.GeneralTensorGHIntegerDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Every noncentral integer layer has a uniform quadratic secant defect.
The statement includes the two extreme central indices and all natural j. -/
theorem power_chord_defect_ge_square {z : ℝ} (hz : 1 < z)
    (k j : ℕ) (hj : j ≠ k) (hj1 : j ≠ k + 1) :
    (z - 1)^2 ≤ layerChordDefectAt z k j := by
  have hz0 : 0 ≤ z - 1 := by linarith
  by_cases hlo : j < k
  · have hstep := chord_defect_succ z k j
    have hnext := chord_defect_nonnegative hz.le k (j+1)
    have hpj : 1 ≤ z^j := by
      simpa using (pow_le_pow_right₀ hz.le (by omega : 0 ≤ j))
    have hpk : z^(j+1) ≤ z^k := pow_le_pow_right₀ hz.le (by omega)
    rw [pow_succ] at hpk
    have hdiff : z-1 ≤ z^k-z^j := by
      nlinarith [mul_nonneg (by linarith : 0 ≤ z^j-1) hz0]
    have hprod := mul_le_mul_of_nonneg_right hdiff hz0
    nlinarith [hprod]
  · cases j with
    | zero => omega
    | succ d =>
      have hd : k+1 ≤ d := by omega
      have hstep := chord_defect_succ z k d
      have hprev := chord_defect_nonnegative hz.le k d
      have hpk : 1 ≤ z^k := by
        simpa using (pow_le_pow_right₀ hz.le (by omega : 0 ≤ k))
      have hpd : z^(k+1) ≤ z^d := pow_le_pow_right₀ hz.le hd
      rw [pow_succ] at hpd
      have hdiff : z-1 ≤ z^d-z^k := by
        nlinarith [mul_nonneg (by linarith : 0 ≤ z^k-1) hz0]
      have hprod := mul_le_mul_of_nonneg_right hdiff hz0
      simpa only [Nat.succ_eq_add_one] using
        (show (z-1)^2 ≤ layerChordDefectAt z k (d+1) by nlinarith [hprod])

/-- A single positive natural cell outside the two layers already consumes
at least the square defect. No margin or support condition is assumed. -/
theorem natural_off_layer_defect_lower {m T : ℕ}
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    {z : ℝ} (hz : 1 < z) (k : ℕ) (e : Cell m T)
    (he : 0 < A e) (hk : rowHighCount high e ≠ k)
    (hk1 : rowHighCount high e ≠ k+1) :
    (z-1)^2 ≤ ∑ f, (A f : ℝ) * layerChordDefectAt z k (rowHighCount high f) := by
  have hcell : (1 : ℝ) ≤ (A e : ℝ) := by exact_mod_cast he
  have hdef := power_chord_defect_ge_square hz k (rowHighCount high e) hk hk1
  have hnonneg := chord_defect_nonnegative hz.le k (rowHighCount high e)
  have hmul := mul_le_mul_of_nonneg_right hcell hnonneg
  simp only [one_mul] at hmul
  have hsum : (A e : ℝ) * layerChordDefectAt z k (rowHighCount high e) ≤
      ∑ f, (A f : ℝ) * layerChordDefectAt z k (rowHighCount high f) := by
    exact Finset.single_le_sum (fun f _ => mul_nonneg (Nat.cast_nonneg _)
      (chord_defect_nonnegative hz.le k (rowHighCount high f))) (Finset.mem_univ e)
  simpa only [one_mul] using le_trans hdef (le_trans hmul hsum)

end DegreeSix.GeneralTensor
