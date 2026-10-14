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

end DegreeSix.GeneralTensor
