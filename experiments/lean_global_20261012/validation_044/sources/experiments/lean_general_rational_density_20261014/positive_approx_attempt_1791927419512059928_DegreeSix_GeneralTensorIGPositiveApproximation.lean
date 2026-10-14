import DegreeSix.GeneralTensorIGRationalEnergy
import DegreeSix.GeneralTensorIGOrientedIncrement
import DegreeSix.GeneralTensorGHAmplitudeLocalization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- A positive function on a finite selected support has one strictly
positive lower bound there, including the empty-support case. -/
theorem positive_finset_uniform_lower_bound {ι : Type*}
    (E : Finset ι) (f : ι → ℝ) (hf : ∀ e ∈ E, 0 < f e) :
    ∃ b : ℝ, 0 < b ∧ ∀ e ∈ E, b ≤ f e := by
  classical
  induction E using Finset.induction_on with
  | empty => exact ⟨1, by norm_num, by simp⟩
  | @insert a E ha ih =>
      obtain ⟨b, hb, hbound⟩ := ih (fun e he => hf e (Finset.mem_insert_of_mem he))
      have hfa := hf a (Finset.mem_insert_self a E)
      refine ⟨min b (f a), lt_min hb hfa, ?_⟩
      intro e he
      rcases Finset.mem_insert.1 he with he | he
      · subst e
        exact min_le_right _ _
      · exact (min_le_left _ _).trans (hbound e he)

/-- Dominant-support membership follows the actual independent cell
permutation. The zero-remainder support has only the lower layer. -/
theorem row_dominant_cells_relabel_mem_iff {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m))
    (high : Fin T → Fin m → Bool) (r : ℕ) (e : Cell m T) :
    e ∈ rowDominantLayerCells (relabelHigh σ high) r ↔
      cellRelabel σ e ∈ rowDominantLayerCells high r := by
  classical
  by_cases hrem : layerRemainder m T r = 0 <;>
    simp only [rowDominantLayerCells, hrem, ↓reduceIte, Finset.mem_filter,
      Finset.mem_univ, true_and, row_high_count_relabel] <;> rfl

/-- The literal canonical reference is strictly positive on every dominant
cell. Positivity is read from its layer value; no connectivity is assumed. -/
theorem ig_canonical_reference_pos_on_dominant {m T r : ℕ}
    (hm : 0 < m) (high : Fin m → Bool) (e : Cell m T)
    (he : e ∈ rowDominantLayerCells (fun _ => high : Fin T → Fin m → Bool) r) :
    0 < igCanonicalReference (T := T) r high e := by
  classical
  have hmass : 0 < m - layerRemainder m T r :=
    Nat.sub_pos_of_lt (layer_remainder_lt hm)
  have hactive : highCount high e = layerIndex m T r ∨
      (highCount high e = layerIndex m T r+1 ∧ 0 < layerRemainder m T r) := by
    by_cases hrem : layerRemainder m T r = 0
    · left
      simpa [rowDominantLayerCells, hrem, ig_row_high_count_constant] using he
    · have hh : highCount high e = layerIndex m T r ∨
          highCount high e = layerIndex m T r+1 := by
        simpa [rowDominantLayerCells, hrem, ig_row_high_count_constant] using he
      rcases hh with hh | hh
      · exact Or.inl hh
      · exact Or.inr ⟨hh, Nat.pos_of_ne_zero hrem⟩
  rcases hactive with he0 | ⟨he1, hrem⟩
  · have he1 : highCount high e ≠ layerIndex m T r+1 := by omega
    have hcard : 0 < (layerCells (T := T) high (layerIndex m T r)).card :=
      Finset.card_pos.mpr ⟨e, by simp [layerCells, he0]⟩
    have hnum : (0 : ℝ) < (m - layerRemainder m T r : ℕ) := by exact_mod_cast hmass
    have hden : (0 : ℝ) < (layerCells (T := T) high (layerIndex m T r)).card :=
      by exact_mod_cast hcard
    simpa [igCanonicalReference, constantTwoLayer, constantLayer, he0] using
      div_pos hnum hden
  · have he0 : highCount high e ≠ layerIndex m T r := by omega
    have hcard : 0 < (layerCells (T := T) high (layerIndex m T r+1)).card :=
      Finset.card_pos.mpr ⟨e, by simp [layerCells, he1]⟩
    have hnum : (0 : ℝ) < layerRemainder m T r := by exact_mod_cast hrem
    have hden : (0 : ℝ) < (layerCells (T := T) high (layerIndex m T r+1)).card :=
      by exact_mod_cast hcard
    simpa [igCanonicalReference, constantTwoLayer, constantLayer, he1] using
      div_pos hnum hden

/-- Construct a rational feasible reference with one positive lower bound
on the FULL dominant support, using G038's actual orientation permutations.
The matrix exceptional remainder-zero case is included. -/
theorem ig_positive_reference_exists {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t) = r) :
    ∃ B₀ : RealTensor m T,
      ghIGLimitFeasible m T r high B₀ ∧ igRationalTensor B₀ ∧
      ∃ b : ℝ, 0 < b ∧ ∀ e ∈ rowDominantLayerCells high r, b ≤ B₀ e := by
  let t₀ : Fin T := ⟨0, by omega⟩
  let hcanon : Fin m → Bool := high t₀
  have hc : highSize hcanon = r := hh t₀
  obtain ⟨σ, B₀, H, _, hσ, hBeq, _, _, hB₀, hrat, _⟩ :=
    ig_oriented_canonical_increment_exists hm hT hr hrm high hcanon hh hc
  have hinv : relabelHigh (fun t => (σ t).symm) (fun _ => hcanon) = high :=
    relabel_high_canonical_inverse σ high hcanon hσ
  have hpos : ∀ e ∈ rowDominantLayerCells high r, 0 < B₀ e := by
    intro e he
    have hcan : cellRelabel (fun t => (σ t).symm) e ∈
        rowDominantLayerCells (fun _ => hcanon) r := by
      apply (row_dominant_cells_relabel_mem_iff (fun t => (σ t).symm)
        (fun _ => hcanon) r e).1
      simpa only [hinv] using he
    rw [hBeq]
    exact ig_canonical_reference_pos_on_dominant (by omega : 0 < m) hcanon _ hcan
  obtain ⟨b, hb, hbound⟩ := positive_finset_uniform_lower_bound
    (rowDominantLayerCells high r) B₀ hpos
  exact ⟨B₀, hB₀, hrat, b, hb, hbound⟩

end DegreeSix.GeneralTensor
