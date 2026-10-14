import DegreeSix.PopulationComparison
import Mathlib.Algebra.BigOperators.Group.Finset.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]

def fiber (g : I → C) (c : C) : Finset I := Finset.univ.filter (fun i => g i=c)

def count (g : I → C) (c : C) : ℝ := (fiber g c).card

theorem sum_fibers (g : I → C) (f : I → ℝ) :
    (∑ c, ∑ i ∈ fiber g c, f i)=∑ i, f i := by
  exact Finset.sum_fiberwise Finset.univ g f

theorem sum_counts (g : I → C) (f : C → ℝ) :
    (∑ c, count g c*f c)=∑ i, f (g i) := by
  simpa [count, fiber] using Finset.sum_fiberwise' Finset.univ g f

theorem sum_fibers_dependent (g : I → C) (f : C → I → ℝ) :
    (∑ c, ∑ i ∈ fiber g c, f c i)=∑ i, f (g i) i := by
  rw [← sum_fibers g (fun i => f (g i) i)]
  apply Finset.sum_congr rfl
  intro c _
  apply Finset.sum_congr rfl
  intro i hi
  have h : g i=c := (Finset.mem_filter.mp hi).2
  rw [h]

def aggregate (g : Fin 3 → I → C) (B : Populations.CategoryWeights I) :
    Populations.CategoryWeights C := fun l a b c =>
  ∑ i ∈ fiber (g 0) a, ∑ j ∈ fiber (g 1) b, ∑ k ∈ fiber (g 2) c, B l i j k

/-- Exact push-forward against every category test, with no nonempty-fiber
    hypothesis. In particular absent categories are retained with zero mass. -/
theorem aggregate_test (g : Fin 3 → I → C) (B : Populations.CategoryWeights I)
    (l : Fin 2) (f : C → C → C → ℝ) :
    (∑ a, ∑ b, ∑ c, aggregate g B l a b c*f a b c)=
      ∑ i, ∑ j, ∑ k, B l i j k*f (g 0 i) (g 1 j) (g 2 k) := by
  simp only [aggregate, Finset.sum_mul]
  calc
    _ = ∑ a, ∑ b, ∑ i ∈ fiber (g 0) a, ∑ j ∈ fiber (g 1) b,
        ∑ c, ∑ k ∈ fiber (g 2) c, B l i j k*f a b c := by
      apply Finset.sum_congr rfl
      intro a _
      apply Finset.sum_congr rfl
      intro b _
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro i _
      exact Finset.sum_comm
    _ = ∑ a, ∑ i ∈ fiber (g 0) a, ∑ b, ∑ j ∈ fiber (g 1) b,
        ∑ k, B l i j k*f a b (g 2 k) := by
      conv_lhs => simp only [sum_fibers_dependent]
      apply Finset.sum_congr rfl
      intro a _
      exact Finset.sum_comm
    _ = _ := by simp only [sum_fibers_dependent]

def pull (g : Fin 3 → I → C) (x : Populations.Population C) :
    Populations.Population I := fun t i => x t (g t i)

def labeledObjective (B : Populations.CategoryWeights I)
    (δ p : Populations.Population I) : ℝ :=
  (∑ t, ∑ i, (2*δ t i*p t i-3*(p t i)^2))+
    ∑ l, ∑ i, ∑ j, ∑ k, B l i j k*(p 0 i+p 1 j+p 2 k)^2

/-- Restriction of the full labeled dual to category-constant potentials is
    exactly the population dual, not a numerical approximation. -/
theorem aggregate_objective (g : Fin 3 → I → C) (B : Populations.CategoryWeights I)
    (δ : C → ℝ) (x : Populations.Population C) :
    Populations.objective δ (fun t => count (g t)) (aggregate g B) x=
      labeledObjective B (fun t i => δ (g t i)) (pull g x) := by
  unfold Populations.objective labeledObjective pull
  congr 1
  · apply Finset.sum_congr rfl
    intro t _
    exact sum_counts (g t) (fun c => 2*δ c*x t c-3*(x t c)^2)
  · apply Finset.sum_congr rfl
    intro l _
    exact aggregate_test g B l (fun a b c => (x 0 a+x 1 b+x 2 c)^2)

end DegreeSix.Partitions
