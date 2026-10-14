import DegreeSix.GeneralTensorEventualConstruction
import DegreeSix.GeneralTensorGlobalCurvature

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open Classical

/-- A cell assembled from one prescribed high label and one low label. -/
def sideCell {m T : ℕ} (hi lo : Fin m) (S : Finset (Fin T)) : Cell m T :=
  fun u => if u ∈ S then hi else lo

theorem side_cell_high_count {m T : ℕ} (high : Fin m → Bool)
    (hi lo : Fin m) (hhi : high hi = true) (hlo : high lo = false)
    (S : Finset (Fin T)) :
    highCount high (sideCell hi lo S) = S.card := by
  classical
  unfold highCount
  have hf : (Finset.univ.filter (fun u : Fin T =>
      high (sideCell hi lo S u) = true)) = S := by
    ext u
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    by_cases hu : u ∈ S <;> simp [sideCell, hu, hhi, hlo]
  rw [hf]

/-- Prescribe one low and one high vertex in distinct modes. -/
def lowHighCell {m T : ℕ} (hi lo : Fin m) (S : Finset (Fin T))
    (s t : Fin T) (i j : Fin m) : Cell m T :=
  fun u => if u = s then i else if u = t then j else sideCell hi lo S u

theorem low_high_cell_count {m T : ℕ} (high : Fin m → Bool)
    (hi lo : Fin m) (hhi : high hi = true) (hlo : high lo = false)
    (S : Finset (Fin T)) (s t : Fin T) (_hst : s ≠ t)
    (hs : s ∉ S) (ht : t ∈ S) (i j : Fin m)
    (hi0 : high i = false) (hj1 : high j = true) :
    highCount high (lowHighCell hi lo S s t i j) = S.card := by
  classical
  unfold highCount
  have hf : (Finset.univ.filter (fun u : Fin T =>
      high (lowHighCell hi lo S s t i j u) = true)) = S := by
    ext u
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    by_cases hus : u = s
    · subst u
      simp [lowHighCell, hs, hi0]
    by_cases hut : u = t
    · subst u
      simp [lowHighCell, hus, ht, hj1]
    by_cases huS : u ∈ S <;> simp [lowHighCell, hus, hut, sideCell, huS, hhi, hlo]
  rw [hf]

/-- A complete lower-high cross edge is realized in the prescribed layer. -/
theorem low_high_cell_exists {m T k : ℕ} (high : Fin m → Bool)
    (hi lo : Fin m) (hhi : high hi = true) (hlo : high lo = false)
    (hk : 1 ≤ k) (hkT : k < T)
    (s t : Fin T) (hst : s ≠ t) (i j : Fin m)
    (hi0 : high i = false) (hj1 : high j = true) :
    ∃ e : Cell m T, e s = i ∧ e t = j ∧ highCount high e = k := by
  classical
  let lower : Finset (Fin T) := {t}
  let upper : Finset (Fin T) := Finset.univ.erase s
  have hsub : lower ⊆ upper := by
    intro u hu
    simp only [lower, Finset.mem_singleton] at hu
    subst u
    simp [upper, Ne.symm hst]
  have hlow : lower.card ≤ k := by simpa [lower] using hk
  have hup : k ≤ upper.card := by
    have hc : upper.card = T - 1 := by simp [upper]
    omega
  obtain ⟨S, hLS, hSU, hcard⟩ :=
    Finset.exists_subsuperset_card_eq hsub hlow hup
  have hS : s ∉ S := by
    intro hs
    exact (Finset.mem_erase.mp (hSU hs)).1 rfl
  have hT : t ∈ S := hLS (by simp [lower])
  refine ⟨lowHighCell hi lo S s t i j, ?_, ?_, ?_⟩
  · simp [lowHighCell]
  · simp [lowHighCell, Ne.symm hst]
  · rw [low_high_cell_count high hi lo hhi hlo S s t hst hS hT i j hi0 hj1]
    exact hcard

/-- Energy on a finite family of cells, with ordered mode pairs. -/
def supportVertexEnergy {m T : ℕ} (E : Finset (Cell m T))
    (v : Potential m T) : ℝ :=
  ∑ e ∈ E, orderedPairEnergy (fun t => v t (e t))

theorem support_vertex_energy_nonnegative {m T : ℕ}
    (E : Finset (Cell m T)) (v : Potential m T) :
    0 ≤ supportVertexEnergy E v := by
  unfold supportVertexEnergy orderedPairEnergy
  apply Finset.sum_nonneg
  intro e _
  exact Finset.sum_nonneg (fun s _ =>
    Finset.sum_nonneg (fun t _ => sq_nonneg _))

theorem vertex_pair_le_support_energy {m T : ℕ}
    (E : Finset (Cell m T)) (v : Potential m T)
    (e : Cell m T) (he : e ∈ E) (s t : Fin T) :
    (v s (e s) - v t (e t)) ^ 2 ≤ supportVertexEnergy E v := by
  have h1 : (v s (e s) - v t (e t)) ^ 2 ≤
      orderedPairEnergy (fun u => v u (e u)) := by
    unfold orderedPairEnergy
    calc
      _ ≤ ∑ u : Fin T, (v s (e s) - v u (e u)) ^ 2 :=
        Finset.single_le_sum (fun u _ => sq_nonneg _) (Finset.mem_univ t)
      _ ≤ ∑ w : Fin T, ∑ u : Fin T,
          (v w (e w) - v u (e u)) ^ 2 :=
        Finset.single_le_sum
          (s := Finset.univ)
          (f := fun w : Fin T => ∑ u : Fin T,
            (v w (e w) - v u (e u)) ^ 2)
          (fun w _ => Finset.sum_nonneg (fun u _ => sq_nonneg _))
          (Finset.mem_univ s)
  have h2 : orderedPairEnergy (fun u => v u (e u)) ≤
      supportVertexEnergy E v := by
    unfold supportVertexEnergy
    exact Finset.single_le_sum (s := E)
      (f := fun e : Cell m T => orderedPairEnergy (fun u => v u (e u)))
      (fun e _ => by
        unfold orderedPairEnergy
        exact Finset.sum_nonneg (fun s _ =>
          Finset.sum_nonneg (fun t _ => sq_nonneg _))) he
  exact h1.trans h2

/-- The complete low-to-high cross edges are present in the exact layer. -/
theorem low_high_edge_le_layer_energy {m T k : ℕ}
    (high : Fin m → Bool) (hi lo : Fin m)
    (hhi : high hi = true) (hlo : high lo = false)
    (hk : 1 ≤ k) (hkT : k < T)
    (E : Finset (Cell m T))
    (hLayer : ∀ e, highCount high e = k → e ∈ E)
    (v : Potential m T) (s t : Fin T) (hst : s ≠ t)
    (i j : Fin m) (hi0 : high i = false) (hj1 : high j = true) :
    (v s i - v t j) ^ 2 ≤ supportVertexEnergy E v := by
  obtain ⟨e, hes, het, hek⟩ :=
    low_high_cell_exists high hi lo hhi hlo hk hkT s t hst i j hi0 hj1
  simpa only [hes, het] using
    vertex_pair_le_support_energy E v e (hLayer e hek) s t

/-- Three distinct modes can be selected explicitly from `Fin T`. -/
theorem two_other_modes {T : ℕ} (hT : 3 ≤ T) (s : Fin T) :
    ∃ u v : Fin T, u ≠ s ∧ v ≠ s ∧ u ≠ v := by
  by_cases hs0 : s.val = 0
  · refine ⟨⟨1, by omega⟩, ⟨2, by omega⟩, ?_, ?_, ?_⟩
    all_goals
      intro h
      have hv := congrArg Fin.val h
      simp at hv <;> omega
  by_cases hs1 : s.val = 1
  · refine ⟨⟨0, by omega⟩, ⟨2, by omega⟩, ?_, ?_, ?_⟩
    all_goals
      intro h
      have hv := congrArg Fin.val h
      simp at hv <;> omega
  · refine ⟨⟨0, by omega⟩, ⟨1, by omega⟩, ?_, ?_, ?_⟩
    all_goals
      intro h
      have hv := congrArg Fin.val h
      simp at hv <;> omega

theorem third_mode {T : ℕ} (hT : 3 ≤ T)
    (s t : Fin T) :
    ∃ u : Fin T, u ≠ s ∧ u ≠ t := by
  obtain ⟨u, v, hus, hvs, huv⟩ := two_other_modes hT s
  by_cases hut : u = t
  · refine ⟨v, hvs, ?_⟩
    intro hvt
    exact huv (hut.trans hvt.symm)
  · exact ⟨u, hus, hut⟩

theorem square_two_path (a b c Q : ℝ)
    (h1 : (a - b) ^ 2 ≤ Q) (h2 : (b - c) ^ 2 ≤ Q)
    (_hQ : 0 ≤ Q) : (a - c) ^ 2 ≤ 4 * Q := by
  nlinarith [sq_nonneg ((a - b) - (b - c))]

theorem square_three_path (a b c d Q : ℝ)
    (h1 : (a - b) ^ 2 ≤ Q) (h2 : (b - c) ^ 2 ≤ Q)
    (h3 : (c - d) ^ 2 ≤ Q) (_hQ : 0 ≤ Q) :
    (a - d) ^ 2 ≤ 9 * Q := by
  nlinarith [sq_nonneg ((a - b) - (b - c)),
    sq_nonneg ((a - b) - (c - d)),
    sq_nonneg ((b - c) - (c - d))]

/-- Complete cross-mode low/high edges imply diameter at most three. -/
theorem low_high_graph_diameter_three {m T : ℕ} (hT : 3 ≤ T)
    (high : Fin m → Bool) (hi lo : Fin m)
    (hhi : high hi = true) (hlo : high lo = false)
    (v : Potential m T) (Q : ℝ) (hQ : 0 ≤ Q)
    (hcross : ∀ s t : Fin T, s ≠ t →
      ∀ i j : Fin m, high i = false → high j = true →
      (v s i - v t j) ^ 2 ≤ Q)
    (s t : Fin T) (i j : Fin m) :
    (v s i - v t j) ^ 2 ≤ 9 * Q := by
  have hlowhighsame (u : Fin T) (a b : Fin m)
      (ha : high a = false) (hb : high b = true) :
      (v u a - v u b) ^ 2 ≤ 9 * Q := by
    obtain ⟨p, q, hpu, hqu, hpq⟩ := two_other_modes hT u
    have h1 := hcross u p (Ne.symm hpu) a hi ha hhi
    have h2 := hcross q p (Ne.symm hpq) lo hi hlo hhi
    have h3 := hcross q u hqu lo b hlo hb
    have h2' : (v p hi - v q lo) ^ 2 ≤ Q := by nlinarith
    exact square_three_path (v u a) (v p hi) (v q lo) (v u b)
      Q h1 h2' h3 hQ
  have hsameside (a b : Fin m) (ha : high a = false)
      (hb : high b = false) :
      (v s a - v t b) ^ 2 ≤ 9 * Q := by
    obtain ⟨u, hus, hut⟩ := third_mode hT s t
    have h1 := hcross s u (Ne.symm hus) a hi ha hhi
    have h2 := hcross t u (Ne.symm hut) b hi hb hhi
    have h2' : (v u hi - v t b) ^ 2 ≤ Q := by nlinarith
    have h := square_two_path (v s a) (v u hi) (v t b) Q h1 h2' hQ
    linarith
  have hsamesideHigh (a b : Fin m) (ha : high a = true)
      (hb : high b = true) :
      (v s a - v t b) ^ 2 ≤ 9 * Q := by
    obtain ⟨u, hus, hut⟩ := third_mode hT s t
    have h1 := hcross u s hus lo a hlo ha
    have h2 := hcross u t hut lo b hlo hb
    have h1' : (v s a - v u lo) ^ 2 ≤ Q := by nlinarith
    have h := square_two_path (v s a) (v u lo) (v t b) Q h1' h2 hQ
    linarith
  cases his : high i <;> cases hjs : high j
  · exact hsameside i j his hjs
  · by_cases hst : s = t
    · subst t
      exact hlowhighsame s i j his hjs
    · have h := hcross s t hst i j his hjs
      linarith
  · by_cases hst : s = t
    · subst t
      have h := hlowhighsame s j i hjs his
      nlinarith
    · have h := hcross t s (Ne.symm hst) j i hjs his
      nlinarith
  · exact hsamesideHigh i j his hjs

/-- The complete layer `k` controls every pair when `T≥3`, `1≤k<T`. -/
theorem layer_pair_diameter_three {m T k : ℕ} (hT : 3 ≤ T)
    (high : Fin m → Bool) (hi lo : Fin m)
    (hhi : high hi = true) (hlo : high lo = false)
    (hk : 1 ≤ k) (hkT : k < T)
    (E : Finset (Cell m T))
    (hLayer : ∀ e, highCount high e = k → e ∈ E)
    (v : Potential m T) (s t : Fin T) (i j : Fin m) :
    (v s i - v t j) ^ 2 ≤ 9 * supportVertexEnergy E v := by
  apply low_high_graph_diameter_three hT high hi lo hhi hlo v
    (supportVertexEnergy E v) (support_vertex_energy_nonnegative E v)
  · intro a b hab x y hx hy
    exact low_high_edge_le_layer_energy high hi lo hhi hlo hk hkT
      E hLayer v a b hab x y hx hy

/-- Exact probability-coordinate displacement, with positive reference. -/
theorem power_displacement_ratio_identity {m T : ℕ}
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (t : Fin T) (i : Fin m) :
    (y t i) ^ T * ((dividePotential x y t i) ^ T - 1) =
      powerDisplacement x y t i := by
  unfold dividePotential powerDisplacement
  rw [div_pow, mul_sub, mul_one]
  rw [mul_div_cancel₀ _ (pow_ne_zero T (ne_of_gt (hy t i)))]

theorem weighted_variance_one {I : Type*} [Fintype I]
    (w a : I → ℝ) (c : ℝ)
    (hm : (∑ i, w i) = 1) (hz : (∑ i, w i * a i) = 0) :
    (∑ i, w i * (c - a i) ^ 2) =
      c ^ 2 + ∑ i, w i * (a i) ^ 2 := by
  calc
    _ = ∑ i, (c ^ 2 * w i - 2 * c * (w i * a i) + w i * (a i) ^ 2) := by
      apply Finset.sum_congr rfl
      intro i _
      ring
    _ = _ := by
      simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, hm, hz]
      ring

/-- One normalized mode centers the ratio displacement on all modes. -/
theorem ratio_displacement_centered {m T : ℕ}
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T)
    (t : Fin T) :
    (∑ i, (y t i) ^ T *
      ((dividePotential x y t i) ^ T - 1)) = 0 := by
  simp_rw [power_displacement_ratio_identity x y hy]
  unfold powerDisplacement
  rw [Finset.sum_sub_distrib, hxunit.2 t, hyunit.2 t]
  ring

/-- Abstract bounded-diameter estimate on the actual probability coordinates. -/
theorem squared_displacement_of_pair_bound {m T : ℕ}
    (hT : 0 < T) (x y : Potential m T)
    (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T)
    (C Q : ℝ) (_hQ : 0 ≤ Q)
    (hpair : ∀ s t : Fin T, ∀ i j : Fin m,
      (((dividePotential x y s i) ^ T - 1) -
        ((dividePotential x y t j) ^ T - 1)) ^ 2 ≤ C * Q) :
    squaredDisplacement x y ≤ C * ((T * m : ℕ) : ℝ) * Q := by
  let a : Potential m T := fun t i => (dividePotential x y t i) ^ T - 1
  let w : Potential m T := fun t i => (y t i) ^ T
  let anchor : Fin T := ⟨0, hT⟩
  have hw0 : ∀ i, 0 ≤ w anchor i := fun i => pow_nonneg (hy anchor i).le _
  have hw1 : ∀ t i, w t i ≤ 1 := by
    intro t i
    have h := unit_coordinate_bounds hT hyunit t i
    calc
      _ ≤ (1 : ℝ) ^ T := by
        change (y t i) ^ T ≤ (1 : ℝ) ^ T
        gcongr <;> first | exact h.1 | exact h.2
      _ = 1 := by simp
  have hm : (∑ i, w anchor i) = 1 := hyunit.2 anchor
  have hz : (∑ i, w anchor i * a anchor i) = 0 :=
    ratio_displacement_centered x y hy hxunit hyunit anchor
  have ha (s : Fin T) (i : Fin m) : (a s i) ^ 2 ≤ C * Q := by
    have hv := weighted_variance_one (w anchor) (a anchor) (a s i) hm hz
    have hnon : 0 ≤ ∑ j, w anchor j * (a anchor j) ^ 2 :=
      Finset.sum_nonneg (fun j _ => mul_nonneg (hw0 j) (sq_nonneg _))
    have htop : (∑ j, w anchor j * (a s i - a anchor j) ^ 2) ≤
        C * Q := by
      calc
        _ ≤ ∑ j, w anchor j * (C * Q) := by
          apply Finset.sum_le_sum
          intro j _
          exact mul_le_mul_of_nonneg_left (hpair s anchor i j) (hw0 j)
        _ = C * Q := by rw [← Finset.sum_mul, hm, one_mul]
    linarith
  calc
    squaredDisplacement x y ≤ ∑ s, ∑ i, (a s i) ^ 2 := by
      unfold squaredDisplacement
      apply Finset.sum_le_sum
      intro s _
      apply Finset.sum_le_sum
      intro i _
      have hid := power_displacement_ratio_identity x y hy s i
      have hw2 : (w s i) ^ 2 ≤ 1 := by
        have hwp : 0 ≤ w s i := pow_nonneg (hy s i).le T
        nlinarith [hw1 s i]
      rw [← hid, mul_pow]
      nlinarith [sq_nonneg (a s i)]
    _ ≤ ∑ _s : Fin T, ∑ _i : Fin m, (C * Q) :=
      Finset.sum_le_sum (fun s _ => Finset.sum_le_sum (fun i _ => ha s i))
    _ = C * ((T * m : ℕ) : ℝ) * Q := by
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul]
      push_cast
      ring

theorem support_vertex_energy_ratio_eq {m T : ℕ}
    (E : Finset (Cell m T)) (x y : Potential m T) :
    supportVertexEnergy E
      (fun t i => (dividePotential x y t i) ^ T - 1) =
      supportPowerPairEnergy E (dividePotential x y) := by
  unfold supportVertexEnergy supportPowerPairEnergy cellPowerPairEnergy
  apply Finset.sum_congr rfl
  intro e _
  unfold orderedPairEnergy
  apply Finset.sum_congr rfl
  intro s _
  apply Finset.sum_congr rfl
  intro t _
  ring

/-- A single complete interior layer yields explicit global coercivity. -/
theorem interior_layer_poincare {m T k : ℕ}
    (hT : 3 ≤ T) (high : Fin m → Bool)
    (hi lo : Fin m) (hhi : high hi = true) (hlo : high lo = false)
    (hk : 1 ≤ k) (hkT : k < T)
    (E : Finset (Cell m T))
    (hLayer : ∀ e, highCount high e = k → e ∈ E)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T) :
    squaredDisplacement x y ≤
      9 * ((T * m : ℕ) : ℝ) *
        supportPowerPairEnergy E (dividePotential x y) := by
  apply squared_displacement_of_pair_bound (by omega : 0 < T)
    x y hy hxunit hyunit 9 _
  · exact support_vertex_energy_nonnegative E _ |>.trans_eq
      (support_vertex_energy_ratio_eq E x y)
  · intro s t i j
    rw [← support_vertex_energy_ratio_eq E x y]
    exact layer_pair_diameter_three hT high hi lo hhi hlo hk hkT
      E hLayer (fun u l => (dividePotential x y u l) ^ T - 1) s t i j

/-- In two modes, a pair of labels on the same side realizes layer 0 or 2. -/
theorem two_mode_same_side_cell_exists {m : ℕ}
    (high : Fin m → Bool) (b : Bool)
    (s t : Fin 2) (hst : s ≠ t) (i j : Fin m)
    (hi : high i = b) (hj : high j = b) :
    ∃ e : Cell m 2, e s = i ∧ e t = j ∧
      highCount high e = if b then 2 else 0 := by
  classical
  let e : Cell m 2 := fun u => if u = s then i else j
  have hes : e s = i := by simp [e]
  have het : e t = j := by simp [e, Ne.symm hst]
  refine ⟨e, hes, het, ?_⟩
  cases b
  · have hf : (Finset.univ.filter (fun u : Fin 2 => high (e u) = true)) = ∅ := by
      ext u
      by_cases hus : u = s
      · subst u
        simp [e, hi]
      · simp [e, hus, hj]
    simp [highCount, hf]
  · have hf : (Finset.univ.filter (fun u : Fin 2 => high (e u) = true)) =
        Finset.univ := by
      ext u
      by_cases hus : u = s
      · subst u
        simp [e, hi]
      · simp [e, hus, hj]
    simp [highCount, hf]

theorem two_mode_same_side_edge {m : ℕ}
    (high : Fin m → Bool) (b : Bool)
    (E : Finset (Cell m 2))
    (hLayer : ∀ e, highCount high e = (if b then 2 else 0) → e ∈ E)
    (v : Potential m 2) (s t : Fin 2) (hst : s ≠ t)
    (i j : Fin m) (hi : high i = b) (hj : high j = b) :
    (v s i - v t j) ^ 2 ≤ supportVertexEnergy E v := by
  obtain ⟨e, hes, het, hec⟩ :=
    two_mode_same_side_cell_exists high b s t hst i j hi hj
  simpa only [hes, het] using
    vertex_pair_le_support_energy E v e (hLayer e hec) s t

/-- If every state in mode 1 connects to one anchor in mode 0, and every
state in mode 0 connects to that anchor's counterpart in mode 1, then the
two-mode graph has diameter at most four. -/
theorem two_mode_anchor_diameter_four {m : ℕ}
    (v : Potential m 2) (anchor : Fin m) (Q : ℝ) (hQ : 0 ≤ Q)
    (h0 : ∀ i, (v 0 i - v 1 anchor) ^ 2 ≤ Q)
    (h1 : ∀ i, (v 1 i - v 0 anchor) ^ 2 ≤ Q)
    (ha : (v 1 anchor - v 0 anchor) ^ 2 ≤ Q)
    (s t : Fin 2) (i j : Fin m) :
    (v s i - v t j) ^ 2 ≤ 16 * Q := by
  have hanchor (u : Fin 2) (a : Fin m) :
      (v u a - v 0 anchor) ^ 2 ≤ 4 * Q := by
    fin_cases u
    · exact square_two_path _ _ _ Q (h0 a) ha hQ
    · have h' : (v 1 a - v 0 anchor) ^ 2 ≤ 4 * Q := by
        linarith [h1 a]
      simpa using h'
  have h1' := hanchor s i
  have h2' := hanchor t j
  have h2'' : (v 0 anchor - v t j) ^ 2 ≤ 4 * Q := by nlinarith
  have hQ4 : 0 ≤ 4 * Q := by positivity
  have h := square_two_path (v s i) (v 0 anchor) (v t j)
    (4 * Q) h1' h2'' hQ4
  nlinarith

/-- In two modes, the exact lower and upper layer pairs around layer 1
control all coordinate pairs. The low-side and high-side cases are symmetric. -/
theorem two_mode_layer_pair_diameter_four {m : ℕ}
    (high : Fin m → Bool) (hi lo : Fin m)
    (hhi : high hi = true) (hlo : high lo = false)
    (b : Bool) (E : Finset (Cell m 2))
    (hMiddle : ∀ e, highCount high e = 1 → e ∈ E)
    (hSide : ∀ e, highCount high e = (if b then 2 else 0) → e ∈ E)
    (v : Potential m 2) (s t : Fin 2) (i j : Fin m) :
    (v s i - v t j) ^ 2 ≤ 16 * supportVertexEnergy E v := by
  let anchor : Fin m := if b then hi else lo
  have hanchor : high anchor = b := by cases b <;> simp [anchor, hhi, hlo]
  have hedge (a c : Fin m) (hac : high c = b)
      (u w : Fin 2) (huw : u ≠ w) :
      (v u a - v w c) ^ 2 ≤ supportVertexEnergy E v := by
    by_cases haa : high a = b
    · exact two_mode_same_side_edge high b E hSide v u w huw a c haa hac
    · cases b
      · have haa' : high a = true := by cases h : high a <;> simp_all
        have h := low_high_edge_le_layer_energy high hi lo hhi hlo
          (by omega : 1 ≤ 1) (by omega : 1 < 2)
          E hMiddle v w u (Ne.symm huw) c a hac haa'
        nlinarith
      · have haa' : high a = false := by cases h : high a <;> simp_all
        exact low_high_edge_le_layer_energy high hi lo hhi hlo
          (by omega : 1 ≤ 1) (by omega : 1 < 2)
          E hMiddle v u w huw a c haa' hac
  have h0 : ∀ a, (v 0 a - v 1 anchor) ^ 2 ≤ supportVertexEnergy E v :=
    fun a => hedge a anchor hanchor 0 1 (by decide)
  have h1 : ∀ a, (v 1 a - v 0 anchor) ^ 2 ≤ supportVertexEnergy E v :=
    fun a => hedge a anchor hanchor 1 0 (by decide)
  have ha := h1 anchor
  exact two_mode_anchor_diameter_four v anchor _
    (support_vertex_energy_nonnegative E v) h0 h1 ha s t i j

theorem two_mode_layer_poincare {m : ℕ}
    (high : Fin m → Bool) (hi lo : Fin m)
    (hhi : high hi = true) (hlo : high lo = false)
    (b : Bool) (E : Finset (Cell m 2))
    (hMiddle : ∀ e, highCount high e = 1 → e ∈ E)
    (hSide : ∀ e, highCount high e = (if b then 2 else 0) → e ∈ E)
    (x y : Potential m 2) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m 2) (hyunit : y ∈ unitDomain m 2) :
    squaredDisplacement x y ≤
      16 * ((2 * m : ℕ) : ℝ) *
        supportPowerPairEnergy E (dividePotential x y) := by
  apply squared_displacement_of_pair_bound (by decide : 0 < 2)
    x y hy hxunit hyunit 16 _
  · exact support_vertex_energy_nonnegative E _ |>.trans_eq
      (support_vertex_energy_ratio_eq E x y)
  · intro s t i j
    rw [← support_vertex_energy_ratio_eq E x y]
    exact two_mode_layer_pair_diameter_four high hi lo hhi hlo b E
      hMiddle hSide (fun u l => (dividePotential x y u l) ^ 2 - 1) s t i j

/-- The exact cell families used by the coercivity certificates. -/
def exactLayerCells {m T : ℕ} (high : Fin m → Bool) (k : ℕ) :
    Finset (Cell m T) :=
  Finset.univ.filter (fun e => highCount high e = k)

def adjacentLayerCells {m T : ℕ} (high : Fin m → Bool) (k : ℕ) :
    Finset (Cell m T) :=
  Finset.univ.filter (fun e =>
    highCount high e = k ∨ highCount high e = k + 1)

theorem exact_layer_mem {m T : ℕ} (high : Fin m → Bool) (k : ℕ)
    (e : Cell m T) (he : highCount high e = k) :
    e ∈ exactLayerCells high k := by
  simp [exactLayerCells, he]

theorem adjacent_layer_lower_mem {m T : ℕ} (high : Fin m → Bool) (k : ℕ)
    (e : Cell m T) (he : highCount high e = k) :
    e ∈ adjacentLayerCells high k := by
  simp [adjacentLayerCells, he]

theorem adjacent_layer_upper_mem {m T : ℕ} (high : Fin m → Bool) (k : ℕ)
    (e : Cell m T) (he : highCount high e = k + 1) :
    e ∈ adjacentLayerCells high k := by
  simp [adjacentLayerCells, he]

theorem high_low_witnesses {m r : ℕ} (high : Fin m → Bool)
    (hh : highSize high = r) (hr : 0 < r) (hrm : r < m) :
    ∃ hi lo : Fin m, high hi = true ∧ high lo = false := by
  classical
  have hhpos : 0 < (Finset.univ.filter
      (fun i : Fin m => high i = true)).card := by
    change 0 < highSize high
    rw [hh]
    exact hr
  obtain ⟨hi, hhi⟩ := Finset.card_pos.mp hhpos
  have hhit : high hi = true := (Finset.mem_filter.mp hhi).2
  have hls := low_high_sizes high
  have hlpos : 0 < lowSize high := by rw [hh] at hls; omega
  have hlpos' : 0 < (Finset.univ.filter
      (fun i : Fin m => high i ≠ true)).card := by
    exact hlpos
  obtain ⟨lo, hlo⟩ := Finset.card_pos.mp hlpos'
  have hlot : high lo = false := by
    have hn : high lo ≠ true := (Finset.mem_filter.mp hlo).2
    cases h : high lo <;> simp_all
  exact ⟨hi, lo, hhit, hlot⟩

theorem interior_exact_layer_poincare {m T r k : ℕ}
    (hT : 3 ≤ T) (high : Fin m → Bool)
    (hh : highSize high = r) (hr : 0 < r) (hrm : r < m)
    (hk : 1 ≤ k) (hkT : k < T)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T) :
    squaredDisplacement x y ≤
      9 * ((T * m : ℕ) : ℝ) *
        supportPowerPairEnergy (exactLayerCells high k)
          (dividePotential x y) := by
  obtain ⟨hi, lo, hhi, hlo⟩ := high_low_witnesses high hh hr hrm
  exact interior_layer_poincare hT high hi lo hhi hlo hk hkT
    (exactLayerCells high k) (exact_layer_mem high k)
    x y hy hxunit hyunit

/-- The upper layer 1 closes the graph when the lower index is zero. -/
theorem zero_adjacent_layer_poincare {m T r : ℕ}
    (hT : 3 ≤ T) (high : Fin m → Bool)
    (hh : highSize high = r) (hr : 0 < r) (hrm : r < m)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T) :
    squaredDisplacement x y ≤
      9 * ((T * m : ℕ) : ℝ) *
        supportPowerPairEnergy (adjacentLayerCells high 0)
          (dividePotential x y) := by
  obtain ⟨hi, lo, hhi, hlo⟩ := high_low_witnesses high hh hr hrm
  exact interior_layer_poincare hT high hi lo hhi hlo
    (by omega : 1 ≤ 1) (by omega : 1 < T)
    (adjacentLayerCells high 0)
    (by
      intro e he
      exact adjacent_layer_upper_mem high 0 e (by simpa using he))
    x y hy hxunit hyunit

theorem two_mode_adjacent_layer_poincare {m r : ℕ}
    (high : Fin m → Bool)
    (hh : highSize high = r) (hr : 0 < r) (hrm : r < m)
    (b : Bool)
    (x y : Potential m 2) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m 2) (hyunit : y ∈ unitDomain m 2) :
    squaredDisplacement x y ≤
      16 * ((2 * m : ℕ) : ℝ) *
        supportPowerPairEnergy
          (adjacentLayerCells high (if b then 1 else 0))
          (dividePotential x y) := by
  obtain ⟨hi, lo, hhi, hlo⟩ := high_low_witnesses high hh hr hrm
  cases b
  · exact two_mode_layer_poincare high hi lo hhi hlo false
      (adjacentLayerCells high 0)
      (adjacent_layer_upper_mem high 0)
      (adjacent_layer_lower_mem high 0)
      x y hy hxunit hyunit
  · exact two_mode_layer_poincare high hi lo hhi hlo true
      (adjacentLayerCells high 1)
      (adjacent_layer_lower_mem high 1)
      (adjacent_layer_upper_mem high 1)
      x y hy hxunit hyunit

/-- Transfer any explicit support Poincaré bound to the tensor's weighted
pair energy once the selected cells carry weight at least `c`. -/
theorem support_poincare_to_weighted {m T : ℕ}
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x y : Potential m T) (hy : ∀ t i, 0 ≤ y t i)
    (E : Finset (Cell m T)) (K c : ℝ)
    (hK : 0 ≤ K) (hc : 0 ≤ c)
    (hfull : ∀ e ∈ E, c ≤ weightedTensor A y e)
    (hP : squaredDisplacement x y ≤
      K * supportPowerPairEnergy E (dividePotential x y)) :
    c * squaredDisplacement x y ≤ K * weightedPowerPairEnergy A y x := by
  have hW := support_pair_le_weighted_pair hA y x hy E hc hfull
  calc
    c * squaredDisplacement x y ≤
        c * (K * supportPowerPairEnergy E (dividePotential x y)) :=
      mul_le_mul_of_nonneg_left hP hc
    _ = K * (c * supportPowerPairEnergy E (dividePotential x y)) := by ring
    _ ≤ K * weightedPowerPairEnergy A y x :=
      mul_le_mul_of_nonneg_left hW hK

/-- The asymptotically dominant GH cells: the lower layer alone when the
Euclidean remainder vanishes, and both adjacent layers otherwise. -/
def dominantLayerCells {m T : ℕ} (high : Fin m → Bool) (r : ℕ) :
    Finset (Cell m T) :=
  if DegreeSix.GeneralPopulation.IG.layerRemainder m T r = 0 then
    exactLayerCells high (DegreeSix.GeneralPopulation.IG.layerIndex m T r)
  else
    adjacentLayerCells high (DegreeSix.GeneralPopulation.IG.layerIndex m T r)

/-- The dominant GH support is coercive in every regular case. At `T=2`,
the nonzero-remainder hypothesis excludes the sparse exceptional upper
layer. No connectivity or Poincaré premise occurs in this theorem. -/
theorem dominant_layer_poincare {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin m → Bool) (hh : highSize high = r)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T) :
    squaredDisplacement x y ≤
      (if T = 2 then 16 else 9 : ℝ) * ((T * m : ℕ) : ℝ) *
        supportPowerPairEnergy (dominantLayerCells high r)
          (dividePotential x y) := by
  have hklt : DegreeSix.GeneralPopulation.IG.layerIndex m T r < T :=
    DegreeSix.GeneralPopulation.IG.layer_index_lt (by omega) (by omega) hrm
  by_cases hT2 : T = 2
  · subst T
    have hrem : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m 2 r :=
      hregular rfl
    have hk : DegreeSix.GeneralPopulation.IG.layerIndex m 2 r = 0 ∨
        DegreeSix.GeneralPopulation.IG.layerIndex m 2 r = 1 := by omega
    rcases hk with hk | hk
    · simpa [dominantLayerCells, hrem.ne', hk] using
        (two_mode_adjacent_layer_poincare high hh hr hrm false
          x y hy hxunit hyunit)
    · simpa [dominantLayerCells, hrem.ne', hk] using
        (two_mode_adjacent_layer_poincare high hh hr hrm true
          x y hy hxunit hyunit)
  · have hT3 : 3 ≤ T := by omega
    let k := DegreeSix.GeneralPopulation.IG.layerIndex m T r
    by_cases hk0 : k = 0
    · have hTr : 0 < T * r := Nat.mul_pos (by omega) hr
      have hrem : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r := by
        have hk00 : T * r / m = 0 := by simpa [k, DegreeSix.GeneralPopulation.IG.layerIndex] using hk0
        have hdiv := Nat.mod_add_div (T * r) m
        rw [hk00] at hdiv
        dsimp [DegreeSix.GeneralPopulation.IG.layerRemainder]
        omega
      simpa [dominantLayerCells, hrem.ne', k, hk0, hT2] using
        (zero_adjacent_layer_poincare hT3 high hh hr hrm
          x y hy hxunit hyunit)
    · have hk1 : 1 ≤ k := by omega
      obtain ⟨hi, lo, hhi, hlo⟩ := high_low_witnesses high hh hr hrm
      have hLayer : ∀ e : Cell m T,
          highCount high e = k → e ∈ dominantLayerCells high r := by
        intro e he
        by_cases hrem : DegreeSix.GeneralPopulation.IG.layerRemainder m T r = 0
        · simp [dominantLayerCells, hrem, exactLayerCells, k, he]
        · simp [dominantLayerCells, hrem, adjacentLayerCells, k, he]
      simpa [hT2] using
        (interior_layer_poincare hT3 high hi lo hhi hlo hk1
          (show k < T from hklt)
          (dominantLayerCells high r) hLayer
          x y hy hxunit hyunit)

end DegreeSix.GeneralTensor
