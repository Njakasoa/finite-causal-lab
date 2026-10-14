import DegreeSix.GeneralPopulationProductVariance
import DegreeSix.GeneralPopulationLabeled

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Product
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

omit [Fintype Label] [DecidableEq Label] in
/-- Separate the externally specified layer from its tuple of categories. -/
theorem margin_product_layer (β : Layer × (Mode → Category) → ℝ)
    (l : Layer) (t : Mode) (c : Category) :
    margin Prod.snd Prod.fst β l t c=
      ∑ e : Mode → Category, if e t=c then β (l,e) else 0 := by
  classical
  unfold margin
  rw [Fintype.sum_prod_type,Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  by_cases he : e t=c <;> simp [he]

omit [DecidableEq Label] in
/-- A nonnegative feasible category cell cannot use a category with zero
    population in any one mode. No occupied-fiber hypothesis is added. -/
theorem supported_of_feasible (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop}
    (hβ : Feasible Prod.snd Prod.fst u allowed
      (fun t c => Partitions.count (g t) c) β) : Supported g β := by
  classical
  intro l e t hc
  have hle : β (l,e)≤margin Prod.snd Prod.fst β l t (e t) := by
    rw [margin_product_layer]
    have h := Finset.single_le_sum
      (s := (Finset.univ : Finset (Mode → Category)))
      (f := fun f => if f t=e t then β (l,f) else 0)
      (fun f _ => by split_ifs; exact hβ.2.1 (l,f); exact le_rfl)
      (Finset.mem_univ e)
    simpa only [ite_true] using h
  rw [hβ.2.2.2] at hle
  change β (l,e)≤Partitions.count (g t) (e t)*u l (e t) at hle
  rw [hc,zero_mul] at hle
  exact le_antisymm hle (hβ.2.1 (l,e))

omit [Fintype Mode] [Fintype Category] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Layer] in
theorem average_indicator (g : Label → Category) (i : Label) (c : Category) :
    Partitions.average g (fun j => if j=i then (1 : ℝ) else 0) c=
      if g i=c then 1/Partitions.count g c else 0 := by
  classical
  have hpoint (j : Label) :
      (if g j=c then (if j=i then (1 : ℝ) else 0) else 0)=
        if j=i then (if g i=c then (1 : ℝ) else 0) else 0 := by
    by_cases hj : j=i
    · subst j
      simp only [ite_true]
    · simp only [hj,ite_false,ite_self]
  simp only [Partitions.average,Partitions.fiber,Finset.sum_filter,hpoint,
    Fintype.sum_ite_eq']
  split_ifs <;> simp

/-- Every individual label receives its category margin divided by the
    actual positive size of its fiber. -/
theorem uniform_margin (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} (hs : Supported g β)
    (l : Layer) (t : Mode) (i : Label) :
    margin Prod.snd Prod.fst (uniformLift g β) l t i=
      margin Prod.snd Prod.fst β l t (g t i)/Partitions.count (g t) (g t i) := by
  classical
  rw [margin_product_layer,margin_product_layer]
  have h := uniform_single_test g hs l t (fun j => if j=i then (1 : ℝ) else 0)
  simp only [mul_ite,mul_one,mul_zero] at h
  rw [h]
  simp only [average_indicator]
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro e _
  by_cases he : e t=g t i
  · simp only [he,ite_true,div_eq_mul_inv,one_mul]
  · simp only [he,Ne.symm he,ite_false,mul_zero,zero_div]

/-- Uniform disaggregation constructs a genuine labeled feasible coupling,
    with every layer margin and all forbidden category cells preserved. -/
theorem uniform_feasible (g : Mode → Label → Category)
    {β : Layer × (Mode → Category) → ℝ} {u : Layer → Category → ℝ}
    {allowed : Layer × (Mode → Category) → Prop}
    (hβ : Feasible Prod.snd Prod.fst u allowed (Labeled.counts g) β) :
    Labeled.LabeledFeasible u allowed g (uniformLift g β) := by
  have hs : Supported g β := supported_of_feasible g hβ
  refine ⟨uniform_nonneg g hβ.2.1,?_,?_⟩
  · intro z hz
    unfold uniformLift
    have he : β (z.1,categoryMap g z.2)=0 := hβ.2.2.1 _ hz
    rw [he,zero_div]
  · intro l t i
    unfold Labeled.labeledMargin
    rw [uniform_margin g hs,hβ.2.2.2]
    change Partitions.count (g t) (g t i)*u l (g t i)/Partitions.count (g t) (g t i)=_
    exact mul_div_cancel_left₀ _ (ne_of_gt (Partitions.count_pos_at (g t) i))

end DegreeSix.GeneralPopulation.Product
