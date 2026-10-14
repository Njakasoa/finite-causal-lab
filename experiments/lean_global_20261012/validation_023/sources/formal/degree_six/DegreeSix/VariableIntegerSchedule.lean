import DegreeSix.IntegerSchedule
import DegreeSix.TensorPlanBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators
open DegreeSix.FiniteAssignment

/-- A finite schedule whose central layer may vary from row to row. -/
def variableSchedulePlan {I : Type*} [Fintype I] (l : I → Fin 2)
    (v : I → Fin 3 → Labels) : IntegerPlan :=
  List.ofFn fun r : Fin (Fintype.card I) =>
    {layer:=l ((Fintype.equivFin I).symm r),
     vertex:=v ((Fintype.equivFin I).symm r),mass:=1}

theorem variable_schedule_margin {I : Type*} [Fintype I] (l : I → Fin 2)
    (v : I → Fin 3 → Labels) (a : Fin 2) (t : Fin 3) (i : Labels) :
    integerMargin (variableSchedulePlan l v) a t i=
      ∑ r, if l r=a ∧ v r t=i then 1 else 0 := by
  classical
  simp only [integerMargin,variableSchedulePlan,List.map_ofFn,List.sum_ofFn]
  exact (Fintype.equivFin I).symm.sum_comp
    (fun r => if l r=a ∧ v r t=i then (1 : ℕ) else 0)

theorem variable_schedule_total_margin {I : Type*} [Fintype I] (l : I → Fin 2)
    (v : I → Fin 3 → Labels) (t : Fin 3) (i : Labels) :
    integerMargin (variableSchedulePlan l v) 0 t i+
      integerMargin (variableSchedulePlan l v) 1 t i=fiberCount (fun r => v r t) i := by
  classical
  rw [variable_schedule_margin,variable_schedule_margin,← Finset.sum_add_distrib]
  unfold fiberCount
  apply Finset.sum_congr rfl
  intro r _
  generalize l r=a
  fin_cases a <;> simp

theorem variable_schedule_central {I : Type*} [Fintype I] (l : I → Fin 2)
    (v : I → Fin 3 → Labels)
    (hv : ∀ r, allowed (l r) (v r 0) (v r 1) (v r 2)) :
    centralPlan (variableSchedulePlan l v) := by
  intro c hc
  obtain ⟨r,rfl⟩ := List.mem_ofFn.mp hc
  exact hv _

theorem natural_fiber_count_sum {I C : Type*} [Fintype I] [Fintype C]
    [DecidableEq C] (v : I → C) : (∑ c, fiberCount v c)=Fintype.card I := by
  classical
  unfold fiberCount
  rw [Finset.sum_comm]
  simp

theorem variable_schedule_mass {I : Type*} [Fintype I] (l : I → Fin 2)
    (v : I → Fin 3 → Labels) :
    Tensor.mass (Tensor.mergedTensor (planTensor (variableSchedulePlan l v)))=
      (Fintype.card I : ℝ) := by
  rw [← Tensor.sum_margins _ 0]
  simp only [Tensor.merged_tensor_margin,planTensor_margin,← Nat.cast_add,
    variable_schedule_total_margin,← Nat.cast_sum,natural_fiber_count_sum]

/-- Every plan cell is bounded by the total mass of its merged tensor. -/
theorem plan_cell_le_merged_mass (A : IntegerPlan) (l : Fin 2) (i j k : Labels) :
    planTensor A l i j k≤Tensor.mass (Tensor.mergedTensor (planTensor A)) := by
  calc
    _ ≤ Tensor.mergedTensor (planTensor A) (i,j,k) :=
      Finset.single_le_sum (fun a _ => planTensor_nonneg A a i j k) (Finset.mem_univ l)
    _ ≤ _ := Finset.single_le_sum (fun e _ => Finset.sum_nonneg
      (fun a _ => planTensor_nonneg A a e.1 e.2.1 e.2.2)) (Finset.mem_univ (i,j,k))

end DegreeSix.Coupling
