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

/-- At a true all-`q` GH minimum, exact high-group sums and a positive
row-scalar maximizing test force every individual integral margin to be
`q` or `q+1`. Neither stationarity nor balanced margins are hypotheses. -/
theorem finite_gh_minimizer_margin_rigidity {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : A ∈ relaxedDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hhighsum : ∀ t,
      (∑ i, if high t i = true then margin A t i else 0) =
        (finiteGHH r q : ℝ))
    {z : ℝ} (hz : 1 < z)
    (hmax : evaluate A (rowScalarPotential high z) = norm A)
    (hemin : norm A = relaxedMinimum m T q r) :
    ∀ t i, margin A t i =
      if high t i = true then (q : ℝ) + 1 else (q : ℝ) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨hA0, hmass, hints⟩ :=
    (relaxed_iff_integer_margins m T q r A).mp hA
  have hk : finiteGHK m T r q < T :=
    finite_gh_k_lt hT0 hm0 hrm (by omega : 0 < q)
  have hstraddle := row_margins_straddle_norm_for_rigidity hm0 hT0
    hrm.le A hA0 high hh (finiteGHK m T r q) hk hsupport hz hmax
  have hbounds := finite_gh_relaxed_minimum_between_margins hm hT hq hr hrm
  have hnormlow : (q : ℝ) < norm A := by rw [hemin]; exact hbounds.1
  have hnormhigh : norm A < (q : ℝ) + 1 := by rw [hemin]; exact hbounds.2
  have hlowle : ∀ t i, high t i ≠ true → margin A t i ≤ (q : ℝ) := by
    intro t i hi
    obtain ⟨d, hd⟩ := hints t i
    have hlt : (d : ℝ) < (q : ℝ) + 1 :=
      lt_of_le_of_lt (hd ▸ hstraddle.1 t i hi) hnormhigh
    have hnat : d < q + 1 := by exact_mod_cast hlt
    rw [hd]
    exact_mod_cast (show d ≤ q by omega)
  have hhighge : ∀ t i, high t i = true → (q : ℝ) + 1 ≤ margin A t i := by
    intro t i hi
    obtain ⟨d, hd⟩ := hints t i
    have hlt : (q : ℝ) < (d : ℝ) :=
      lt_of_lt_of_le hnormlow (hd ▸ hstraddle.2 t i hi)
    have hnat : q < d := by exact_mod_cast hlt
    rw [hd]
    exact_mod_cast (show q + 1 ≤ d by omega)
  have hhighconst (t : Fin T) :
      (∑ i : Fin m, if high t i = true then (q : ℝ) + 1 else 0) =
        (finiteGHH r q : ℝ) := by
    calc
      _ = (highSize (high t) : ℝ) * ((q : ℝ) + 1) := by
        simp [highSize, Finset.sum_ite, Finset.sum_const, nsmul_eq_mul]
        ring
      _ = (finiteGHH r q : ℝ) := by
        rw [hh t]
        simp only [finiteGHH, Nat.cast_mul, Nat.cast_add, Nat.cast_one]
  have hlowconst (t : Fin T) :
      (∑ i : Fin m, if high t i = true then 0 else (q : ℝ)) =
        ((m - r : ℕ) : ℝ) * (q : ℝ) := by
    have hlowcount : lowSize (high t) = m - r := by
      have hcount := low_high_sizes (high t)
      rw [hh t] at hcount
      omega
    calc
      _ = (lowSize (high t) : ℝ) * (q : ℝ) := by
        simp [lowSize, Finset.sum_ite, Finset.sum_const, nsmul_eq_mul]
      _ = _ := by rw [hlowcount]
  have hlowsum (t : Fin T) :
      (∑ i : Fin m, if high t i = true then 0 else margin A t i) =
        ((m - r : ℕ) : ℝ) * (q : ℝ) := by
    have hsplit : mass A =
        (∑ i : Fin m, if high t i = true then margin A t i else 0) +
          (∑ i : Fin m, if high t i = true then 0 else margin A t i) := by
      rw [← sum_margins A t, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      by_cases hi : high t i = true <;> simp [hi]
    have hmassreal : mass A =
        (m : ℝ) * (q : ℝ) + (r : ℝ) := by
      rw [hmass]
      push_cast
      ring
    have hHreal : (finiteGHH r q : ℝ) =
        (r : ℝ) * ((q : ℝ) + 1) := by
      simp [finiteGHH, Nat.cast_mul, Nat.cast_add]
    have hml : (m : ℝ) = ((m - r : ℕ) : ℝ) + (r : ℝ) := by
      exact_mod_cast (Nat.sub_add_cancel hrm.le).symm
    rw [hhighsum t] at hsplit
    nlinarith only [hsplit, hmassreal, hHreal, hml]
  intro t i
  by_cases hi : high t i = true
  · have hpoint (j : Fin m) :
        (if high t j = true then (q : ℝ) + 1 else 0) ≤
          (if high t j = true then margin A t j else 0) := by
      by_cases hj : high t j = true
      · simpa [hj] using hhighge t j hj
      · simp [hj]
    have heqsum :
        (∑ j : Fin m, if high t j = true then (q : ℝ) + 1 else 0) =
          (∑ j : Fin m, if high t j = true then margin A t j else 0) :=
      (hhighconst t).trans (hhighsum t).symm
    have heq := (Finset.sum_eq_sum_iff_of_le
      (s := (Finset.univ : Finset (Fin m)))
      (fun j _ => hpoint j)).1 heqsum i (Finset.mem_univ _)
    simpa [hi] using heq.symm
  · have hpoint (j : Fin m) :
        (if high t j = true then 0 else margin A t j) ≤
          (if high t j = true then 0 else (q : ℝ)) := by
      by_cases hj : high t j = true
      · simp [hj]
      · simpa [hj] using hlowle t j hj
    have heqsum :
        (∑ j : Fin m, if high t j = true then 0 else margin A t j) =
          (∑ j : Fin m, if high t j = true then 0 else (q : ℝ)) :=
      (hlowsum t).trans (hlowconst t).symm
    have heq := (Finset.sum_eq_sum_iff_of_le
      (s := (Finset.univ : Finset (Fin m)))
      (fun j _ => hpoint j)).1 heqsum i (Finset.mem_univ _)
    simpa [hi] using heq

end DegreeSix.GeneralTensor
