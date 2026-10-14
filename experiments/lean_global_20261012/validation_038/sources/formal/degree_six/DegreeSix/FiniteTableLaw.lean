import DegreeSix.FiniteDistributionCalculus
import Mathlib.Algebra.BigOperators.Ring.Finset

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {I A B : Type*} [Fintype I] [DecidableEq I] [Fintype A] [Fintype B]

/-- Sample one independent value at every node of a finite table. -/
def tableLaw (d : I → Distribution A) : Distribution (I → A) :=
  ⟨fun f => ∏ i, d i (f i),
    fun f => Finset.prod_nonneg (fun i _ => (d i).nonnegative (f i)),
    by
      rw [← Fintype.prod_sum]
      simp only [Distribution.normalized,Finset.prod_const_one]⟩

theorem table_law_weight (d : I → Distribution A) (f : I → A) :
    tableLaw d f=∏ i, d i (f i) := rfl

/-- A table sampled in advance has the prescribed law at every node,
    including nodes that a subsequent experiment never visits. -/
theorem table_law_marginal (d : I → Distribution A) (i : I) :
    map (fun f => f i) (tableLaw d)=d i := by
  apply distribution_ext
  intro a
  change (∑ f : I → A, (∏ j, d j (f j))*(if a=f i then 1 else 0))=d i a
  have he (f : I → A) :
      (∏ j, d j (f j))*(if a=f i then 1 else 0)=
        ∏ j, d j (f j)*(if j=i then (if a=f j then 1 else 0) else 1) := by
    rw [Finset.prod_mul_distrib]
    simp
  simp_rw [he]
  rw [← Fintype.prod_sum (fun (j : I) (b : A) =>
    d j b*(if j=i then (if a=b then 1 else 0) else 1))]
  have hs (j : I) : (∑ b : A, d j b*(if j=i then (if a=b then 1 else 0) else 1))=
      if j=i then d i a else 1 := by
    by_cases hj : j=i
    · subst j
      simp
    · simp only [hj,ite_false,mul_one,Distribution.normalized]
  simp_rw [hs]
  simp

theorem table_law_evaluation (d : I → Distribution A) (i : I)
    (k : A → Distribution B) :
    bind (tableLaw d) (fun f => k (f i))=bind (d i) k :=
  bind_evaluation_of_marginal _ _ _ (table_law_marginal d i) k

end DegreeSix.Causal
