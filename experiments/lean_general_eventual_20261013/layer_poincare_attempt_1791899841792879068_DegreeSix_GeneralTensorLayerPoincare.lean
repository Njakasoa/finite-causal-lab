import DegreeSix.GeneralTensorEventualConstruction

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
    change (high (sideCell hi lo S u) = true) ↔ u ∈ S
    by_cases hu : u ∈ S <;> simp [sideCell, hu, hhi, hlo]
  rw [hf]

/-- Prescribe one low and one high vertex in distinct modes. -/
def lowHighCell {m T : ℕ} (hi lo : Fin m) (S : Finset (Fin T))
    (s t : Fin T) (i j : Fin m) : Cell m T :=
  fun u => if u = s then i else if u = t then j else sideCell hi lo S u

theorem low_high_cell_count {m T : ℕ} (high : Fin m → Bool)
    (hi lo : Fin m) (hhi : high hi = true) (hlo : high lo = false)
    (S : Finset (Fin T)) (s t : Fin T) (hst : s ≠ t)
    (hs : s ∉ S) (ht : t ∈ S) (i j : Fin m)
    (hi0 : high i = false) (hj1 : high j = true) :
    highCount high (lowHighCell hi lo S s t i j) = S.card := by
  classical
  unfold highCount
  have hf : (Finset.univ.filter (fun u : Fin T =>
      high (lowHighCell hi lo S s t i j u) = true)) = S := by
    ext u
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    change (high (lowHighCell hi lo S s t i j u) = true) ↔ u ∈ S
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

end DegreeSix.GeneralTensor
