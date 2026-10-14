import DegreeSix.IntegerSchedule
import DegreeSix.BinarySchedule
import DegreeSix.PlanProfileConditions

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.FiniteAssignment

theorem physical_allowed_iff (l : Fin 2) (v : Fin 3 → Labels) :
    allowed l (v 0) (v 1) (v 2) ↔
      (∑ t, (physicalSide t (v t)).val)=l.val+1 := by
  simp only [Fin.sum_univ_three]
  rfl

/-- A central integer layer with arbitrary natural label degrees. The row
    sums and total high incidence suffice, without a positive-degree assumption. -/
theorem exists_central_layer_plan (l : Fin 2) (N : ℕ) (d : Fin 3 → Labels → ℕ)
    (hrow : ∀ t, (∑ i, d t i)=N)
    (hhigh : (∑ t, ∑ i, if physicalSide t i=1 then d t i else 0)=(l.val+1)*N) :
    ∃ A : IntegerPlan, centralPlan A ∧
      ∀ l' t i, integerMargin A l' t i=if l'=l then d t i else 0 := by
  obtain ⟨v,hv,hd⟩ := exists_typed_schedule l N physicalSide d hrow hhigh
  refine ⟨schedulePlan l v,?_,?_⟩
  · apply schedule_plan_central
    intro r
    exact (physical_allowed_iff l (v r)).mpr (hv r)
  · intro l' t i
    rw [schedule_plan_margin,hd]
    by_cases h : l'=l <;> simp [h,Ne.symm]

/-- Independent constructions of both central layers yield a single genuine
    integer plan with every prescribed layer margin. -/
theorem exists_central_plan_with_margins (N : Fin 2 → ℕ)
    (d : Fin 2 → Fin 3 → Labels → ℕ)
    (hrow : ∀ l t, (∑ i, d l t i)=N l)
    (hhigh : ∀ l, (∑ t, ∑ i, if physicalSide t i=1 then d l t i else 0)=
      (l.val+1)*N l) :
    ∃ A : IntegerPlan, centralPlan A ∧ ∀ l t i, integerMargin A l t i=d l t i := by
  have hex (l : Fin 2) := exists_central_layer_plan l (N l) (d l) (hrow l) (hhigh l)
  choose A hc hm using hex
  refine ⟨A 0++A 1,centralPlan_append (hc 0) (hc 1),?_⟩
  intro l t i
  rw [integerMargin_append,hm,hm]
  fin_cases l <;> simp

theorem sum_natural_complements {C : Type*} [Fintype C] (b d : C → ℕ)
    (hd : ∀ c, d c≤b c) : (∑ c, (b c-d c))+(∑ c, d c)=∑ c, b c := by
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro c _
  exact Nat.sub_add_cancel (hd c)

theorem physical_high_natural_count (t : Fin 3) :
    (∑ i : Labels, if physicalSide t i=1 then (1 : ℕ) else 0)=10 := by
  fin_cases t <;> decide

theorem physical_total_degree_sum (q : ℕ) (t : Fin 3) :
    (∑ i : Labels, (q+(physicalSide t i).val))=16*q+10 := by
  simp only [physical_side_indicator,Finset.sum_add_distrib,high_indicator_sum,
    Finset.sum_const,Finset.card_univ,Fintype.card_fin,smul_eq_mul]

theorem physical_high_degree_sum (q : ℕ) (t : Fin 3) :
    (∑ i : Labels, if physicalSide t i=1 then q+(physicalSide t i).val else 0)=
      10*(q+1) := by
  have he (i : Labels) :
      (if physicalSide t i=1 then q+(physicalSide t i).val else 0)=
        (q+1)*(if physicalSide t i=1 then (1 : ℕ) else 0) := by
    by_cases h : physicalSide t i=1 <;> simp [h]
  simp only [he,← Finset.mul_sum,physical_high_natural_count]
  omega

end DegreeSix.Balancing
