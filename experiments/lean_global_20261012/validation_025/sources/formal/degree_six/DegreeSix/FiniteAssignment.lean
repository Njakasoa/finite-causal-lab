import Mathlib.Data.Fintype.EquivFin
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section

namespace DegreeSix.FiniteAssignment
open scoped BigOperators

variable {I C B : Type*} [Fintype I] [Fintype C] [Fintype B]
  [DecidableEq C] [DecidableEq B]

/-- Natural fiber counts, including empty source and target fibers. -/
def fiberCount (f : I → C) (c : C) : ℕ := ∑ i, if f i=c then 1 else 0

omit [Fintype I] [Fintype B] [DecidableEq B] in
theorem sigma_fiber_count (d : C → ℕ) (c : C) :
    fiberCount (fun x : Σ a, Fin (d a) => x.1) c=d c := by
  classical
  unfold fiberCount
  rw [Fintype.sum_sigma]
  change (∑ a : C, ∑ _ : Fin (d a), if a=c then (1 : ℕ) else 0)=d c
  simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  simp [mul_ite]

omit [Fintype B] [DecidableEq B] in
/-- A prescribed natural multiplicity table is realized on every finite set
    of the same cardinality. No positivity assumption on any multiplicity. -/
theorem exists_assignment (d : C → ℕ) (h : Fintype.card I=∑ c, d c) :
    ∃ f : I → C, ∀ c, fiberCount f c=d c := by
  classical
  let e : I ≃ Σ c, Fin (d c) := Fintype.equivOfCardEq (by simpa using h)
  refine ⟨fun i => (e i).1,fun c => ?_⟩
  exact (e.sum_comp (fun x => if x.1=c then (1 : ℕ) else 0)).trans
    (sigma_fiber_count d c)

omit [Fintype B] in
/-- Refine an existing type pattern into individual labels with prescribed
    multiplicities. Equality of each type count is the only hypothesis. -/
theorem exists_refined_assignment (pattern : I → B) (side : C → B) (d : C → ℕ)
    (h : ∀ b, fiberCount pattern b=∑ c, if side c=b then d c else 0) :
    ∃ f : I → C, (∀ i, side (f i)=pattern i) ∧ ∀ c, fiberCount f c=d c := by
  classical
  let P := Σ c, Fin (d c)
  have hc (b : B) : Fintype.card {x : P // side x.1=b}=
      ∑ c, if side c=b then d c else 0 := by
    rw [Fintype.card_subtype,Finset.card_eq_sum_ones,Finset.sum_filter]
    change (∑ x : Σ c, Fin (d c), if side x.1=b then 1 else 0)=_
    rw [Fintype.sum_sigma]
    change (∑ a : C, ∑ _ : Fin (d a), if side a=b then (1 : ℕ) else 0)=_
    simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
    simp [mul_ite]
  let e (b : B) : {i : I // pattern i=b} ≃ {x : P // side x.1=b} :=
    Fintype.equivOfCardEq (by
      rw [hc,Fintype.card_subtype,Finset.card_eq_sum_ones,Finset.sum_filter]
      exact h b)
  let E : I ≃ P := (Equiv.sigmaFiberEquiv pattern).symm.trans
    ((Equiv.sigmaCongrRight e).trans (Equiv.sigmaFiberEquiv (fun x : P => side x.1)))
  refine ⟨fun i => (E i).1,?_,fun c => ?_⟩
  · intro i
    exact (e (pattern i) ⟨i,rfl⟩).property
  · exact (E.sum_comp (fun x => if x.1=c then (1 : ℕ) else 0)).trans
      (sigma_fiber_count d c)

end DegreeSix.FiniteAssignment
