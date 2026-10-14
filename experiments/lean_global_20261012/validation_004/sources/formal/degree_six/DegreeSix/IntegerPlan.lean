import DegreeSix.CouplingLift

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators

structure IntegerCell where
  layer : Fin 2
  vertex : Fin 3 → Labels
  mass : ℕ

abbrev IntegerPlan := List IntegerCell

def integerMargin (A : IntegerPlan) (l : Fin 2) (t : Fin 3) (i : Labels) : ℕ :=
  (A.map fun c => if c.layer=l ∧ c.vertex t=i then c.mass else 0).sum

def centralPlan (A : IntegerPlan) : Prop :=
  ∀ c ∈ A, allowed c.layer (c.vertex 0) (c.vertex 1) (c.vertex 2)

def scalePlan (k : ℕ) (A : IntegerPlan) : IntegerPlan :=
  A.map fun c => {c with mass := k*c.mass}

def atom (c : IntegerCell) : Weights := fun l i j k =>
  if l=c.layer ∧ i=c.vertex 0 ∧ j=c.vertex 1 ∧ k=c.vertex 2 then c.mass else 0

def planTensor (A : IntegerPlan) : Weights :=
  fun l i j k => (A.map fun c => atom c l i j k).sum

theorem integerMargin_append (A D : IntegerPlan) (l : Fin 2) (t : Fin 3) (i : Labels) :
    integerMargin (A++D) l t i=integerMargin A l t i+integerMargin D l t i := by
  simp [integerMargin]

theorem integerMargin_scale (k : ℕ) (A : IntegerPlan) (l : Fin 2) (t : Fin 3) (i : Labels) :
    integerMargin (scalePlan k A) l t i=k*integerMargin A l t i := by
  induction A with
  | nil => simp [integerMargin,scalePlan]
  | cons c A ih =>
    simp only [scalePlan,List.map_cons,integerMargin,List.map_cons,List.sum_cons] at *
    rw [ih,mul_add]
    split <;> simp_all

theorem centralPlan_append {A D : IntegerPlan} (hA : centralPlan A) (hD : centralPlan D) :
    centralPlan (A++D) := by
  intro c hc
  rcases List.mem_append.mp hc with h | h
  · exact hA c h
  · exact hD c h

theorem centralPlan_scale (k : ℕ) {A : IntegerPlan} (hA : centralPlan A) :
    centralPlan (scalePlan k A) := by
  intro c hc
  obtain ⟨d,hd,rfl⟩ := List.mem_map.mp hc
  exact hA d hd

theorem atom_nonneg (c : IntegerCell) (l : Fin 2) (i j k : Labels) :
    0 ≤ atom c l i j k := by
  unfold atom
  split <;> positivity

theorem atom_margin (c : IntegerCell) (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin (atom c) l t i = (if c.layer=l ∧ c.vertex t=i then c.mass else 0 : ℕ) := by
  fin_cases t <;>
    simp [margin,atom,ite_and,eq_comm,Finset.sum_ite_irrel]

theorem margin_add (B C : Weights) (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin (B+C) l t i=margin B l t i+margin C l t i := by
  fin_cases t <;> simp [margin,Pi.add_apply,Finset.sum_add_distrib]

theorem planTensor_margin (A : IntegerPlan) (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin (planTensor A) l t i=(integerMargin A l t i : ℝ) := by
  induction A with
  | nil => fin_cases t <;> simp [planTensor,integerMargin,margin]
  | cons c A ih =>
    have ht : planTensor (c::A)=atom c+planTensor A := by
      funext l i j k
      simp [planTensor]
    rw [ht,margin_add,atom_margin,ih]
    simp [integerMargin]

theorem planTensor_nonneg (A : IntegerPlan) (l : Fin 2) (i j k : Labels) :
    0 ≤ planTensor A l i j k := by
  exact List.sum_nonneg (fun x hx => by
    obtain ⟨c,_,rfl⟩ := List.mem_map.mp hx
    exact atom_nonneg c l i j k)

theorem planTensor_supported {A : IntegerPlan} (hA : centralPlan A)
    (l : Fin 2) (i j k : Labels) (hn : ¬allowed l i j k) : planTensor A l i j k=0 := by
  unfold planTensor
  apply List.sum_eq_zero
  intro x hx
  obtain ⟨c,hc,rfl⟩ := List.mem_map.mp hx
  unfold atom
  split
  · rename_i h
    obtain ⟨rfl,rfl,rfl,rfl⟩ := h
    exact (hn (hA c hc)).elim
  · rfl

/-- Every cell of the real tensor has an explicit natural multiplicity. -/
theorem planTensor_integral (A : IntegerPlan) (l : Fin 2) (i j k : Labels) :
    ∃ n : ℕ, planTensor A l i j k=(n : ℝ) := by
  refine ⟨(A.map fun c => if l=c.layer ∧ i=c.vertex 0 ∧ j=c.vertex 1 ∧ k=c.vertex 2
    then c.mass else 0).sum,?_⟩
  simp [planTensor,atom,Function.comp_def,apply_ite]

end DegreeSix.Coupling
