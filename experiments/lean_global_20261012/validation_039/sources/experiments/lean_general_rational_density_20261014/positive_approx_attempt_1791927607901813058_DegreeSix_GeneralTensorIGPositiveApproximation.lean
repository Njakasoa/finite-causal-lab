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
  by_cases hrem : layerRemainder m T r = 0
  · rw [rowDominantLayerCells, rowDominantLayerCells, ite_eq_left hrem, ite_eq_left hrem]
    rw [Finset.mem_filter, Finset.mem_filter]
    simp only [Finset.mem_univ, true_and]
    rfl
  · rw [rowDominantLayerCells, rowDominantLayerCells, ite_eq_right hrem, ite_eq_right hrem]
    rw [Finset.mem_filter, Finset.mem_filter]
    simp only [Finset.mem_univ, true_and]
    rfl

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

/-- Every finite-energy feasible target admits a rational approximation
with one positive floor on the full dominant support and energy at most
L+τ. Half the tolerance pays for a genuine mixture with the constructed
reference, half for exact-fiber rationalization. No finite energy of the
reference or connectivity assumption is required. -/
theorem gh_ig_positive_rational_energy_approx {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t) = r)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (δ : Potential m T) (c L : ℝ)
    (henergy : igProfileEnergyGeneral B δ c ≤ (L : EReal))
    (τ : ℝ) (hτ : 0 < τ) :
    ∃ C : RealTensor m T,
      ghIGLimitFeasible m T r high C ∧ igRationalTensor C ∧
      (∃ b : ℝ, 0 < b ∧ ∀ e ∈ rowDominantLayerCells high r, b ≤ C e) ∧
      igProfileEnergyGeneral C δ c ≤ ((L+τ : ℝ) : EReal) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨B₀, hB₀, _, b₀, hb₀, hfloor⟩ :=
    ig_positive_reference_exists hm hT hr hrm high hh
  have hL : 0 ≤ L := EReal.coe_le_coe_iff.mp
    ((ig_profile_energy_nonneg hm0 hT0 B δ c).trans henergy)
  have hhalf : 0 < τ/2 := by positivity
  have hsum : 0 < L+τ/2 := by linarith
  let η : ℝ := (τ/2)/(2*(L+τ/2))
  have hη0 : 0 < η := div_pos hhalf (mul_pos (by norm_num) hsum)
  have hη1 : η < 1 := by
    apply (div_lt_iff₀ (mul_pos (by norm_num : (0:ℝ)<2) hsum)).2
    nlinarith only [hL, hτ]
  have hmul : η*(L+τ/2) = τ/4 := by
    dsimp [η]
    field_simp
    ring
  have hbudget : L/(1-η) ≤ L+τ/2 := by
    apply (div_le_iff₀ (by linarith : 0 < 1-η)).2
    nlinarith only [hmul, hτ]
  let M : RealTensor m T := mixTensor η B B₀
  have hM : ghIGLimitFeasible m T r high M :=
    gh_ig_limit_feasible_mix high B B₀ hB hB₀ η hη0.le hη1.le
  have hMpos (e : Cell m T) (he : e ∈ rowDominantLayerCells high r) : 0 < M e :=
    ig_mix_tensor_pos_of_right B B₀ hB.1 η hη0 hη1.le e
      (lt_of_lt_of_le hb₀ (hfloor e he))
  have hMenergy : igProfileEnergyGeneral M δ c ≤ ((L+τ/2 : ℝ) : EReal) :=
    (ig_energy_mix_bound hm0 hT0 η hη0.le hη1 B B₀ hB₀.1 δ c L henergy).trans
      (EReal.coe_le_coe_iff.mpr hbudget)
  obtain ⟨C, hC, hrat, hzero, hCenergy⟩ :=
    gh_ig_rational_energy_additive_approx hm0 hT0 high M hM δ c
      (L+τ/2) hMenergy (τ/2) hhalf
  have hCpos : ∀ e ∈ rowDominantLayerCells high r, 0 < C e := by
    intro e he
    have hne : C e ≠ 0 := by
      intro hz
      exact (ne_of_gt (hMpos e he)) ((hzero e).1 hz)
    exact lt_of_le_of_ne (hC.1 e) (Ne.symm hne)
  obtain ⟨b, hb, hbound⟩ := positive_finset_uniform_lower_bound
    (rowDominantLayerCells high r) C hCpos
  refine ⟨C, hC, hrat, ⟨b, hb, hbound⟩, ?_⟩
  convert hCenergy using 1
  congr 1
  ring

end DegreeSix.GeneralTensor

#print axioms DegreeSix.GeneralTensor.positive_finset_uniform_lower_bound
#print axioms DegreeSix.GeneralTensor.row_dominant_cells_relabel_mem_iff
#print axioms DegreeSix.GeneralTensor.ig_canonical_reference_pos_on_dominant
#print axioms DegreeSix.GeneralTensor.ig_positive_reference_exists
#print axioms DegreeSix.GeneralTensor.gh_ig_positive_rational_energy_approx
