import DegreeSix.GeneralPopulationConvex
import Mathlib.Data.Fintype.Pi
import Mathlib.Data.Fintype.Prod

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation
open scoped BigOperators

variable {M C L : Type*} [Fintype M] [DecidableEq M] [Fintype C] [Fintype L]

def permPopulation (π : M ≃ M) (n : Population M C) : Population M C :=
  fun t c => n (π t) c

def cellPermutation (π : M ≃ M) : (L × (M → C)) ≃ (L × (M → C)) where
  toFun e := (e.1,fun t => e.2 (π t))
  invFun e := (e.1,fun t => e.2 (π.symm t))
  left_inv e := by
    apply Prod.ext
    · rfl
    · funext t; exact congrArg e.2 (π.apply_symm_apply t)
  right_inv e := by
    apply Prod.ext
    · rfl
    · funext t; exact congrArg e.2 (π.symm_apply_apply t)

def permWeights (π : M ≃ M) (β : Weights (L × (M → C))) : Weights (L × (M → C)) :=
  fun e => β (e.1,fun t => e.2 (π.symm t))

theorem margin_permutation (π : M ≃ M) (β : Weights (L × (M → C)))
    (l : L) (t : M) (c : C) :
    margin Prod.snd Prod.fst (permWeights π β) l t c=
      margin Prod.snd Prod.fst β l (π t) c := by
  classical
  let F : L × (M → C) → ℝ := fun e => if e.1=l ∧ e.2 (π t)=c then β e else 0
  unfold margin permWeights
  calc
    _=∑ e, F (cellPermutation π.symm e) := by
      apply Finset.sum_congr rfl
      intro e _
      simp [F,cellPermutation]
    _=∑ e, F e := Equiv.sum_comp (cellPermutation π.symm) F
    _=_ := rfl

theorem objective_permutation (π : M ≃ M) (horizon : ℝ) (δ : C → ℝ)
    (n : Population M C) (β : Weights (L × (M → C))) (x : Population M C) :
    objective Prod.snd horizon δ (permPopulation π n) (permWeights π β) x=
      objective Prod.snd horizon δ n β (permPopulation π.symm x) := by
  classical
  have hp : (∑ t, ∑ c, n (π t) c*(2*δ c*x t c-horizon*(x t c)^2))=
      ∑ t, ∑ c, n t c*(2*δ c*x (π.symm t) c-horizon*(x (π.symm t) c)^2) := by
    simpa only [Equiv.symm_apply_apply] using Equiv.sum_comp π
      (fun t => ∑ c, n t c*(2*δ c*x (π.symm t) c-horizon*(x (π.symm t) c)^2))
  let F : L × (M → C) → ℝ := fun e => β e*(∑ t, x (π.symm t) (e.2 t))^2
  have he : (∑ e, permWeights π β e*(∑ t, x t (e.2 t))^2)=∑ e, F e := by
    calc
      _=∑ e, F (cellPermutation π.symm e) := by
        apply Finset.sum_congr rfl
        intro e _
        have hs := Equiv.sum_comp π.symm (fun t => x t (e.2 t))
        dsimp only [F,cellPermutation,Equiv.coe_fn_mk,permWeights]
        rw [hs]
      _=_ := Equiv.sum_comp (cellPermutation π.symm) F
  unfold objective
  change _+_= _+_
  rw [show (∑ t, ∑ c, permPopulation π n t c*(2*δ c*x t c-horizon*(x t c)^2))=
    ∑ t, ∑ c, n t c*(2*δ c*permPopulation π.symm x t c-horizon*(permPopulation π.symm x t c)^2)
    from hp]
  exact congrArg (fun a => (∑ t, ∑ c, n t c*
    (2*δ c*permPopulation π.symm x t c-horizon*(permPopulation π.symm x t c)^2))+a) he

theorem feasible_permutation (π : M ≃ M) {u : L → C → ℝ}
    {allowed : L × (M → C) → Prop} {n : Population M C} {β : Weights (L × (M → C))}
    (hβ : Feasible Prod.snd Prod.fst u allowed n β)
    (ha : ∀ e, allowed (cellPermutation π.symm e) ↔ allowed e) :
    Feasible Prod.snd Prod.fst u allowed (permPopulation π n) (permWeights π β) := by
  refine ⟨fun t c => hβ.1 (π t) c,fun e => hβ.2.1 _,?_,?_⟩
  · intro e he
    exact hβ.2.2.1 _ (fun hc => he ((ha e).mp hc))
  · intro l t c
    rw [margin_permutation,hβ.2.2.2]
    rfl

/-- Reindexing produces a genuine feasible coupling and bounds every potential. -/
theorem certificate_permutation (π : M ≃ M) {u : L → C → ℝ}
    {allowed : L × (M → C) → Prop} {horizon : ℝ} {δ : C → ℝ}
    {n : Population M C} {R : ℝ}
    (h : Certificate Prod.snd Prod.fst u allowed horizon δ n R)
    (ha : ∀ e, allowed (cellPermutation π.symm e) ↔ allowed e) :
    Certificate Prod.snd Prod.fst u allowed horizon δ (permPopulation π n) R := by
  obtain ⟨β,hβ,hR⟩ := h
  refine ⟨permWeights π β,feasible_permutation π hβ ha,?_⟩
  intro x
  rw [objective_permutation]
  exact hR (permPopulation π.symm x)

end DegreeSix.GeneralPopulation
