import DegreeSix.GeneralTensorGHBounds
import DegreeSix.GeneralTensorRowLayers
import DegreeSix.GeneralTensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

private theorem row_stationary_for_margin_rigidity {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    {z : ℝ} (hz : 0 < z)
    (hmax : evaluate A (rowScalarPotential high z) = norm A) :
    ∀ t i,
      rowLayerMargin A high k t i * z ^ k +
        rowLayerMargin A high (k + 1) t i * z ^ (k + 1) =
      norm A * (if high t i = true then z ^ T else 1) := by
  have hwm := positive_maximizer_weighted_margins hm hT A hA
    (rowScalarPotential high z) (row_scalar_mem hm hT high hz)
    (row_scalar_potential_pos hm high hz) hmax
  have hDpos : 0 < (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by
    rw [← row_scalar_denominator hrm high hh z ⟨0, hT⟩]
    exact scalar_denominator_pos hm _ hz
  intro t i
  have h := hwm t i
  rw [row_weighted_margin_two_layers hm hT hrm A high hh k hsupport hz t i,
    row_scalar_potential_pow hm hT hrm high hh hz t i] at h
  field_simp [ne_of_gt hDpos] at h
  exact h

/-- The positive maximizing row test places each low margin below the true
norm and each high margin above it. This is an intermediate inequality only. -/
private theorem row_margins_straddle_norm_for_rigidity {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ) (hk : k < T)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    {z : ℝ} (hz : 1 < z)
    (hmax : evaluate A (rowScalarPotential high z) = norm A) :
    (∀ t i, high t i ≠ true → margin A t i ≤ norm A) ∧
      (∀ t i, high t i = true → norm A ≤ margin A t i) := by
  have heq := row_stationary_for_margin_rigidity hm hT hrm A hA high hh k
    hsupport (lt_trans zero_lt_one hz) hmax
  have hpowk : 1 ≤ z ^ k := by
    simpa using (pow_le_pow_right₀ hz.le (by omega : 0 ≤ k))
  have hpowk1 : 1 ≤ z ^ (k + 1) := by
    simpa using (pow_le_pow_right₀ hz.le (by omega : 0 ≤ k + 1))
  have hpowkT : z ^ k ≤ z ^ T := pow_le_pow_right₀ hz.le hk.le
  have hpowk1T : z ^ (k + 1) ≤ z ^ T :=
    pow_le_pow_right₀ hz.le (Nat.succ_le_of_lt hk)
  have hpowTpos : 0 < z ^ T := pow_pos (lt_trans zero_lt_one hz) T
  constructor
  · intro t i hi
    have h0 : 0 ≤ rowLayerMargin A high k t i := by
      unfold rowLayerMargin
      apply Finset.sum_nonneg
      intro e _
      by_cases hj : rowHighCount high e = k <;>
        by_cases hie : e t = i <;> simp [hj, hie, hA e]
    have h1 : 0 ≤ rowLayerMargin A high (k + 1) t i := by
      unfold rowLayerMargin
      apply Finset.sum_nonneg
      intro e _
      by_cases hj : rowHighCount high e = k + 1 <;>
        by_cases hie : e t = i <;> simp [hj, hie, hA e]
    have h0le := mul_le_mul_of_nonneg_left hpowk h0
    have h1le := mul_le_mul_of_nonneg_left hpowk1 h1
    have hsum := row_two_layer_margin A high k hsupport t i
    have hw := heq t i
    rw [ite_eq_right hi, mul_one] at hw
    nlinarith
  · intro t i hi
    have h0 : 0 ≤ rowLayerMargin A high k t i := by
      unfold rowLayerMargin
      apply Finset.sum_nonneg
      intro e _
      by_cases hj : rowHighCount high e = k <;>
        by_cases hie : e t = i <;> simp [hj, hie, hA e]
    have h1 : 0 ≤ rowLayerMargin A high (k + 1) t i := by
      unfold rowLayerMargin
      apply Finset.sum_nonneg
      intro e _
      by_cases hj : rowHighCount high e = k + 1 <;>
        by_cases hie : e t = i <;> simp [hj, hie, hA e]
    have h0le := mul_le_mul_of_nonneg_left hpowkT h0
    have h1le := mul_le_mul_of_nonneg_left hpowk1T h1
    have hsum := row_two_layer_margin A high k hsupport t i
    have hw := heq t i
    rw [ite_eq_left hi] at hw
    nlinarith

end DegreeSix.GeneralTensor
