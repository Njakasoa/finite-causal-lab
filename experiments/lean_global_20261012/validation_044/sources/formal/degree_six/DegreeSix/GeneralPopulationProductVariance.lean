import DegreeSix.GeneralPopulationProduct

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Product
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Category]

omit [Fintype Mode] [Fintype Category] [Fintype Layer] [DecidableEq Mode] in
theorem supported_counts_ne_zero (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β)
    (l : Layer) (e : Mode → Category) (hβ : β (l,e)≠0) (t : Mode) :
    Partitions.count (g t) (e t)≠0 := by
  intro h
  exact hβ (hs l e t h)

omit [Fintype Layer] in
/-- One coordinate test of the lift; the other modes are integrated out.
    The explicit support condition covers categories absent in any mode. -/
theorem uniform_single_test (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β)
    (l : Layer) (t : Mode) (f : Label → ℝ) :
    (∑ a : Mode → Label, uniformLift g β (l,a)*f (a t))=
      ∑ e : Mode → Category, β (l,e)*Partitions.average (g t) f (e t) := by
  classical
  have h := uniform_product_test g β l (fun r i => if r=t then f i else 1)
  simp only [Fintype.prod_ite_eq'] at h
  rw [h]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hβ : β (l,e)=0
  · simp only [hβ,zero_mul]
  have ha (r : Mode) :
      Partitions.average (g r) (fun i => if r=t then f i else 1) (e r)=
        if r=t then Partitions.average (g t) f (e t) else 1 := by
    by_cases hr : r=t
    · subst r
      simp only [ite_true]
    · simp only [hr,ite_false]
      exact Partitions.average_one_of_nonzero (supported_counts_ne_zero g hs l e hβ r)
  simp only [ha,Fintype.prod_ite_eq']

omit [Fintype Layer] in
/-- Distinct modes have independent uniform fibers on each category cell. -/
theorem uniform_pair_test (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β)
    (l : Layer) (s t : Mode) (hst : s≠t) (f h : Label → ℝ) :
    (∑ a : Mode → Label, uniformLift g β (l,a)*(f (a s)*h (a t)))=
      ∑ e : Mode → Category, β (l,e)*
        (Partitions.average (g s) f (e s)*Partitions.average (g t) h (e t)) := by
  classical
  have hp := uniform_product_test g β l
    (fun r i => (if r=s then f i else 1)*(if r=t then h i else 1))
  simp only [Finset.prod_mul_distrib,Fintype.prod_ite_eq'] at hp
  rw [hp]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hβ : β (l,e)=0
  · simp only [hβ,zero_mul]
  have ha (r : Mode) :
      Partitions.average (g r)
        (fun i => (if r=s then f i else 1)*(if r=t then h i else 1)) (e r)=
        (if r=s then Partitions.average (g s) f (e s) else 1)*
          (if r=t then Partitions.average (g t) h (e t) else 1) := by
    by_cases hrs : r=s
    · subst r
      simp only [ite_true,hst,ite_false,mul_one]
    by_cases hrt : r=t
    · subst r
      simp only [ite_true,Ne.symm hst,ite_false,one_mul]
    · simp only [hrs,hrt,ite_false,one_mul]
      exact Partitions.average_one_of_nonzero (supported_counts_ne_zero g hs l e hβ r)
  simp only [ha,Finset.prod_mul_distrib,Fintype.prod_ite_eq']

omit [Fintype Layer] in
/-- Both equal-mode second moments and distinct-mode products are explicit. -/
theorem uniform_coordinate_pair_test (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β)
    (l : Layer) (p : Mode → Label → ℝ) (s t : Mode) :
    (∑ a : Mode → Label, uniformLift g β (l,a)*(p s (a s)*p t (a t)))=
      ∑ e : Mode → Category, β (l,e)*
        (if s=t then Partitions.average (g s) (fun i => (p s i)^2) (e s)
        else Partitions.average (g s) (p s) (e s)*Partitions.average (g t) (p t) (e t)) := by
  classical
  by_cases hst : s=t
  · subst t
    calc
      _ = ∑ a : Mode → Label, uniformLift g β (l,a)*(p s (a s))^2 := by
        apply Finset.sum_congr rfl
        intro a _
        rw [pow_two]
      _ = _ := by
        simpa only [ite_true] using uniform_single_test g hs l s (fun i => (p s i)^2)
  · simpa only [hst,ite_false] using uniform_pair_test g hs l s t hst (p s) (p t)

omit [Fintype Label] [Fintype Category] [Fintype Layer] [DecidableEq Category] in
theorem square_sum_second_moments (x y : Mode → ℝ) :
    (∑ s, ∑ t, if s=t then y s else x s*x t)=
      (∑ t, x t)^2+∑ t, (y t-(x t)^2) := by
  classical
  have hpoint (s t : Mode) :
      (if s=t then y s else x s*x t)=
        x s*x t+(if t=s then y s-(x s)^2 else 0) := by
    by_cases h : s=t
    · subst t
      simp only [ite_true]
      ring
    · simp only [h,Ne.symm h,ite_false,add_zero]
  simp only [hpoint,Finset.sum_add_distrib,Fintype.sum_ite_eq',
    ← Finset.mul_sum,← Finset.sum_mul]
  ring

omit [Fintype Label] [Fintype Category] [Fintype Layer] [DecidableEq Category]
  [DecidableEq Mode] in
theorem square_sum_as_pair (x : Mode → ℝ) :
    (∑ t, x t)^2=∑ s, ∑ t, x s*x t := by
  rw [pow_two,Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro s _
  rw [Finset.mul_sum]

omit [Fintype Layer] in
/-- The square of the sum over arbitrary many independent fibers is the square
    of the sum of their means plus the sum of their variances. Singular and
    absent category cells are retained by the explicit support hypothesis. -/
theorem uniform_square_test (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β)
    (l : Layer) (p : Mode → Label → ℝ) :
    (∑ a : Mode → Label, uniformLift g β (l,a)*(∑ t, p t (a t))^2)=
      ∑ e : Mode → Category, β (l,e)*
        ((∑ t, Partitions.average (g t) (p t) (e t))^2+
          ∑ t, Partitions.variance (g t) (p t) (e t)) := by
  classical
  have hcell (a : Mode → Label) :
      uniformLift g β (l,a)*(∑ t, p t (a t))^2=
        ∑ s, ∑ t, uniformLift g β (l,a)*(p s (a s)*p t (a t)) := by
    rw [square_sum_as_pair]
    simp only [Finset.mul_sum]
  simp only [hcell]
  rw [Finset.sum_comm]
  conv_lhs =>
    enter [2,s]
    rw [Finset.sum_comm]
  simp only [uniform_coordinate_pair_test g hs l p]
  conv_lhs =>
    enter [2,s]
    rw [Finset.sum_comm]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  simp only [← Finset.mul_sum]
  rw [square_sum_second_moments]
  simp only [Partitions.variance]

end DegreeSix.GeneralPopulation.Product
