import DegreeSix.GeneralTensorGHMinimizers

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- A layer degree of a natural tensor, before casting to the real relaxation. -/
def naturalRowLayerMargin {m T : ℕ} (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) : ℕ :=
  ∑ e, if rowHighCount high e = j then (if e t = i then A e else 0) else 0

theorem integer_to_real_row_layer_margin {m T : ℕ} (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin (integerToReal A) high j t i =
      (naturalRowLayerMargin A high j t i : ℝ) := by
  simp only [rowLayerMargin, naturalRowLayerMargin, integerToReal,
    Nat.cast_sum, Nat.cast_ite, Nat.cast_zero]

private theorem dvd_of_real_degree (d n c : ℕ) (hd : 0 < d)
    (h : (c : ℝ) = (n : ℝ) / (d : ℝ)) : d ∣ n := by
  have hd0 : (d : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hd
  have hr : (c : ℝ) * (d : ℝ) = (n : ℝ) := (eq_div_iff hd0).mp h
  have hn : c * d = n := by exact_mod_cast hr
  exact ⟨c, by simpa [Nat.mul_comm] using hn.symm⟩

private theorem exists_high_state {m T r : ℕ} (hr : 0 < r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (t : Fin T) :
    ∃ i : Fin m, high t i = true := by
  have hp : 0 < (Finset.univ.filter (fun i : Fin m => high t i = true)).card := by
    change 0 < highSize (high t)
    rw [hh t]
    exact hr
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hp
  exact ⟨i, (Finset.mem_filter.mp hi).2⟩

private theorem exists_low_state {m T r : ℕ} (hrm : r < m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (t : Fin T) :
    ∃ i : Fin m, high t i ≠ true := by
  have hs : lowSize (high t) = m - r := by
    have hc := low_high_sizes (high t)
    rw [hh t] at hc
    omega
  have hp : 0 < (Finset.univ.filter (fun i : Fin m => high t i ≠ true)).card := by
    change 0 < lowSize (high t)
    rw [hs]
    omega
  obtain ⟨i, hi⟩ := Finset.card_pos.mp hp
  exact ⟨i, (Finset.mem_filter.mp hi).2⟩

/-- The two arithmetic conditions in GH.5, stated with the finite Euclidean
    masses; the upper-layer conditions follow from these. -/
def finiteGHIntegerCriterion (m T r q : ℕ) : Prop :=
  T * r ∣ finiteGHK m T r q * finiteGHA m T r q ∧
    T * (m-r) ∣ (T - finiteGHK m T r q) * finiteGHA m T r q

/-- GH.5 divisibilities forced by any natural-cell tensor attaining the
    real integer-margin minimum, without assuming a layer profile. -/
theorem finite_gh_integer_minimizer_divisibilities {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T)
    (hmem : integerToReal A ∈ relaxedDomain m T q r)
    (hemin : norm (integerToReal A) = relaxedMinimum m T q r) :
    finiteGHIntegerCriterion m T r q := by
  obtain ⟨high, _, hh, _, _, _, _, hlo0, _, hhi0, _⟩ :=
    finite_gh_row_layer_profile_necessary hm hT hq hr hrm
      (integerToReal A) hmem hemin
  let t : Fin T := ⟨0, by omega⟩
  obtain ⟨iH, hiH⟩ := exists_high_state hr high hh t
  obtain ⟨iL, hiL⟩ := exists_low_state hrm high hh t
  have htr : 0 < T * r := Nat.mul_pos (by omega) hr
  have htl : 0 < T * (m-r) := Nat.mul_pos (by omega) (Nat.sub_pos_of_lt hrm)
  have hk : finiteGHK m T r q ≤ T :=
    (finite_gh_k_lt (by omega : 0 < T) (by omega : 0 < m)
      hrm (by omega : 0 < q)).le
  change (T * r ∣ finiteGHK m T r q * finiteGHA m T r q) ∧
    (T * (m-r) ∣ (T - finiteGHK m T r q) * finiteGHA m T r q)
  constructor
  · have h := hhi0 t iH hiH
    rw [integer_to_real_row_layer_margin] at h
    have h' : (naturalRowLayerMargin A high (finiteGHK m T r q) t iH : ℝ) =
        (finiteGHK m T r q * finiteGHA m T r q : ℕ) /
          (T * r : ℕ) := by
      simpa only [Nat.cast_mul] using h
    exact dvd_of_real_degree (T*r) (finiteGHK m T r q * finiteGHA m T r q)
      (naturalRowLayerMargin A high (finiteGHK m T r q) t iH) htr h'
  · have h := hlo0 t iL hiL
    rw [integer_to_real_row_layer_margin] at h
    have h' : (naturalRowLayerMargin A high (finiteGHK m T r q) t iL : ℝ) =
        ((T - finiteGHK m T r q) * finiteGHA m T r q : ℕ) /
          (T * (m-r) : ℕ) := by
      simpa only [Nat.cast_mul, Nat.cast_sub hk, Nat.cast_sub hrm.le] using h
    exact dvd_of_real_degree (T*(m-r))
      ((T-finiteGHK m T r q)*finiteGHA m T r q)
      (naturalRowLayerMargin A high (finiteGHK m T r q) t iL) htl h'

/-- The same obstruction stated on the natural-cell domain itself. -/
theorem finite_gh_integer_attainment_necessary {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (hA : A ∈ integerDomain m T q r)
    (hnorm : norm (integerToReal A) = relaxedMinimum m T q r) :
    finiteGHIntegerCriterion m T r q := by
  exact finite_gh_integer_minimizer_divisibilities hm hT hq hr hrm A
    (cast_integer_mem_relaxed hA) hnorm

end DegreeSix.GeneralTensor
