import DegreeSix.GeneralPopulationConvex
import DegreeSix.PopulationEnergy
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.BigOperators.GroupWithZero.Finset

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Product
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Category]

def categoryMap (g : Mode → Label → Category) (a : Mode → Label) : Mode → Category :=
  fun t => g t (a t)

/-- Uniform disaggregation uses only the actual category fiber of each label.
    No positivity is required of absent categories. -/
def uniformLift (g : Mode → Label → Category)
    (β : Layer × (Mode → Category) → ℝ) : Layer × (Mode → Label) → ℝ :=
  fun z => β (z.1,categoryMap g z.2) /
    ∏ t, Partitions.count (g t) (g t (z.2 t))

def Supported (g : Mode → Label → Category)
    (β : Layer × (Mode → Category) → ℝ) : Prop :=
  ∀ l e t, Partitions.count (g t) (e t)=0 → β (l,e)=0

def aggregate (g : Mode → Label → Category)
    (B : Layer × (Mode → Label) → ℝ) : Layer × (Mode → Category) → ℝ := by
  classical
  exact fun z => ∑ a, if categoryMap g a=z.2 then B (z.1,a) else 0

omit [Fintype Category] [Fintype Layer] [DecidableEq Mode] in
theorem uniform_denominator_pos (g : Mode → Label → Category) (a : Mode → Label) :
    0 < ∏ t, Partitions.count (g t) (g t (a t)) := by
  classical
  exact Finset.prod_pos (fun t _ => Partitions.count_pos_at (g t) (a t))

omit [Fintype Category] [Fintype Layer] [DecidableEq Mode] in
theorem uniform_nonneg (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hβ : ∀ z, 0≤β z) :
    ∀ z, 0≤uniformLift g β z := by
  intro z
  exact div_nonneg (hβ _) (uniform_denominator_pos g z.2).le

omit [Fintype Category] [Fintype Layer] in
/-- Fubini for all finite modes. Empty fibers contribute zero, and an empty
    mode type retains the conventional empty product equal to one. -/
theorem fiber_product (g : Mode → Label → Category) (e : Mode → Category)
    (f : Mode → Label → ℝ) :
    (∑ a : Mode → Label, if categoryMap g a=e then ∏ t, f t (a t) else 0)=
      ∏ t, ∑ i ∈ Partitions.fiber (g t) (e t), f t i := by
  classical
  calc
    _ = ∑ a : Mode → Label, ∏ t, if g t (a t)=e t then f t (a t) else 0 := by
      apply Finset.sum_congr rfl
      intro a _
      rw [Fintype.prod_ite_zero]
      congr 1
      exact propext ⟨fun h t => congrFun h t,fun h => funext h⟩
    _ = ∏ t, ∑ i, if g t i=e t then f t i else 0 :=
      (Fintype.prod_sum (fun t i => if g t i=e t then f t i else 0)).symm
    _ = _ := by simp only [Partitions.fiber,Finset.sum_filter]

omit [Fintype Category] [Fintype Layer] in
/-- Exact product test on one category cell. Unlike aggregation of masses,
    this identity needs no support hypothesis: absent fibers have zero average. -/
theorem uniform_product_fiber (g : Mode → Label → Category)
    (β : Layer × (Mode → Category) → ℝ) (l : Layer) (e : Mode → Category)
    (p : Mode → Label → ℝ) :
    (∑ a : Mode → Label, if categoryMap g a=e then
      uniformLift g β (l,a)*(∏ t, p t (a t)) else 0)=
      β (l,e)*(∏ t, Partitions.average (g t) (p t) (e t)) := by
  classical
  have heq (a : Mode → Label) (h : categoryMap g a=e) :
      uniformLift g β (l,a)=β (l,e)/(∏ t, Partitions.count (g t) (e t)) := by
    unfold uniformLift
    change β (l,categoryMap g a)/(∏ t, Partitions.count (g t) (categoryMap g a t))=_
    rw [h]
  calc
    _ = (β (l,e)/(∏ t, Partitions.count (g t) (e t)))*
        ∑ a : Mode → Label, if categoryMap g a=e then ∏ t, p t (a t) else 0 := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro a _
      by_cases h : categoryMap g a=e
      · simp only [h,ite_true,heq a h]
      · simp only [h,ite_false,mul_zero]
    _ = _ := by
      rw [fiber_product]
      simp only [Partitions.average,Finset.prod_div_distrib]
      ring

omit [Fintype Layer] in
/-- Every product test of the full lift factors into the category averages.
    All mode, label, category and layer sets are finite but otherwise arbitrary. -/
theorem uniform_product_test (g : Mode → Label → Category)
    (β : Layer × (Mode → Category) → ℝ) (l : Layer)
    (p : Mode → Label → ℝ) :
    (∑ a : Mode → Label, uniformLift g β (l,a)*(∏ t, p t (a t)))=
      ∑ e : Mode → Category, β (l,e)*(∏ t, Partitions.average (g t) (p t) (e t)) := by
  classical
  calc
    _ = ∑ e : Mode → Category, ∑ a : Mode → Label,
        if categoryMap g a=e then uniformLift g β (l,a)*(∏ t, p t (a t)) else 0 := by
      rw [Finset.sum_comm]
      simp
    _ = _ := Finset.sum_congr rfl (fun e _ => uniform_product_fiber g β l e p)

omit [Fintype Category] [Fintype Layer] in
/-- Constant tests recover every category mass precisely under the explicit
    zero-mass condition for categories absent in at least one mode. -/
theorem aggregate_uniform (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β) :
    aggregate g (uniformLift g β)=β := by
  classical
  funext z
  obtain ⟨l,e⟩ := z
  have h := uniform_product_fiber g β l e (fun _ _ => 1)
  simp only [Finset.prod_const_one,mul_one] at h
  change (∑ a, if categoryMap g a=e then uniformLift g β (l,a) else 0)=β (l,e)
  rw [h]
  by_cases hc : ∀ t, Partitions.count (g t) (e t)≠0
  · have ha : ∀ t, Partitions.average (g t) (fun _ => (1 : ℝ)) (e t)=1 :=
      fun t => Partitions.average_one_of_nonzero (hc t)
    simp only [ha,Finset.prod_const_one,mul_one]
  · push Not at hc
    obtain ⟨t,ht⟩ := hc
    simp only [hs l e t ht,zero_mul]

end DegreeSix.GeneralPopulation.Product
