import DegreeSix.GeneralCausalTableRealization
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
def finiteProductDistribution {N A : Type*} [Fintype N] [Fintype A] [DecidableEq N]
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
    simp [hc,Distribution.normalized]

/-- The probability of every finite injective cylinder is exactly the
    product of the prescribed coordinate probabilities; zeros are retained. -/
theorem finite_product_cylinder {N A J : Type*}
    [Fintype N] [Fintype A] [Fintype J] [DecidableEq N]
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
  rw [← Fintype.prod_sum (fun n a =>
    if ∀ j, e j = n → a = v j then p n a else 0)]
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
    (π : Policy T A O) : Distribution (DeterministicPolicy T A O) where
  weight d := ∏ n : DecisionNode T A O, π n.1 n.2 (d n.1 n.2)
  nonnegative d := Finset.prod_nonneg (fun n _ => (π n.1 n.2).nonnegative _)
  normalized := by
    calc
      (∑ d : DeterministicPolicy T A O,
          ∏ n : DecisionNode T A O, π n.1 n.2 (d n.1 n.2)) =
          ∑ f : DecisionNode T A O → A, ∏ n, π n.1 n.2 (f n) :=
        Fintype.sum_equiv tableFunctionEquiv _ _ (fun _ => rfl)
      _ = 1 := by
        rw [← Fintype.prod_sum]
        simp only [Distribution.normalized,Finset.prod_const_one]

theorem table_product_distribution_weight {T : ℕ} {A O : Type*}
    [Fintype A] [Fintype O] (π : Policy T A O) (d : DeterministicPolicy T A O) :
    tableProductDistribution π d =
      ∏ n : DecisionNode T A O, π n.1 n.2 (d n.1 n.2) := rfl

/-- Every injective cylinder of contingent decisions has the expected
    independent product mass, including null coordinate probabilities. -/
theorem table_product_cylinder {T : ℕ} {A O J : Type*}
    [Fintype A] [Fintype O] [Fintype J]
    (π : Policy T A O) (e : J → DecisionNode T A O) (he : Function.Injective e)
    (v : J → A) :
    (∑ d : DeterministicPolicy T A O,
      if ∀ j, d (e j).1 (e j).2 = v j then tableProductDistribution π d else 0) =
      ∏ j, π (e j).1 (e j).2 (v j) := by
  classical
  calc
    _ = ∑ f : DecisionNode T A O → A,
        if ∀ j, f (e j) = v j then
          finiteProductDistribution (fun n : DecisionNode T A O => π n.1 n.2) f else 0 :=
      Fintype.sum_equiv tableFunctionEquiv _ _ (fun _ => rfl)
    _ = _ := finite_product_cylinder _ e he v

/-- Nodes encountered along a history have distinct external times. -/
def visitedDecisionNode {T k : ℕ} {A O : Type*} (hk : k ≤ T)
    (h : History A O k) (j : Fin k) : DecisionNode T A O :=
  ⟨⟨j.val,Nat.lt_of_lt_of_le j.isLt hk⟩,historyPrefix h j⟩

theorem visitedDecisionNode_injective {T k : ℕ} {A O : Type*}
    (hk : k ≤ T) (h : History A O k) : Function.Injective (visitedDecisionNode hk h) := by
  intro j j' he
  exact Fin.ext (congrArg (fun n : DecisionNode T A O => n.1.val) he)

theorem realizationWeight_eq_product {T : ℕ} {A O : Type*} [Fintype A]
    (π : Policy T A O) (k : ℕ) (hk : k ≤ T) (h : History A O k) :
    realizationWeight π k hk h =
      ∏ j : Fin k, π ⟨j.val,Nat.lt_of_lt_of_le j.isLt hk⟩ (historyPrefix h j) (h j).1 := by
  induction k with
  | zero => simp
  | succ k ih =>
      obtain ⟨h0,a,y,rfl⟩ := history_snoc_cases h
      rw [realizationWeight_snoc,ih,Fin.prod_univ_castSucc]
      simp

/-- This table law is fixed from the behavioral policy before every
    machine, preparation or label; no posterior is used. -/
theorem compatibleWeight_tableProductDistribution {T : ℕ} {A O : Type*}
    [Fintype A] [Fintype O] (π : Policy T A O)
    (k : ℕ) (hk : k ≤ T) (h : History A O k) :
    compatibleWeight (tableProductDistribution π) k hk h=realizationWeight π k hk h := by
  rw [realizationWeight_eq_product]
  calc
    _ = ∑ d : DeterministicPolicy T A O,
        if ∀ j : Fin k, d (visitedDecisionNode hk h j).1
            (visitedDecisionNode hk h j).2 = (h j).1 then
          tableProductDistribution π d else 0 := by
      apply Finset.sum_congr rfl
      intro d _
      by_cases hc : tableCompatible d k hk h
      · have he : ∀ j : Fin k, d (visitedDecisionNode hk h j).1
            (visitedDecisionNode hk h j).2 = (h j).1 := hc
        simp only [if_pos hc,if_pos he]
      · have he : ¬ ∀ j : Fin k, d (visitedDecisionNode hk h j).1
            (visitedDecisionNode hk h j).2 = (h j).1 := hc
        simp only [if_neg hc,if_neg he]
    _ = _ := table_product_cylinder π (visitedDecisionNode hk h)
      (visitedDecisionNode_injective hk h) (fun j => (h j).1)

/-- Behavioral randomization is represented by one independent finite
    table seed for every actual prefix/state law simultaneously. -/
theorem prefixLaw_eq_tableProductMixture {T : ℕ} {L S A O : Type*}
    [Fintype S] [Fintype A] [Fintype O]
    (π : Policy T A O) (M : Machine T L S A O) (i : L) (k : ℕ) (hk : k ≤ T) :
    prefixLaw M π i k hk=mixedPrefixLaw M (tableProductDistribution π) i k hk := by
  apply DegreeSix.Causal.distribution_ext
  rintro ⟨h,s⟩
  rw [prefixLaw_factorization,mixedPrefixLaw_factorization,
    compatibleWeight_tableProductDistribution]

theorem transcriptLaw_eq_tableProductMixture {T : ℕ} {L S A O : Type*}
    [Fintype S] [Fintype A] [Fintype O]
    (π : Policy T A O) (M : Machine T L S A O) (i : L) :
    transcriptLaw M π i=mixedTranscriptLaw M (tableProductDistribution π) i := by
  apply DegreeSix.Causal.distribution_ext
  intro h
  rw [transcriptLaw_factorization,mixedTranscriptLaw_factorization,
    compatibleWeight_tableProductDistribution]

/-- The same initial table distribution realizes all preparation laws
    for all machines, including the ideal machine. -/
theorem preparationLaw_eq_tableProductMixture {T : ℕ} {L S A O : Type*}
    [Fintype L] [Fintype S] [Fintype A] [Fintype O]
    (π : Policy T A O) (M : Machine T L S A O) (ρ : Distribution L) :
    preparationLaw M π ρ=mixedPreparationLaw M (tableProductDistribution π) ρ := by
  apply DegreeSix.Causal.distribution_ext
  intro h
  rw [preparationLaw_factorization,mixedPreparationLaw_factorization,
    compatibleWeight_tableProductDistribution]

end DegreeSix.GeneralCausal
