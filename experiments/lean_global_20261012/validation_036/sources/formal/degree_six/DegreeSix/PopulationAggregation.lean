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

theorem margin_test (B : Populations.CategoryWeights I) (l : Fin 2) (t : Fin 3)
    (f : Populations.Population I) :
    (∑ i, Populations.categoryMargin B l t i*f t i)=
      ∑ i, ∑ j, ∑ k, B l i j k*(![f 0 i,f 1 j,f 2 k] t) := by
  fin_cases t
  · simp [Populations.categoryMargin,Finset.sum_mul]
  · change (∑ j, (∑ i, ∑ k, B l i j k)*f 1 j)=
      ∑ i, ∑ j, ∑ k, B l i j k*f 1 j
    simp only [Finset.sum_mul]
    exact Finset.sum_comm
  · change (∑ k, (∑ i, ∑ j, B l i j k)*f 2 k)=_
    simp only [Finset.sum_mul]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro i _
    exact Finset.sum_comm

theorem aggregate_margin_test (g : Fin 3 → I → C) (B : Populations.CategoryWeights I)
    (l : Fin 2) (t : Fin 3) (f : C → ℝ) :
    (∑ c, Populations.categoryMargin (aggregate g B) l t c*f c)=
      ∑ i, Populations.categoryMargin B l t i*f (g t i) := by
  rw [margin_test _ _ _ (fun _ => f),margin_test _ _ _ (fun t i => f (g t i))]
  fin_cases t
  · exact aggregate_test g B l (fun a _ _ => f a)
  · exact aggregate_test g B l (fun _ b _ => f b)
  · exact aggregate_test g B l (fun _ _ c => f c)

theorem aggregate_margin (g : Fin 3 → I → C) (B : Populations.CategoryWeights I)
    (l : Fin 2) (t : Fin 3) (c : C) :
    Populations.categoryMargin (aggregate g B) l t c=
      ∑ i ∈ fiber (g t) c, Populations.categoryMargin B l t i := by
  have h := aggregate_margin_test g B l t (fun a => if a=c then 1 else 0)
  simpa [fiber,Finset.sum_filter,mul_ite] using h

/-- Labeled feasibility for any finite label set, all layer margins separately,
    and any category support. No symmetry or positive-rank assumption. -/
def LabeledFeasible (u : Fin 2 → C → ℝ)
    (allowed : Fin 2 → C → C → C → Prop) (g : Fin 3 → I → C)
    (B : Populations.CategoryWeights I) : Prop :=
  (∀ l i j k, 0≤B l i j k) ∧
  (∀ l i j k, ¬allowed l (g 0 i) (g 1 j) (g 2 k) → B l i j k=0) ∧
  (∀ l t i, Populations.categoryMargin B l t i=u l (g t i))

theorem aggregate_feasible {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {B : Populations.CategoryWeights I} (hB : LabeledFeasible u allowed g B) :
    Populations.Feasible u allowed (fun t => count (g t)) (aggregate g B) := by
  refine ⟨?_,?_,?_⟩
  · intro l a b c
    exact Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ =>
      Finset.sum_nonneg (fun k _ => hB.1 l i j k)))
  · intro l a b c ha
    apply Finset.sum_eq_zero
    intro i hi
    apply Finset.sum_eq_zero
    intro j hj
    apply Finset.sum_eq_zero
    intro k hk
    apply hB.2.1 l i j k
    simpa only [(Finset.mem_filter.mp hi).2,(Finset.mem_filter.mp hj).2,
      (Finset.mem_filter.mp hk).2] using ha
  · intro l t c
    have h := aggregate_margin_test g B l t (fun a => if a=c then 1 else 0)
    simp only [hB.2.2] at h
    rw [← sum_counts (g t) (fun a => u l a*(if a=c then 1 else 0))] at h
    simpa [mul_ite] using h

def labeledEnergy (B : Populations.CategoryWeights I)
    (δ : Populations.Population I) : EReal :=
  ⨆ p : Populations.Population I, (labeledObjective B δ p : EReal)

def populationEnergy (δ : C → ℝ) (n : Populations.Population C)
    (β : Populations.CategoryWeights C) : EReal :=
  ⨆ x : Populations.Population C, (Populations.objective δ n β x : EReal)

/-- Push-forward gives the lower comparison including infinite energies.
    The reverse direction requires the separately constructed uniform lift. -/
theorem aggregate_energy_le (g : Fin 3 → I → C) (B : Populations.CategoryWeights I)
    (δ : C → ℝ) :
    populationEnergy δ (fun t => count (g t)) (aggregate g B)≤
      labeledEnergy B (fun t i => δ (g t i)) := by
  apply iSup_le
  intro x
  rw [aggregate_objective]
  exact le_iSup_of_le (pull g x) le_rfl

theorem aggregate_bound (g : Fin 3 → I → C) (B : Populations.CategoryWeights I)
    (δ : C → ℝ) (R : ℝ)
    (h : ∀ p, labeledObjective B (fun t i => δ (g t i)) p≤R) :
    Populations.Bound δ (fun t => count (g t)) (aggregate g B) R := by
  intro x
  rw [aggregate_objective]
  exact h (pull g x)

end DegreeSix.Partitions
