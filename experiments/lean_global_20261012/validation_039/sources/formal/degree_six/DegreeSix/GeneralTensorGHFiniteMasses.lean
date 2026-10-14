import DegreeSix.GeneralTensorGHMasses

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

open DegreeSix.GeneralPopulation.IG

/-- Total finite-q mass in the GH.1 profile. -/
def finiteGHN (m r q : ℕ) : ℕ := m * q + r

/-- Total high-coordinate incidence per mode, summed over all modes. -/
def finiteGHH (r q : ℕ) : ℕ := r * (q + 1)

/-- Lower adjacent layer index from exact Euclidean division. -/
def finiteGHK (m T r q : ℕ) : ℕ :=
  T * finiteGHH r q / finiteGHN m r q

/-- Upper-layer mass, possibly zero. -/
def finiteGHB (m T r q : ℕ) : ℕ :=
  T * finiteGHH r q % finiteGHN m r q

/-- Lower-layer mass. -/
def finiteGHA (m T r q : ℕ) : ℕ :=
  finiteGHN m r q - finiteGHB m T r q

theorem finite_gh_n_pos {m r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    0 < finiteGHN m r q := by
  unfold finiteGHN
  have hmq : 0 < m * q := Nat.mul_pos hm hq
  omega

theorem finite_gh_H_lt_n {m r q : ℕ} (hrm : r < m) (hq : 0 < q) :
    finiteGHH r q < finiteGHN m r q := by
  have hmul : r * q < m * q := Nat.mul_lt_mul_of_pos_right hrm hq
  unfold finiteGHH finiteGHN
  nlinarith

theorem finite_gh_k_lt {m T r q : ℕ} (hT : 0 < T)
    (hm : 0 < m) (hrm : r < m) (hq : 0 < q) :
    finiteGHK m T r q < T := by
  have hn := finite_gh_n_pos (r := r) hm hq
  have hH := finite_gh_H_lt_n hrm hq
  unfold finiteGHK
  exact (Nat.div_lt_iff_lt_mul hn).mpr
    (Nat.mul_lt_mul_of_pos_left hH hT)

theorem finite_gh_b_lt_n {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    finiteGHB m T r q < finiteGHN m r q := by
  exact Nat.mod_lt _ (finite_gh_n_pos hm hq)

theorem finite_gh_a_pos {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    0 < finiteGHA m T r q := by
  exact Nat.sub_pos_of_lt (finite_gh_b_lt_n (T := T) (r := r) hm hq)

theorem finite_gh_mass_sum {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    finiteGHA m T r q + finiteGHB m T r q = finiteGHN m r q := by
  exact Nat.sub_add_cancel (finite_gh_b_lt_n (T := T) (r := r) hm hq).le

theorem finite_gh_high_incidence {m T r q : ℕ} (hm : 0 < m) (hq : 0 < q) :
    finiteGHK m T r q * finiteGHA m T r q +
      (finiteGHK m T r q + 1) * finiteGHB m T r q =
        T * finiteGHH r q := by
  have hsum := finite_gh_mass_sum (T := T) (r := r) hm hq
  have hdiv : T * finiteGHH r q =
      finiteGHK m T r q * finiteGHN m r q + finiteGHB m T r q := by
    simpa [finiteGHK, finiteGHB, Nat.mul_comm] using
      (Nat.div_add_mod (T * finiteGHH r q) (finiteGHN m r q)).symm
  calc
    _ = finiteGHK m T r q *
          (finiteGHA m T r q + finiteGHB m T r q) +
          finiteGHB m T r q := by ring
    _ = finiteGHK m T r q * finiteGHN m r q + finiteGHB m T r q := by
      rw [hsum]
    _ = T * finiteGHH r q := hdiv.symm

/-- The exact GH.1 finite masses make the GH.4 polynomial strictly positive
    at the balanced point, even if the upper mass is zero. -/
theorem finite_gh_stationarity_one {m T r q : ℕ}
    (hm : 0 < m) (hq : 0 < q) (hrm : r < m) :
    ghStationarity T (finiteGHK m T r q)
      (DegreeSix.GeneralPopulation.IG.lowSize m r) r
      (finiteGHA m T r q) (finiteGHB m T r q) 1 =
        (T : ℝ) * (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) * (r : ℝ) := by
  have hsum : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    have h := finite_gh_mass_sum (T := T) (r := r) hm hq
    unfold finiteGHN at h
    exact_mod_cast h
  have hinc : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
    have h := finite_gh_high_incidence (T := T) (r := r) hm hq
    unfold finiteGHH at h
    have h' : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
          (T : ℝ) * ((r : ℝ) * ((q : ℝ) + 1)) := by exact_mod_cast h
    simpa only [mul_assoc] using h'
  unfold ghStationarity
  rw [low_size_real hrm]
  simp only [one_pow, mul_one]
  linear_combination (m : ℝ) * hinc - (T : ℝ) * (r : ℝ) * hsum

/-- A GH.4 root above one exists for every positive integer `q`; the
    zero-upper-mass case is included. -/
theorem finite_gh_root {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃ z : ℝ, 1 < z ∧
      ghStationarity T (finiteGHK m T r q)
        (DegreeSix.GeneralPopulation.IG.lowSize m r) r
        (finiteGHA m T r q) (finiteGHB m T r q) z = 0 := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hk := finite_gh_k_lt hT0 hm0 hrm hq0
  have hl := low_size_pos hrm
  have ha := finite_gh_a_pos (T := T) (r := r) hm0 hq0
  have hOne : 0 < ghStationarity T (finiteGHK m T r q)
      (DegreeSix.GeneralPopulation.IG.lowSize m r) r
      (finiteGHA m T r q) (finiteGHB m T r q) 1 := by
    rw [finite_gh_stationarity_one hm0 hq0 hrm]
    exact mul_pos (mul_pos (by exact_mod_cast hT0)
      (by exact_mod_cast hl)) (by exact_mod_cast hr)
  exact gh_root_exists_gt_one T (finiteGHK m T r q)
    (DegreeSix.GeneralPopulation.IG.lowSize m r) r
    (finiteGHA m T r q) (finiteGHB m T r q)
    hT hk hl hr ha hOne

/-- The GH layer degrees from Euclidean masses add to the prescribed
    finite-q margin on each side. No lower bound beyond `q>0` is used. -/
theorem finite_gh_total_margin_formulas {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 0 < q)
    (hr : 0 < r) (hrm : r < m) :
    (((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ)) /
        ((T : ℝ) * (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ)) +
      (((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
        (finiteGHB m T r q : ℝ)) /
        ((T : ℝ) * (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ)) =
        (q : ℝ) ∧
    ((finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ)) /
        ((T : ℝ) * (r : ℝ)) +
      (((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ)) /
        ((T : ℝ) * (r : ℝ)) = (q : ℝ) + 1 := by
  have hsum : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    have h := finite_gh_mass_sum (T := T) (r := r) hm hq
    unfold finiteGHN at h
    exact_mod_cast h
  have hinc : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
    have h := finite_gh_high_incidence (T := T) (r := r) hm hq
    unfold finiteGHH at h
    have h' : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
          (T : ℝ) * ((r : ℝ) * ((q : ℝ) + 1)) := by exact_mod_cast h
    simpa only [mul_assoc] using h'
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hlne : (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  constructor
  · rw [← add_div]
    apply (div_eq_iff (mul_ne_zero hTne hlne)).mpr
    rw [low_size_real hrm]
    linear_combination (T : ℝ) * hsum - hinc
  · rw [← add_div]
    apply (div_eq_iff (mul_ne_zero hTne hrne)).mpr
    linear_combination hinc

/-- The exact finite-q GH.1 reference for every `q≥1`: a binary partition,
    two natural CP layers (the upper one may be empty), an interior GH.4
    root, exact `q/q+1` coordinate margins, and the genuine multilinear
    tensor norm. No general relaxed-minimum assertion is part of this theorem. -/
theorem finite_gh_cp_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃ (high : Fin m → Bool) (z : ℝ) (A : RealTensor m T),
      highSize high = r ∧
      lowSize high = DegreeSix.GeneralPopulation.IG.lowSize m r ∧
      1 < z ∧
      ghStationarity T (finiteGHK m T r q)
        (DegreeSix.GeneralPopulation.IG.lowSize m r) r
        (finiteGHA m T r q) (finiteGHB m T r q) z = 0 ∧
      (∀ e, 0 ≤ A e) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      layerMass A high (finiteGHK m T r q) = (finiteGHA m T r q : ℝ) ∧
      layerMass A high (finiteGHK m T r q + 1) = (finiteGHB m T r q : ℝ) ∧
      (∀ t i, margin A t i = if high i = true then (q : ℝ) + 1 else (q : ℝ)) ∧
      norm A =
        ((finiteGHA m T r q : ℝ) * z ^ (finiteGHK m T r q) +
          (finiteGHB m T r q : ℝ) * z ^ (finiteGHK m T r q + 1)) /
          ((DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) + (r : ℝ) * z ^ T) := by
  obtain ⟨high, hhigh, hlow⟩ := exists_high_partition hrm.le
  obtain ⟨z, hz, hroot⟩ := finite_gh_root hm hT hq hr hrm
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hk := finite_gh_k_lt hT0 hm0 hrm hq0
  have hl0 : 0 < lowSize high := by rw [hlow]; exact low_size_pos hrm
  have hh0 : 0 < highSize high := by rw [hhigh]; exact hr
  have hstationary : (lowSize high : ℝ) *
      ((finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) * z) =
      (highSize high : ℝ) * z ^ T *
        (((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ) +
          ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
            (finiteGHB m T r q : ℝ) * z) := by
    rw [hlow, hhigh]
    exact sub_eq_zero.mp hroot
  obtain ⟨A, hA, hs, haA, hbA, hlo0, hlo1, hhi0, hhi1⟩ :=
    exists_real_two_layer_gh hT0 high hl0 hh0
      (finiteGHK m T r q) hk (finiteGHA m T r q) (finiteGHB m T r q)
  have hdegrees := finite_gh_total_margin_formulas hm0 hT0 hq0 hr hrm
  have hmargin : ∀ t i,
      margin A t i = if high i = true then (q : ℝ) + 1 else (q : ℝ) := by
    intro t i
    rw [margin_eq_two_layer_margins A high (finiteGHK m T r q) hs t i]
    by_cases hi : high i = true
    · rw [hhi0 t i hi, hhi1 t i hi, hhigh]
      simpa [hi] using hdegrees.2
    · rw [hlo0 t i hi, hlo1 t i hi, hlow]
      simpa [hi] using hdegrees.1
  have hnorm := two_layer_norm_eq_scalar hm0 hT0 A hA high hl0 hh0
    (finiteGHK m T r q) hs
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ) haA hbA
    hlo0 hlo1 hhi0 hhi1 (lt_trans (by norm_num : (0 : ℝ) < 1) hz) hstationary
  refine ⟨high, z, A, hhigh, hlow, hz, hroot, hA, hs,
    haA, hbA, hmargin, ?_⟩
  simpa only [hlow, hhigh] using hnorm

end DegreeSix.GeneralTensor
