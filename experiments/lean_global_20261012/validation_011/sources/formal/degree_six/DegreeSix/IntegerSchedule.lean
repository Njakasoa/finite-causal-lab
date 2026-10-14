import DegreeSix.IntegerPlan
import DegreeSix.FiniteAssignment

set_option autoImplicit false
noncomputable section

namespace DegreeSix.Coupling
open scoped BigOperators
open DegreeSix.FiniteAssignment

/-- A finite schedule is converted to genuine cells of an integer plan;
    repetitions represent parallel cells, each with natural mass one. -/
def schedulePlan {N : ℕ} (l : Fin 2) (v : Fin N → Fin 3 → Labels) : IntegerPlan :=
  List.ofFn fun r => {layer:=l,vertex:=v r,mass:=1}

theorem schedule_plan_margin {N : ℕ} (l l' : Fin 2)
    (v : Fin N → Fin 3 → Labels) (t : Fin 3) (i : Labels) :
    integerMargin (schedulePlan l v) l' t i=
      if l=l' then fiberCount (fun r => v r t) i else 0 := by
  classical
  simp only [integerMargin,schedulePlan,List.map_ofFn,List.sum_ofFn]
  change (∑ r : Fin N, if l=l' ∧ v r t=i then (1 : ℕ) else 0)=_
  by_cases h : l=l'
  · simp [h,fiberCount]
  · simp [h]

theorem schedule_plan_central {N : ℕ} (l : Fin 2)
    (v : Fin N → Fin 3 → Labels)
    (hv : ∀ r, allowed l (v r 0) (v r 1) (v r 2)) :
    centralPlan (schedulePlan l v) := by
  intro c hc
  obtain ⟨r,rfl⟩ := List.mem_ofFn.mp hc
  exact hv r

/-- Every layer margin is counted on the schedule itself, including N=0. -/
theorem schedule_plan_fiber_counts {N : ℕ} (l : Fin 2)
    (v : Fin N → Fin 3 → Labels) (d : Fin 3 → Labels → ℕ)
    (hd : ∀ t i, fiberCount (fun r => v r t) i=d t i) :
    (∀ t i, integerMargin (schedulePlan l v) l t i=d t i) ∧
    (∀ l', l'≠l → ∀ t i, integerMargin (schedulePlan l v) l' t i=0) := by
  constructor
  · intro t i
    rw [schedule_plan_margin,ite_eq_left rfl,hd]
  · intro l' h t i
    rw [schedule_plan_margin,ite_eq_right (Ne.symm h)]

end DegreeSix.Coupling
