import DegreeSix.GeneralIGIntegralDegrees
import DegreeSix.GeneralTensorGHRoot

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

open DegreeSix.GeneralPopulation.IG

/-- Both finite layer masses are strictly positive at the standard stable
    IG threshold. This also covers a zero layer remainder and the outer
    layer indices. -/
theorem finite_layer_masses_positive {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    0 < finiteLowerMass m T r q ∧ 0 < finiteUpperMass m T r q := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hh : (layerRemainder m T r : ℝ) + 1 ≤ (m : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt (layer_remainder_lt hm0)
  have hk : (layerIndex m T r : ℝ) + 1 ≤ (T : ℝ) := by
    exact_mod_cast Nat.succ_le_of_lt (layer_index_lt hm0 hT0 hrm)
  have hq' : 2 * (m : ℝ) * (T : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hr' : (r : ℝ) ≤ (m : ℝ) := by exact_mod_cast hrm.le
  have hm' : 0 < (m : ℝ) := by exact_mod_cast hm0
  have hT' : 0 < (T : ℝ) := by exact_mod_cast hT0
  have hr'' : 0 < (r : ℝ) := by exact_mod_cast hr
  have hq0 : 0 ≤ (q : ℝ) := Nat.cast_nonneg _
  have hmul : (q : ℝ) ≤ ((m : ℝ) - (layerRemainder m T r : ℝ)) * (q : ℝ) := by
    nlinarith [mul_nonneg (by linarith : 0 ≤ (m : ℝ) - (layerRemainder m T r : ℝ) - 1) hq0]
  have hoff : -((r : ℝ) * (T : ℝ)) ≤
      (r : ℝ) * ((layerIndex m T r : ℝ) + 1 - (T : ℝ)) := by
    nlinarith [mul_nonneg (le_of_lt hr'')
      (by positivity : 0 ≤ (layerIndex m T r : ℝ) + 1)]
  have hrt : (r : ℝ) * (T : ℝ) ≤ (m : ℝ) * (T : ℝ) :=
    mul_le_mul_of_nonneg_right hr' (le_of_lt hT')
  constructor
  · unfold finiteLowerMass
    nlinarith [mul_pos hm' hT']
  · unfold finiteUpperMass
    apply add_pos_of_nonneg_of_pos
    · positivity
    · exact mul_pos hr'' (by linarith)

/-- Natural witnesses of the two strictly positive GH layer masses. -/
theorem finite_layer_masses_positive_natural {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    ∃ a b : ℕ, 0 < a ∧ 0 < b ∧
      (a : ℝ) = finiteLowerMass m T r q ∧
      (b : ℝ) = finiteUpperMass m T r q ∧
      (a : ℝ) + (b : ℝ) = (m : ℝ) * (q : ℝ) + (r : ℝ) ∧
      (layerIndex m T r : ℝ) * (a : ℝ) +
        ((layerIndex m T r : ℝ) + 1) * (b : ℝ) =
          (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨a, b, ha, hb⟩ :=
    finite_layer_masses_natural hm0 hT0 hr hrm hq
  obtain ⟨ha0, hb0⟩ := finite_layer_masses_positive hm hT hr hrm hq
  have ha0' : 0 < a := by exact_mod_cast (show (0 : ℝ) < (a : ℝ) by rw [ha]; exact ha0)
  have hb0' : 0 < b := by exact_mod_cast (show (0 : ℝ) < (b : ℝ) by rw [hb]; exact hb0)
  refine ⟨a, b, ha0', hb0', ha, hb, ?_, ?_⟩
  · rw [ha, hb]
    exact finite_layer_mass_sum m T r q
  · rw [ha, hb]
    exact finite_high_incidence_identity m T r q

/-- The exact GH.4 value at the balanced amplitude is positive. The formula
    uses the finite-q mass sum and high-incidence identity, rather than a
    stationarity hypothesis or a limiting approximation. -/
theorem finite_ig_gh_stationarity_one {m T r q a b : ℕ}
    (hrm : r < m)
    (ha : (a : ℝ) = finiteLowerMass m T r q)
    (hb : (b : ℝ) = finiteUpperMass m T r q) :
    ghStationarity T (layerIndex m T r) (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b 1 =
      (T : ℝ) * (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) * (r : ℝ) := by
  have hsum : (a : ℝ) + (b : ℝ) = (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    rw [ha, hb]
    exact finite_layer_mass_sum m T r q
  have hinc : (layerIndex m T r : ℝ) * (a : ℝ) +
      ((layerIndex m T r : ℝ) + 1) * (b : ℝ) =
        (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
    rw [ha, hb]
    exact finite_high_incidence_identity m T r q
  unfold ghStationarity
  rw [low_size_real hrm]
  simp only [one_pow, mul_one]
  linear_combination (m : ℝ) * hinc - (T : ℝ) * (r : ℝ) * hsum

/-- Finite stable IG data supply a genuine GH.4 root above one, with
    strictly positive *natural* layer masses and their exact finite-q
    identities. No positive root or GH stationarity is assumed. -/
theorem finite_ig_gh_root {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    ∃ a b : ℕ, ∃ z : ℝ,
      0 < a ∧ 0 < b ∧
      (a : ℝ) = finiteLowerMass m T r q ∧
      (b : ℝ) = finiteUpperMass m T r q ∧
      1 < z ∧
      ghStationarity T (layerIndex m T r) (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b z = 0 ∧
      (a : ℝ) + (b : ℝ) = (m : ℝ) * (q : ℝ) + (r : ℝ) ∧
      (layerIndex m T r : ℝ) * (a : ℝ) +
        ((layerIndex m T r : ℝ) + 1) * (b : ℝ) =
          (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
  obtain ⟨a, b, ha0, hb0, ha, hb, hsum, hinc⟩ :=
    finite_layer_masses_positive_natural hm hT hr hrm hq
  have hk : layerIndex m T r < T :=
    layer_index_lt (by omega : 0 < m) (by omega : 0 < T) hrm
  have hl : 0 < DegreeSix.GeneralPopulation.IG.lowSize m r := low_size_pos hrm
  have hOne : 0 < ghStationarity T (layerIndex m T r)
      (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b 1 := by
    rw [finite_ig_gh_stationarity_one hrm ha hb]
    exact mul_pos (mul_pos (by exact_mod_cast (by omega : 0 < T))
      (by exact_mod_cast hl)) (by exact_mod_cast hr)
  obtain ⟨z, hz, hroot⟩ :=
    gh_root_exists_gt_one T (layerIndex m T r) (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b
      hT hk hl hr ha0 hOne
  exact ⟨a, b, z, ha0, hb0, ha, hb, hz, hroot, hsum, hinc⟩

/-- A concrete binary partition of the `m` states with exactly `r` high
    states. It supplies the finite type used by the CP realization theorem. -/
theorem exists_high_partition {m r : ℕ} (hrm : r ≤ m) :
    ∃ high : Fin m → Bool,
      highSize high = r ∧ lowSize high = DegreeSix.GeneralPopulation.IG.lowSize m r := by
  obtain ⟨s, -, hs⟩ :=
    Finset.exists_subset_card_eq (s := (Finset.univ : Finset (Fin m)))
      (n := r) (by simpa using hrm)
  let high : Fin m → Bool := fun i => decide (i ∈ s)
  have hhigh : highSize high = r := by
    have hf : (Finset.univ.filter (fun i : Fin m => high i = true)) = s := by
      ext i
      simp [high]
    simpa only [highSize, hf] using hs
  refine ⟨high, hhigh, ?_⟩
  have htotal := low_high_sizes high
  rw [hhigh] at htotal
  unfold DegreeSix.GeneralPopulation.IG.lowSize
  omega

/-- On two adjacent layers, every coordinate margin is the sum of its
    two layer margins. The support hypothesis is the actual tensor support. -/
theorem margin_eq_two_layer_margins {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (t : Fin T) (i : Fin m) :
    margin A t i = layerMargin A high k t i +
      layerMargin A high (k + 1) t i := by
  unfold margin layerMargin layerMass
  simp only [Finset.sum_filter, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hk : highCount high e = k
  · have hk1 : highCount high e ≠ k + 1 := by omega
    simp [hk]
  · by_cases hk1 : highCount high e = k + 1
    · simp [hk1]
    · simp [hk, hk1, hsupport e hk hk1]

/-- The four GH layer-degree formulas add to the prescribed IG margins.
    Both identities use the actual finite-q natural masses. -/
theorem finite_ig_total_margin_formulas {m T r q a b : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (ha : (a : ℝ) = finiteLowerMass m T r q)
    (hb : (b : ℝ) = finiteUpperMass m T r q) :
    (((T : ℝ) - (layerIndex m T r : ℝ)) * (a : ℝ)) /
        ((T : ℝ) * (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ)) +
      (((T : ℝ) - (layerIndex m T r : ℝ) - 1) * (b : ℝ)) /
        ((T : ℝ) * (DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ)) =
        (q : ℝ) ∧
    ((layerIndex m T r : ℝ) * (a : ℝ)) /
        ((T : ℝ) * (r : ℝ)) +
      (((layerIndex m T r : ℝ) + 1) * (b : ℝ)) /
        ((T : ℝ) * (r : ℝ)) = (q : ℝ) + 1 := by
  have hsum : (a : ℝ) + (b : ℝ) = (m : ℝ) * (q : ℝ) + (r : ℝ) := by
    rw [ha, hb]
    exact finite_layer_mass_sum m T r q
  have hinc : (layerIndex m T r : ℝ) * (a : ℝ) +
      ((layerIndex m T r : ℝ) + 1) * (b : ℝ) =
        (T : ℝ) * (r : ℝ) * ((q : ℝ) + 1) := by
    rw [ha, hb]
    exact finite_high_incidence_identity m T r q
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

/-- A true finite-q GH reference: natural CP layer counts are scaled to a
    nonnegative real tensor, GH.4 supplies its positive scalar optimizer,
    and every state margin is exactly `q` or `q+1`. This is a reference
    construction; it does not identify the global relaxed minimum. -/
theorem finite_ig_gh_cp_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    ∃ (high : Fin m → Bool) (a b : ℕ) (z : ℝ) (A : RealTensor m T),
      highSize high = r ∧
      lowSize high = DegreeSix.GeneralPopulation.IG.lowSize m r ∧
      0 < a ∧ 0 < b ∧
      (a : ℝ) = finiteLowerMass m T r q ∧
      (b : ℝ) = finiteUpperMass m T r q ∧
      1 < z ∧
      ghStationarity T (layerIndex m T r)
        (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b z = 0 ∧
      (∀ e, 0 ≤ A e) ∧
      (∀ e, highCount high e ≠ layerIndex m T r →
        highCount high e ≠ layerIndex m T r + 1 → A e = 0) ∧
      layerMass A high (layerIndex m T r) = (a : ℝ) ∧
      layerMass A high (layerIndex m T r + 1) = (b : ℝ) ∧
      (∀ t i, margin A t i = if high i = true then (q : ℝ) + 1 else (q : ℝ)) ∧
      norm A =
        ((a : ℝ) * z ^ (layerIndex m T r) +
          (b : ℝ) * z ^ (layerIndex m T r + 1)) /
          ((DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) + (r : ℝ) * z ^ T) := by
  obtain ⟨high, hhigh, hlow⟩ := exists_high_partition hrm.le
  obtain ⟨a, b, z, ha0, hb0, ha, hb, hz, hroot, _, _⟩ :=
    finite_ig_gh_root hm hT hr hrm hq
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hk : layerIndex m T r < T := layer_index_lt hm0 hT0 hrm
  have hl0 : 0 < lowSize high := by rw [hlow]; exact low_size_pos hrm
  have hh0 : 0 < highSize high := by rw [hhigh]; exact hr
  have hstationary : (lowSize high : ℝ) *
      ((layerIndex m T r : ℝ) * (a : ℝ) +
        ((layerIndex m T r : ℝ) + 1) * (b : ℝ) * z) =
      (highSize high : ℝ) * z ^ T *
        (((T : ℝ) - (layerIndex m T r : ℝ)) * (a : ℝ) +
          ((T : ℝ) - (layerIndex m T r : ℝ) - 1) * (b : ℝ) * z) := by
    rw [hlow, hhigh]
    exact sub_eq_zero.mp hroot
  obtain ⟨A, hA, hs, haA, hbA, hlo0, hlo1, hhi0, hhi1⟩ :=
    exists_real_two_layer_gh hT0 high hl0 hh0
      (layerIndex m T r) hk a b
  have hdegrees := finite_ig_total_margin_formulas hT0 hr hrm ha hb
  have hmargin : ∀ t i,
      margin A t i = if high i = true then (q : ℝ) + 1 else (q : ℝ) := by
    intro t i
    rw [margin_eq_two_layer_margins A high (layerIndex m T r) hs t i]
    by_cases hi : high i = true
    · rw [hhi0 t i hi, hhi1 t i hi, hhigh]
      simpa only [hi, ↓reduceIte] using hdegrees.2
    · rw [hlo0 t i hi, hlo1 t i hi, hlow]
      simpa only [hi, ↓reduceIte] using hdegrees.1
  have hnorm := two_layer_norm_eq_scalar hm0 hT0 A hA high hl0 hh0
    (layerIndex m T r) hs (a : ℝ) (b : ℝ) haA hbA
    hlo0 hlo1 hhi0 hhi1 (lt_trans (by norm_num : (0 : ℝ) < 1) hz) hstationary
  refine ⟨high, a, b, z, A, hhigh, hlow, ha0, hb0, ha, hb, hz,
    hroot, hA, hs, haA, hbA, hmargin, ?_⟩
  simpa only [hlow, hhigh] using hnorm

end DegreeSix.GeneralTensor
