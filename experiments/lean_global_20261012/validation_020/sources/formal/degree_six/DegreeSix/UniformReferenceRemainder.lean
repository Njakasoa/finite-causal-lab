import DegreeSix.UniformFloorTensor

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Nonnegative remainder left after the natural floors. -/
def referenceRemainder (q : ℕ) : Weights := referenceLayers q-floorWeights q

theorem merged_nonnegative {B : Weights} (hB : ∀ l i j k, 0≤B l i j k) :
    ∀ e, 0≤mergedTensor B e := by
  intro e
  exact Finset.sum_nonneg (fun l _ => hB l e.1 e.2.1 e.2.2)

theorem weights_margin_nonnegative {B : Weights} (hB : ∀ l i j k, 0≤B l i j k)
    (l : Fin 2) (t : Fin 3) (i : Labels) : 0≤Coupling.margin B l t i := by
  fin_cases t
  · change 0≤∑ j : Labels, ∑ k : Labels, B l i j k
    exact Finset.sum_nonneg (fun j _ => Finset.sum_nonneg (fun k _ => hB l i j k))
  · change 0≤∑ j : Labels, ∑ k : Labels, B l j i k
    exact Finset.sum_nonneg (fun j _ => Finset.sum_nonneg (fun k _ => hB l j i k))
  · change 0≤∑ j : Labels, ∑ k : Labels, B l j k i
    exact Finset.sum_nonneg (fun j _ => Finset.sum_nonneg (fun k _ => hB l j k i))

theorem weights_cell_le_mass {B : Weights} (hB : ∀ l i j k, 0≤B l i j k)
    (l : Fin 2) (i j k : Labels) : B l i j k≤mass (mergedTensor B) := by
  calc
    _ ≤ mergedTensor B (i,j,k) := Finset.single_le_sum
      (fun a _ => hB a i j k) (Finset.mem_univ l)
    _ ≤ _ := Finset.single_le_sum (fun e _ => merged_nonnegative hB e)
      (Finset.mem_univ (i,j,k))

theorem weights_margin_le_mass {B : Weights} (hB : ∀ l i j k, 0≤B l i j k)
    (l : Fin 2) (t : Fin 3) (i : Labels) : Coupling.margin B l t i≤mass (mergedTensor B) := by
  have h0 := weights_margin_nonnegative hB 0 t i
  have h1 := weights_margin_nonnegative hB 1 t i
  have hm := (margin_bounds (merged_nonnegative hB) t i).2
  rw [merged_tensor_margin] at hm
  fin_cases l
  · change Coupling.margin B 0 t i≤_
    linarith
  · change Coupling.margin B 1 t i≤_
    linarith

theorem reference_remainder_nonnegative (q : ℕ) (hq : 5≤q) :
    ∀ l i j k, 0≤referenceRemainder q l i j k := by
  intro l i j k
  exact sub_nonneg.mpr (floor_below_reference q hq l i j k)

theorem reference_remainder_mass (q : ℕ) (hq : 5≤q) :
    mass (mergedTensor (referenceRemainder q))=
      ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ) := by
  have hi := rounding_floor_mass_identity q hq
  have hir : ((1080*roundFloorLow q+1800*roundFloorHigh q : ℕ) : ℝ)+
      ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ)=16*(q : ℝ)+10 := by
    exact_mod_cast hi
  calc
    _ = mass (referenceTensor q)-mass (castTensor (floorTensor q)) := by
      rw [floor_cast_tensor]
      simp only [referenceRemainder,referenceTensor,mass,mergedTensor,Pi.sub_apply,
        Finset.sum_sub_distrib]
    _ = _ := by rw [reference_tensor_mass,floor_mass]; linarith

theorem reference_remainder_bounds (q : ℕ) (hq : 5≤q) (l : Fin 2) (i j k : Labels) :
    0≤referenceRemainder q l i j k ∧
      referenceRemainder q l i j k≤((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ) := by
  refine ⟨reference_remainder_nonnegative q hq l i j k,?_⟩
  rw [← reference_remainder_mass q hq]
  exact weights_cell_le_mass (reference_remainder_nonnegative q hq) l i j k

end DegreeSix.Tensor
