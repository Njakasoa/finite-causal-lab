import DegreeSix.GeneralTensorRowLayerCertificate
import DegreeSix.GeneralTensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Every cell in layer `j` contributes exactly `j` high incidences. -/
theorem row_layer_high_incidence {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool) (j : ℕ) :
    (∑ t, ∑ i, if high t i = true then rowLayerMargin A high j t i else 0) =
      (j : ℝ) * rowLayerMass A high j := by
  let B : RealTensor m T := fun e => if rowHighCount high e = j then A e else 0
  have hmargin (t : Fin T) (i : Fin m) :
      margin B t i = rowLayerMargin A high j t i := by
    unfold margin rowLayerMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases hj : rowHighCount high e = j <;>
      by_cases hi : e t = i <;> simp [B, hj, hi]
  have hmoment : (∑ e, B e * (rowHighCount high e : ℝ)) =
      (j : ℝ) * rowLayerMass A high j := by
    calc
      _ = ∑ e, (if rowHighCount high e = j then A e else 0) * (j : ℝ) := by
        apply Finset.sum_congr rfl
        intro e _
        by_cases hj : rowHighCount high e = j <;> simp [B, hj]
      _ = _ := by
        rw [← Finset.sum_mul]
        unfold rowLayerMass
        ring
  rw [← hmoment]
  simpa only [hmargin] using (row_high_moment hT B high).symm

/-- Sum of the layer incidences in every state of a fixed mode. -/
theorem row_layer_margin_sum {m T : ℕ} (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) :
    (∑ i, rowLayerMargin A high j t i) = rowLayerMass A high j := by
  let B : RealTensor m T := fun e => if rowHighCount high e = j then A e else 0
  have hmargin (i : Fin m) : margin B t i = rowLayerMargin A high j t i := by
    unfold margin rowLayerMargin
    apply Finset.sum_congr rfl
    intro e _
    by_cases hj : rowHighCount high e = j <;>
      by_cases hi : e t = i <;> simp [B, hj, hi]
  simpa only [hmargin, mass, rowLayerMass, B] using sum_margins B t

/-- Every cell in layer `j` contributes `T-j` low incidences. -/
theorem row_layer_low_incidence {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool) (j : ℕ) :
    (∑ t, ∑ i, if high t i = true then 0 else rowLayerMargin A high j t i) =
      ((T : ℝ) - (j : ℝ)) * rowLayerMass A high j := by
  have htotal : (∑ t, ∑ i, rowLayerMargin A high j t i) =
      (T : ℝ) * rowLayerMass A high j := by
    simp_rw [row_layer_margin_sum A high j]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hhigh := row_layer_high_incidence hT A high j
  have hsplit (t : Fin T) :
      (∑ i, rowLayerMargin A high j t i) =
      (∑ i, if high t i = true then rowLayerMargin A high j t i else 0) +
      (∑ i, if high t i = true then 0 else rowLayerMargin A high j t i) := by
    rw [← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro i _
    by_cases hi : high t i = true <;> simp [hi]
  simp_rw [hsplit, Finset.sum_add_distrib] at htotal
  linarith

theorem row_layer_margin_nonneg {m T : ℕ} (A : RealTensor m T)
    (hA : ∀ e, 0 ≤ A e) (high : Fin T → Fin m → Bool)
    (j : ℕ) (t : Fin T) (i : Fin m) :
    0 ≤ rowLayerMargin A high j t i := by
  unfold rowLayerMargin
  apply Finset.sum_nonneg
  intro e _
  by_cases hj : rowHighCount high e = j <;>
    by_cases hi : e t = i <;> simp [hj, hi, hA e]

/-- A positive row-scalar maximizer imposes the exact weighted coordinate
equations, with one common denominator although the high sets vary. -/
theorem row_layer_stationary_equations {m T r : ℕ}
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

/-- The integer total degree of a low state lies below the true norm,
while the total degree of a high state lies above it. -/
theorem row_total_margins_straddle_norm {m T r : ℕ}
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
  have heq := row_layer_stationary_equations hm hT hrm A hA high hh k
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
    have h0 := row_layer_margin_nonneg A hA high k t i
    have h1 := row_layer_margin_nonneg A hA high (k + 1) t i
    have h0le := mul_le_mul_of_nonneg_left hpowk h0
    have h1le := mul_le_mul_of_nonneg_left hpowk1 h1
    have hsum := row_two_layer_margin A high k hsupport t i
    have hw := heq t i
    rw [ite_eq_right hi, mul_one] at hw
    nlinarith
  · intro t i hi
    have h0 := row_layer_margin_nonneg A hA high k t i
    have h1 := row_layer_margin_nonneg A hA high (k + 1) t i
    have h0le := mul_le_mul_of_nonneg_left hpowkT h0
    have h1le := mul_le_mul_of_nonneg_left hpowk1T h1
    have hsum := row_two_layer_margin A high k hsupport t i
    have hw := heq t i
    rw [ite_eq_left hi] at hw
    nlinarith

end DegreeSix.GeneralTensor
