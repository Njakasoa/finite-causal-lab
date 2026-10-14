import DegreeSix.GeneralTensorRowLayerCertificate
import DegreeSix.GeneralTensorPositiveStationarity
import DegreeSix.GeneralTensorGHMarginRigidity
import DegreeSix.GeneralTensorGHMinimizerEquality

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

/-- Exact total mass and high incidence determine the two finite GH layer
masses once strict chord equality has restricted support to `k/k+1`. -/
theorem finite_gh_row_layer_masses_of_support {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 0 < q)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hsupport : ∀ e,
      rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (hmass : mass A = ((m * q + r : ℕ) : ℝ))
    (hhighsum : ∀ t,
      (∑ i, if high t i = true then margin A t i else 0) =
        (finiteGHH r q : ℝ)) :
    rowLayerMass A high (finiteGHK m T r q) = (finiteGHA m T r q : ℝ) ∧
      rowLayerMass A high (finiteGHK m T r q + 1) = (finiteGHB m T r q : ℝ) := by
  have hsum : rowLayerMass A high (finiteGHK m T r q) +
      rowLayerMass A high (finiteGHK m T r q + 1) =
        ((m * q + r : ℕ) : ℝ) := by
    rw [← row_two_layer_mass A high (finiteGHK m T r q) hsupport]
    exact hmass
  have hinc : (finiteGHK m T r q : ℝ) *
      rowLayerMass A high (finiteGHK m T r q) +
      ((finiteGHK m T r q : ℝ) + 1) *
        rowLayerMass A high (finiteGHK m T r q + 1) =
          ((T * finiteGHH r q : ℕ) : ℝ) := by
    rw [← row_two_layer_moment A high (finiteGHK m T r q) hsupport,
      row_high_moment hT A high]
    simp_rw [hhighsum]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, Nat.cast_mul]
  have hab : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      ((m * q + r : ℕ) : ℝ) := by
    have h := finite_gh_mass_sum (T := T) (r := r) hm hq
    unfold finiteGHN at h
    exact_mod_cast h
  have hincAB : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        ((T * finiteGHH r q : ℕ) : ℝ) := by
    exact_mod_cast finite_gh_high_incidence (T := T) (r := r) hm hq
  have hdiffmass : rowLayerMass A high (finiteGHK m T r q) +
      rowLayerMass A high (finiteGHK m T r q + 1) =
        (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) := by
    rw [hsum, hab]
  have hdiffinc : (finiteGHK m T r q : ℝ) *
      rowLayerMass A high (finiteGHK m T r q) +
      ((finiteGHK m T r q : ℝ) + 1) *
        rowLayerMass A high (finiteGHK m T r q + 1) =
      (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) := by
    rw [hinc, hincAB]
  have hmul := congrArg (fun x : ℝ => (finiteGHK m T r q : ℝ) * x) hdiffmass
  have hb : rowLayerMass A high (finiteGHK m T r q + 1) =
      (finiteGHB m T r q : ℝ) := by nlinarith [hdiffinc, hmul]
  exact ⟨by linarith [hdiffmass, hb], hb⟩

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

/-- Equal total margins and a common positive stationary potential force
both layer degrees to agree between any two states on the same side. -/
theorem row_layer_degrees_constant_on_side {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    (hmargin : ∀ t i,
      margin A t i = if high t i = true then (q : ℝ) + 1 else (q : ℝ))
    {z : ℝ} (hz : 1 < z)
    (hmax : evaluate A (rowScalarPotential high z) = norm A)
    (t s : Fin T) (i j : Fin m) (hside : high t i = high s j) :
    rowLayerMargin A high k t i = rowLayerMargin A high k s j ∧
      rowLayerMargin A high (k + 1) t i =
        rowLayerMargin A high (k + 1) s j := by
  have heq := row_layer_stationary_equations hm hT hrm A hA high hh k
    hsupport (lt_trans zero_lt_one hz) hmax
  have hsum :
      rowLayerMargin A high k t i + rowLayerMargin A high (k + 1) t i =
        rowLayerMargin A high k s j + rowLayerMargin A high (k + 1) s j := by
    rw [← row_two_layer_margin A high k hsupport t i,
      ← row_two_layer_margin A high k hsupport s j,
      hmargin t i, hmargin s j, hside]
  have hweighted :
      rowLayerMargin A high k t i * z ^ k +
        rowLayerMargin A high (k + 1) t i * z ^ (k + 1) =
      rowLayerMargin A high k s j * z ^ k +
        rowLayerMargin A high (k + 1) s j * z ^ (k + 1) := by
    rw [heq t i, heq s j, hside]
  have hzpow : 0 < z ^ k := pow_pos (lt_trans zero_lt_one hz) k
  have hzne : z ^ (k + 1) - z ^ k ≠ 0 := by
    rw [pow_succ]
    nlinarith
  have hprod : (z ^ (k + 1) - z ^ k) *
      (rowLayerMargin A high (k + 1) t i -
        rowLayerMargin A high (k + 1) s j) = 0 := by
    calc
      _ = (rowLayerMargin A high k t i * z ^ k +
            rowLayerMargin A high (k + 1) t i * z ^ (k + 1)) -
          (rowLayerMargin A high k s j * z ^ k +
            rowLayerMargin A high (k + 1) s j * z ^ (k + 1)) -
          z ^ k * ((rowLayerMargin A high k t i +
              rowLayerMargin A high (k + 1) t i) -
            (rowLayerMargin A high k s j +
              rowLayerMargin A high (k + 1) s j)) := by ring
      _ = 0 := by rw [hweighted, hsum]; ring
  have hupper : rowLayerMargin A high (k + 1) t i =
      rowLayerMargin A high (k + 1) s j := by
    have h := (mul_eq_zero.mp hprod).resolve_left hzne
    exact sub_eq_zero.mp h
  exact ⟨by linarith, hupper⟩

theorem row_layer_low_degree_of_constant {m T r : ℕ}
    (hT : 0 < T) (hrm : r < m)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (j : ℕ)
    (t : Fin T) (i : Fin m) (_hi : high t i ≠ true)
    (hconst : ∀ s v, high s v ≠ true →
      rowLayerMargin A high j s v = rowLayerMargin A high j t i) :
    rowLayerMargin A high j t i =
      ((T : ℝ) - (j : ℝ)) * rowLayerMass A high j /
        ((T : ℝ) * ((m - r : ℕ) : ℝ)) := by
  have hlow (s : Fin T) : lowSize (high s) = m - r := by
    have hs := low_high_sizes (high s)
    rw [hh s] at hs
    omega
  have hrow (s : Fin T) :
      (∑ v, if high s v = true then 0 else rowLayerMargin A high j s v) =
        ((m - r : ℕ) : ℝ) * rowLayerMargin A high j t i := by
    calc
      _ = ∑ v : Fin m, if high s v = true then 0 else
          rowLayerMargin A high j t i := by
            apply Finset.sum_congr rfl
            intro v _
            by_cases hv : high s v = true
            · simp [hv]
            · simp [hv, hconst s v hv]
      _ = _ := by
        simp [lowSize, Finset.sum_ite, Finset.sum_const,
          nsmul_eq_mul, ← hlow s]
  have hagg := row_layer_low_incidence hT A high j
  simp_rw [hrow] at hagg
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul] at hagg
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (((m - r : ℕ) : ℝ)) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (Nat.sub_pos_of_lt hrm)
  apply (eq_div_iff (mul_ne_zero hTne hlne)).mpr
  nlinarith [hagg]

theorem row_layer_high_degree_of_constant {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (j : ℕ)
    (t : Fin T) (i : Fin m) (_hi : high t i = true)
    (hconst : ∀ s v, high s v = true →
      rowLayerMargin A high j s v = rowLayerMargin A high j t i) :
    rowLayerMargin A high j t i =
      (j : ℝ) * rowLayerMass A high j / ((T : ℝ) * (r : ℝ)) := by
  have hrow (s : Fin T) :
      (∑ v, if high s v = true then rowLayerMargin A high j s v else 0) =
        (r : ℝ) * rowLayerMargin A high j t i := by
    calc
      _ = ∑ v : Fin m, if high s v = true then
          rowLayerMargin A high j t i else 0 := by
            apply Finset.sum_congr rfl
            intro v _
            by_cases hv : high s v = true
            · simp [hv, hconst s v hv]
            · simp [hv]
      _ = _ := by
        simp [highSize, Finset.sum_ite, Finset.sum_const,
          nsmul_eq_mul, ← hh s]
  have hagg := row_layer_high_incidence hT A high j
  simp_rw [hrow] at hagg
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul] at hagg
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  apply (eq_div_iff (mul_ne_zero hTne hrne)).mpr
  nlinarith [hagg]

/-- The four GH layer degrees are necessary once a positive row potential
maximizes and the total margins on each side are balanced. No symmetry of
the tensor or common high set across modes is imposed. -/
theorem row_two_layer_degrees_of_stationary {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    (a b : ℝ) (ha : rowLayerMass A high k = a)
    (hb : rowLayerMass A high (k + 1) = b)
    (hmargin : ∀ t i,
      margin A t i = if high t i = true then (q : ℝ) + 1 else (q : ℝ))
    {z : ℝ} (hz : 1 < z)
    (hmax : evaluate A (rowScalarPotential high z) = norm A) :
    (∀ t i, high t i ≠ true →
      rowLayerMargin A high k t i =
        ((T : ℝ) - (k : ℝ)) * a /
          ((T : ℝ) * ((m - r : ℕ) : ℝ))) ∧
    (∀ t i, high t i ≠ true →
      rowLayerMargin A high (k + 1) t i =
        ((T : ℝ) - (k : ℝ) - 1) * b /
          ((T : ℝ) * ((m - r : ℕ) : ℝ))) ∧
    (∀ t i, high t i = true →
      rowLayerMargin A high k t i =
        (k : ℝ) * a / ((T : ℝ) * (r : ℝ))) ∧
    (∀ t i, high t i = true →
      rowLayerMargin A high (k + 1) t i =
        ((k : ℝ) + 1) * b / ((T : ℝ) * (r : ℝ))) := by
  have hconst (t s : Fin T) (i j : Fin m)
      (hside : high t i = high s j) :=
    row_layer_degrees_constant_on_side hm hT hrm.le A hA high hh k
      hsupport hmargin hz hmax t s i j hside
  have hlow_side (t s : Fin T) (i j : Fin m)
      (hi : high t i ≠ true) (hj : high s j ≠ true) :
      high s j = high t i := by
    cases h1 : high s j <;> cases h2 : high t i <;> simp_all
  have hhigh_side (t s : Fin T) (i j : Fin m)
      (hi : high t i = true) (hj : high s j = true) :
      high s j = high t i := by rw [hi, hj]
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro t i hi
    have hc : ∀ s v, high s v ≠ true →
        rowLayerMargin A high k s v = rowLayerMargin A high k t i := by
      intro s v hv
      exact (hconst s t v i (hlow_side t s i v hi hv)).1
    have h := row_layer_low_degree_of_constant hT hrm A high hh k t i hi hc
    rw [ha] at h
    exact h
  · intro t i hi
    have hc : ∀ s v, high s v ≠ true →
        rowLayerMargin A high (k + 1) s v =
          rowLayerMargin A high (k + 1) t i := by
      intro s v hv
      exact (hconst s t v i (hlow_side t s i v hi hv)).2
    have h := row_layer_low_degree_of_constant hT hrm A high hh (k + 1) t i hi hc
    rw [hb] at h
    convert h using 1
    push_cast
    ring
  · intro t i hi
    have hc : ∀ s v, high s v = true →
        rowLayerMargin A high k s v = rowLayerMargin A high k t i := by
      intro s v hv
      exact (hconst s t v i (hhigh_side t s i v hi hv)).1
    have h := row_layer_high_degree_of_constant hT hr A high hh k t i hi hc
    rw [ha] at h
    exact h
  · intro t i hi
    have hc : ∀ s v, high s v = true →
        rowLayerMargin A high (k + 1) s v =
          rowLayerMargin A high (k + 1) t i := by
      intro s v hv
      exact (hconst s t v i (hhigh_side t s i v hi hv)).2
    have h := row_layer_high_degree_of_constant hT hr A high hh (k + 1) t i hi hc
    rw [hb] at h
    convert h using 1
    push_cast
    ring

/-- GH.1 layer conditions with independently chosen high states in every
mode. The witness includes real nonnegativity; no symmetry is required. -/
def finiteGHRowLayerProfile (m T r q : ℕ) (A : RealTensor m T) : Prop :=
  ∃ high : Fin T → Fin m → Bool,
    (∀ e, 0 ≤ A e) ∧
    (∀ t, highSize (high t) = r) ∧
    (∀ t i, margin A t i =
      if high t i = true then (q : ℝ) + 1 else (q : ℝ)) ∧
    (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
    rowLayerMass A high (finiteGHK m T r q) = (finiteGHA m T r q : ℝ) ∧
    rowLayerMass A high (finiteGHK m T r q + 1) = (finiteGHB m T r q : ℝ) ∧
    (∀ t i, high t i ≠ true →
      rowLayerMargin A high (finiteGHK m T r q) t i =
        ((T : ℝ) - (finiteGHK m T r q : ℝ)) *
          (finiteGHA m T r q : ℝ) /
            ((T : ℝ) * ((m - r : ℕ) : ℝ))) ∧
    (∀ t i, high t i ≠ true →
      rowLayerMargin A high (finiteGHK m T r q + 1) t i =
        ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
          (finiteGHB m T r q : ℝ) /
            ((T : ℝ) * ((m - r : ℕ) : ℝ))) ∧
    (∀ t i, high t i = true →
      rowLayerMargin A high (finiteGHK m T r q) t i =
        (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ))) ∧
    (∀ t i, high t i = true →
      rowLayerMargin A high (finiteGHK m T r q + 1) t i =
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ)))

/-- Every tensor satisfying the explicit row-layer profile is a genuine
global minimizer of the real integer-margin relaxation. -/
theorem finite_gh_row_layer_profile_sufficient {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hprofile : finiteGHRowLayerProfile m T r q A) :
    A ∈ relaxedDomain m T q r ∧
      norm A = relaxedMinimum m T q r := by
  obtain ⟨high, hA, hh, hmargin, hsupport, ha, hb,
    hlo0, hlo1, hhi0, hhi1⟩ := hprofile
  obtain ⟨_, _, _, _, hmem, _, heq⟩ := finite_gh_row_layer_certificate
    hm hT hq hr hrm A hA high hh hsupport ha hb
    hlo0 hlo1 hhi0 hhi1 hmargin
  exact ⟨hmem, heq.symm⟩

/-- Every genuine minimizer of the integer-margin real relaxation has the
explicit two-layer GH profile in its own coordinates. -/
theorem finite_gh_row_layer_profile_necessary {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hmem : A ∈ relaxedDomain m T q r)
    (hemin : norm A = relaxedMinimum m T q r) :
    finiteGHRowLayerProfile m T r q A := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  obtain ⟨hA, hmass, _⟩ := (relaxed_iff_integer_margins m T q r A).mp hmem
  obtain ⟨high, z, hh, hz, _, _, hhighsum, hsupport, hmax⟩ :=
    all_relaxed_minimizers_scalar_structure hm hT hq hr hrm A hmem hemin
  have hhighsum' : ∀ t,
      (∑ i, if high t i = true then margin A t i else 0) =
        (finiteGHH r q : ℝ) := by
    intro t
    simpa only [rowHighGroupMass, finiteGHH] using hhighsum t
  have hmargin := finite_gh_minimizer_margin_rigidity
    hm hT hq hr hrm A hmem high hh hsupport hhighsum' hz hmax hemin
  obtain ⟨ha, hb⟩ := finite_gh_row_layer_masses_of_support
    hm0 hT0 hq0 A high hsupport hmass hhighsum'
  obtain ⟨hlo0, hlo1, hhi0, hhi1⟩ := row_two_layer_degrees_of_stationary
    hm0 hT0 hr hrm A hA high hh (finiteGHK m T r q) hsupport
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
    ha hb hmargin hz hmax
  exact ⟨high, hA, hh, hmargin, hsupport, ha, hb,
    hlo0, hlo1, hhi0, hhi1⟩

/-- Complete row-layer characterization of all minimizers in the real
nonnegative relaxation with natural-number margins, for every `q ≥ 1`. -/
theorem finite_gh_all_relaxed_minimizers_iff {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) (A : RealTensor m T) :
    (A ∈ relaxedDomain m T q r ∧ norm A = relaxedMinimum m T q r) ↔
      finiteGHRowLayerProfile m T r q A := by
  constructor
  · rintro ⟨hmem, hemin⟩
    exact finite_gh_row_layer_profile_necessary hm hT hq hr hrm A hmem hemin
  · intro hprofile
    exact finite_gh_row_layer_profile_sufficient hm hT hq hr hrm A hprofile

end DegreeSix.GeneralTensor
