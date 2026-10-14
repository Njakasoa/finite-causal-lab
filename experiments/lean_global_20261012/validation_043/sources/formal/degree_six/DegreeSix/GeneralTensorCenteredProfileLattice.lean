import DegreeSix.GeneralTensorGHIntegerArithmetic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG

/-- A fixed denominator for both low and high GH layer degrees. It depends
only on the format, and need not be the least common denominator. -/
def centeredLayerScale (m T r : ℕ) : ℕ := T * r * (m-r)

/-- Finite-q GH lower-layer degree on either side of a mode-dependent high set. -/
def ghLowerLayerDegree (m T r q : ℕ)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) : ℝ :=
  if high t i = true then
    (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
      ((T : ℝ) * (r : ℝ))
  else
    ((T - finiteGHK m T r q : ℕ) : ℝ) * (finiteGHA m T r q : ℝ) /
      ((T : ℝ) * ((m-r : ℕ) : ℝ))

/-- The upper GH degree in the actual adjacent layer, for each side. -/
def ghUpperLayerDegree (m T r q : ℕ)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) : ℝ :=
  if high t i = true then
    ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) /
      ((T : ℝ) * (r : ℝ))
  else
    ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
      (finiteGHB m T r q : ℝ) /
      ((T : ℝ) * ((m-r : ℕ) : ℝ))

theorem gh_upper_layer_degree_eq_complement {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 0 < q)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool) (t : Fin T) (i : Fin m) :
    ghUpperLayerDegree m T r q high t i =
      (if high t i = true then (q : ℝ) + 1 else (q : ℝ)) -
        ghLowerLayerDegree m T r q high t i := by
  have hk : finiteGHK m T r q ≤ T :=
    (finite_gh_k_lt hT hm hrm hq).le
  by_cases hi : high t i = true
  · have h := (finite_gh_total_margin_formulas hm hT hq hr hrm).2
    simp only [ghUpperLayerDegree, ghLowerLayerDegree, hi, ite_true]
    linarith
  · have h := (finite_gh_total_margin_formulas hm hT hq hr hrm).1
    rw [low_size_real hrm] at h
    simp only [ghUpperLayerDegree, ghLowerLayerDegree, hi]
    simp only [Bool.false_eq_true, ite_false]
    rw [Nat.cast_sub hk, Nat.cast_sub hrm.le]
    linarith

/-- The actual lower-layer degree minus its GH value, for a separately
oriented high set in each mode. -/
def centeredLayerDeviation {m T : ℕ} (r q : ℕ)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) : ℝ :=
  rowLayerMargin (integerToReal A) high (finiteGHK m T r q) t i -
    ghLowerLayerDegree m T r q high t i

/-- Upper-layer deviation, with the GH upper degree written as the
prescribed total margin minus the GH lower degree. -/
def centeredUpperLayerDeviation {m T : ℕ} (r q : ℕ)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) : ℝ :=
  rowLayerMargin (integerToReal A) high (finiteGHK m T r q + 1) t i -
    ((if high t i = true then (q : ℝ) + 1 else (q : ℝ)) -
      ghLowerLayerDegree m T r q high t i)

/-- The integer numerator of the centered lower-layer profile. All three
terms are natural counts or GH finite-q masses. -/
def centeredLayerNumerator {m T : ℕ} (r q : ℕ)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool) :
    Fin T → Fin m → ℤ :=
  fun t i =>
    (centeredLayerScale m T r : ℤ) *
      (naturalRowLayerMargin A high (finiteGHK m T r q) t i : ℤ) -
    (if high t i = true then
      ((m-r : ℕ) : ℤ) * (finiteGHK m T r q : ℤ) * (finiteGHA m T r q : ℤ)
    else
      (r : ℤ) * ((T-finiteGHK m T r q : ℕ) : ℤ) *
        (finiteGHA m T r q : ℤ))

theorem centered_layer_scale_pos {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m) :
    0 < centeredLayerScale m T r := by
  unfold centeredLayerScale
  exact Nat.mul_pos (Nat.mul_pos hT hr) (Nat.sub_pos_of_lt hrm)

/-- Exact fixed-denominator identity for genuine natural tensor degrees.
The high set may vary independently with the mode. -/
theorem centered_layer_numerator_cast {m T r q : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) :
    (centeredLayerNumerator r q A high t i : ℝ) =
      (centeredLayerScale m T r : ℝ) *
        centeredLayerDeviation r q A high t i := by
  let k := finiteGHK m T r q
  let a := finiteGHA m T r q
  let d := naturalRowLayerMargin A high k t i
  have hT0 : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hr0 : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hl0 : ((m-r : ℕ) : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (Nat.sub_pos_of_lt hrm)
  unfold centeredLayerDeviation ghLowerLayerDegree
  rw [integer_to_real_row_layer_margin]
  by_cases hi : high t i = true
  · simp only [centeredLayerNumerator, centeredLayerScale, hi, ite_true,
      Int.cast_sub, Int.cast_mul, Int.cast_natCast, Nat.cast_mul]
    field_simp
  · simp only [centeredLayerNumerator, centeredLayerScale, hi,
      Int.cast_sub, Int.cast_mul, Int.cast_natCast, Nat.cast_mul]
    simp only [Bool.false_eq_true, ite_false]
    simp only [Int.cast_mul, Int.cast_natCast]
    field_simp

theorem centered_layer_deviation_eq_div {m T r q : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (t : Fin T) (i : Fin m) :
    centeredLayerDeviation r q A high t i =
      (centeredLayerNumerator r q A high t i : ℝ) /
        (centeredLayerScale m T r : ℝ) := by
  have hL : (centeredLayerScale m T r : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (centered_layer_scale_pos hT hr hrm)
  rw [centered_layer_numerator_cast hT hr hrm]
  field_simp

/-- With exact natural margins and only the two adjacent layers, the upper
degree deviation is the negative of the lower one, coordinate by coordinate. -/
theorem centered_upper_layer_deviation_eq_neg {m T r q : ℕ}
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q + 1 else q)
    (t : Fin T) (i : Fin m) :
    centeredUpperLayerDeviation r q A high t i =
      -centeredLayerDeviation r q A high t i := by
  have hsreal : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 →
      integerToReal A e = 0 := by
    intro e hk hk1
    simp [integerToReal, hsupport e hk hk1]
  have hsum := row_two_layer_margin (integerToReal A) high
    (finiteGHK m T r q) hsreal t i
  rw [integer_to_real_margin, hmargin t i] at hsum
  unfold centeredUpperLayerDeviation centeredLayerDeviation
  by_cases hi : high t i = true
  · simp only [hi, ite_true, Nat.cast_add, Nat.cast_one] at hsum ⊢
    linarith
  · simp only [hi] at hsum ⊢
    simp only [Bool.false_eq_true, ite_false] at hsum ⊢
    linarith

/-- The same identity using the four standard GH degree formulas. -/
theorem gh_upper_layer_deviation_eq_neg {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 0 < q)
    (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q + 1 else q)
    (t : Fin T) (i : Fin m) :
    rowLayerMargin (integerToReal A) high (finiteGHK m T r q + 1) t i -
      ghUpperLayerDegree m T r q high t i =
        -centeredLayerDeviation r q A high t i := by
  rw [gh_upper_layer_degree_eq_complement hm hT hq hr hrm]
  exact centered_upper_layer_deviation_eq_neg A high hsupport hmargin t i

/-- The GH lower degrees add up to their lower-layer mass in each mode,
even when the high set is chosen independently for each mode. -/
theorem gh_lower_layer_degree_sum {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 0 < q)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (t : Fin T) :
    (∑ i, ghLowerLayerDegree m T r q high t i) =
      (finiteGHA m T r q : ℝ) := by
  have hk : finiteGHK m T r q ≤ T :=
    (finite_gh_k_lt hT hm hrm hq).le
  have hlow : lowSize (high t) = m-r := by
    have hs := low_high_sizes (high t)
    rw [hh t] at hs
    omega
  have hsum : (∑ i, ghLowerLayerDegree m T r q high t i) =
      (highSize (high t) : ℝ) *
        ((finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ))) +
      (lowSize (high t) : ℝ) *
        (((T - finiteGHK m T r q : ℕ) : ℝ) *
          (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * ((m-r : ℕ) : ℝ))) := by
    simp [ghLowerLayerDegree, highSize, lowSize, Finset.sum_ite,
      Finset.sum_const, nsmul_eq_mul]
  rw [hsum, hh t, hlow, Nat.cast_sub hk]
  have hT0 : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hr0 : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hl0 : ((m-r : ℕ) : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (Nat.sub_pos_of_lt hrm)
  field_simp
  ring

/-- Once the genuine lower-layer mass is the GH mass, the centered degree
deviations sum to zero separately in every mode. -/
theorem centered_layer_deviation_sum_zero {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 0 < q)
    (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmass : rowLayerMass (integerToReal A) high
      (finiteGHK m T r q) = (finiteGHA m T r q : ℝ))
    (t : Fin T) :
    (∑ i, centeredLayerDeviation r q A high t i) = 0 := by
  simp only [centeredLayerDeviation, Finset.sum_sub_distrib]
  rw [row_layer_margin_sum, hmass,
    gh_lower_layer_degree_sum hm hT hq hr hrm high hh t]
  ring

end DegreeSix.GeneralTensor
