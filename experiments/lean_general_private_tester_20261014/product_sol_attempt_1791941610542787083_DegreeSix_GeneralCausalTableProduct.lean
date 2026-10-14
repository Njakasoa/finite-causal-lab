import DegreeSix.GeneralCausalFiniteSeed
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Logic.Equiv.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution pure bind map tv)

/-- Independent draws at every coordinate, including coordinates that an
    observed execution never visits. The empty coordinate product is one. -/
def finiteProductDistribution {N A : Type*} [Fintype N] [Fintype A]
    (p : N → Distribution A) : Distribution (N → A) where
  weight d := ∏ n, p n (d n)
  nonnegative d := Finset.prod_nonneg (fun n _ => (p n).nonnegative (d n))
  normalized := by
    rw [← Fintype.prod_sum]
    simp only [Distribution.normalized,Finset.prod_const_one]

/-- A coordinate constraint is either absent or specifies exactly one
    value, because the selected coordinate map is injective. -/
theorem finite_product_coordinate_sum {N A J : Type*}
    [Fintype N] [Fintype A] [Fintype J]
    (p : N → Distribution A) (e : J → N) (he : Function.Injective e)
    (v : J → A) (n : N) :
    (∑ a : A, if ∀ j, e j = n → a = v j then p n a else 0) =
      ∏ j : J, if e j = n then p n (v j) else 1 := by
  by_cases hn : ∃ j, e j = n
  · obtain ⟨j,hj⟩ := hn
    subst n
    have hc (a : A) : (∀ l, e l = e j → a = v l) ↔ a = v j := by
      constructor
      · intro h
        exact h j rfl
      · intro h l hl
        simpa only [he hl] using h
    simp only [hc]
    simp only [he.eq_iff]
    rw [Fintype.sum_ite_eq',Fintype.prod_ite_eq']
  · have hc : ∀ j, e j ≠ n := by simpa only [not_exists] using hn
    simp only [hc,IsEmpty.forall_iff,forall_const,ite_true,ite_false,
      Distribution.normalized,Finset.prod_const_one]

/-- The probability of every finite injective cylinder is exactly the
    product of the prescribed coordinate probabilities; zeros are retained. -/
theorem finite_product_cylinder {N A J : Type*}
    [Fintype N] [Fintype A] [Fintype J]
    (p : N → Distribution A) (e : J → N) (he : Function.Injective e)
    (v : J → A) :
    (∑ d : N → A, if ∀ j, d (e j) = v j then finiteProductDistribution p d else 0) =
      ∏ j : J, p (e j) (v j) := by
  have hfactor (d : N → A) :
      (if ∀ j, d (e j) = v j then finiteProductDistribution p d else 0) =
      ∏ n, if ∀ j, e j = n → d n = v j then p n (d n) else 0 := by
    rw [Fintype.prod_ite_zero]
    have hc : (∀ j, d (e j) = v j) ↔ (∀ n j, e j = n → d n = v j) := by
      constructor
      · intro h n j hj
        simpa only [← hj] using h j
      · intro h j
        exact h (e j) j rfl
    simp only [hc,finiteProductDistribution]
  simp_rw [hfactor]
  rw [← Fintype.prod_sum]
  simp_rw [finite_product_coordinate_sum p e he v]
  rw [Finset.prod_comm]
  apply Finset.prod_congr rfl
  intro j _
  exact Fintype.prod_ite_eq (e j) (fun n => p n (v j))

/-- All contingent decision nodes, distinguished by their external time. -/
abbrev DecisionNode (T : ℕ) (A O : Type*) := Σ t : Fin T, History A O t.val

def tableFunctionEquiv {T : ℕ} {A O : Type*} :
    DeterministicPolicy T A O ≃ (DecisionNode T A O → A) :=
  (Equiv.piCurry (fun (t : Fin T) (_ : History A O t.val) => A)).symm

/-- One finite initial private seed samples a whole deterministic table.
    Its coordinates are independent draws from the behavioral policy. -/
def tableProductDistribution {T : ℕ} {A O : Type*} [Fintype A] [Fintype O]
    (π : Policy T A O) : Distribution (DeterministicPolicy T A O) :=
  map tableFunctionEquiv.symm
    (finiteProductDistribution (fun n : DecisionNode T A O => π n.1 n.2))

theorem table_product_distribution_weight {T : ℕ} {A O : Type*}
    [Fintype A] [Fintype O] (π : Policy T A O) (d : DeterministicPolicy T A O) :
    tableProductDistribution π d =
      ∏ n : DecisionNode T A O, π n.1 n.2 (d n.1 n.2) := by
  simp [tableProductDistribution,DegreeSix.Causal.map,DegreeSix.Causal.bind,
    DegreeSix.Causal.pure,Equiv.eq_symm_apply,finiteProductDistribution,
    tableFunctionEquiv]

end DegreeSix.GeneralCausal
