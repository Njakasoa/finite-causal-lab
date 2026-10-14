import DegreeSix.MixedBinarySchedule
import DegreeSix.VariableIntegerSchedule
import DegreeSix.UniformFloorTensor

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.Balancing DegreeSix.FiniteAssignment

def residualDegree (q : ℕ) (t : Fin 3) (i : Labels) : ℕ :=
  if physicalSide t i=0 then roundDeficitLow q else roundDeficitHigh q

/-- A genuine central integer plan repairing the total margins of the floor
    tensor. Valid for every q≥5, all residues and zero deficits included. -/
theorem exists_uniform_residual_repair (q : ℕ) (hq : 5≤q) :
    ∃ D : IntegerPlan, centralPlan D ∧
      (∀ t i, integerMargin D 0 t i+integerMargin D 1 t i=residualDegree q t i) ∧
      mass (mergedTensor (planTensor D))=
        (roundResidueLow q+roundResidueHigh q : ℕ) ∧
      ∀ l i j k, planTensor D l i j k≤(roundResidueLow q+roundResidueHigh q : ℕ) := by
  have hi := rounding_deficit_identities q hq
  have hrow (t : Fin 3) : (∑ i, residualDegree q t i)=
      roundResidueLow q+roundResidueHigh q := by
    unfold residualDegree
    rw [uniform_natural_degree_sum]
    exact hi.2
  have hhigh (t : Fin 3) :
      (∑ i, if physicalSide t i=1 then residualDegree q t i else 0)=
        10*roundDeficitHigh q := uniform_natural_high_sum _ _ t
  obtain ⟨v,hv0,hv1,hc⟩ := exists_mixed_typed_schedule
    (roundResidueLow q) (roundResidueHigh q) (10*roundDeficitHigh q)
    (by omega) physicalSide (residualDegree q) hrow hhigh
  let layer : (Fin (roundResidueLow q) ⊕ Fin (roundResidueHigh q)) → Fin 2 :=
    Sum.elim (fun _ => 0) (fun _ => 1)
  let D := variableSchedulePlan layer v
  have hcentral : centralPlan D := by
    apply variable_schedule_central
    intro r
    apply (physical_allowed_iff (layer r) (v r)).mpr
    cases r with
    | inl r => exact hv0 r
    | inr r => exact hv1 r
  have hmass : mass (mergedTensor (planTensor D))=
      (roundResidueLow q+roundResidueHigh q : ℕ) := by
    rw [variable_schedule_mass,Fintype.card_sum,Fintype.card_fin,Fintype.card_fin]
  refine ⟨D,hcentral,?_,hmass,?_⟩
  · intro t i
    exact (variable_schedule_total_margin layer v t i).trans (hc t i)
  · intro l i j k
    rw [← hmass]
    exact plan_cell_le_merged_mass D l i j k

end DegreeSix.Tensor
