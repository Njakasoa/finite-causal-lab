import DegreeSix.PopulationAggregation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]

def average (g : I → C) (p : I → ℝ) (c : C) : ℝ :=
  (∑ i ∈ fiber g c, p i)/count g c

def present (g : I → C) (c : C) : ℝ := if count g c=0 then 0 else 1

def uniformLift (g : Fin 3 → I → C) (β : Populations.CategoryWeights C) :
    Populations.CategoryWeights I := fun l i j k =>
  β l (g 0 i) (g 1 j) (g 2 k)/count (g 0) (g 0 i)/
    count (g 1) (g 1 j)/count (g 2) (g 2 k)

omit [Fintype C] in
theorem count_nonneg (g : I → C) (c : C) : 0≤count g c := by
  exact Nat.cast_nonneg _

omit [Fintype C] in
theorem count_pos_at (g : I → C) (i : I) : 0<count g (g i) := by
  have h : 0<(fiber g (g i)).card := Finset.card_pos.mpr ⟨i,by simp [fiber]⟩
  change 0<((fiber g (g i)).card : ℝ)
  exact_mod_cast h

omit [Fintype C] in
theorem count_mul_average (g : I → C) (p : I → ℝ) (c : C) :
    count g c*average g p c=∑ i ∈ fiber g c, p i := by
  by_cases h : count g c=0
  · have he : fiber g c=∅ := Finset.card_eq_zero.mp (by
      unfold count at h
      exact_mod_cast h)
    simp [h,he]
  · exact mul_div_cancel₀ _ h

omit [Fintype C] in
theorem average_one (g : I → C) : average g (fun _ => 1)=present g := by
  funext c
  simp only [average,Finset.sum_const,nsmul_eq_mul,mul_one]
  change (count g c/count g c)=present g c
  by_cases h : count g c=0
  · simp [present,h]
  · simp [present,h]

omit [Fintype C] in
theorem average_one_of_nonzero {g : I → C} {c : C} (hc : count g c≠0) :
    average g (fun _ => 1) c=1 :=
  (congrFun (average_one g) c).trans (ite_eq_right hc)

omit [Fintype C] in
theorem uniform_product_fiber (g : Fin 3 → I → C)
    (β : Populations.CategoryWeights C) (l : Fin 2) (a b c : C)
    (p : Populations.Population I) :
    (∑ i ∈ fiber (g 0) a, ∑ j ∈ fiber (g 1) b, ∑ k ∈ fiber (g 2) c,
      uniformLift g β l i j k*p 0 i*p 1 j*p 2 k)=
      β l a b c*average (g 0) (p 0) a*average (g 1) (p 1) b*
        average (g 2) (p 2) c := by
  calc
    _ = ∑ i ∈ fiber (g 0) a, ∑ j ∈ fiber (g 1) b, ∑ k ∈ fiber (g 2) c,
        β l a b c/count (g 0) a/count (g 1) b/count (g 2) c*p 0 i*p 1 j*p 2 k := by
      apply Finset.sum_congr rfl
      intro i hi
      apply Finset.sum_congr rfl
      intro j hj
      apply Finset.sum_congr rfl
      intro k hk
      simp only [uniformLift,(Finset.mem_filter.mp hi).2,
        (Finset.mem_filter.mp hj).2,(Finset.mem_filter.mp hk).2]
    _ = _ := by
      simp only [← Finset.sum_mul,← Finset.mul_sum,average,div_eq_mul_inv]
      ring

/-- Uniform disaggregation against every product test. Empty categories cause
    no division assumption: their fiber sums and averages are both zero. -/
theorem uniform_product_test (g : Fin 3 → I → C)
    (β : Populations.CategoryWeights C) (l : Fin 2) (p : Populations.Population I) :
    (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*p 0 i*p 1 j*p 2 k)=
      ∑ a, ∑ b, ∑ c, β l a b c*average (g 0) (p 0) a*
        average (g 1) (p 1) b*average (g 2) (p 2) c := by
  calc
    _ = ∑ a, ∑ b, ∑ c, aggregate g
        (fun l i j k => uniformLift g β l i j k*p 0 i*p 1 j*p 2 k) l a b c := by
      simpa only [mul_one] using (aggregate_test g
        (fun l i j k => uniformLift g β l i j k*p 0 i*p 1 j*p 2 k)
        l (fun _ _ _ => 1)).symm
    _ = _ := by simp only [aggregate,uniform_product_fiber]

def Supported (g : Fin 3 → I → C) (β : Populations.CategoryWeights C) : Prop :=
  ∀ l a b c t, count (g t) (![a,b,c] t)=0 → β l a b c=0

omit [DecidableEq C] in
theorem cell_le_margin {β : Populations.CategoryWeights C}
    (hβ : ∀ l a b c, 0≤β l a b c) (l : Fin 2) (a b c : C) (t : Fin 3) :
    β l a b c≤Populations.categoryMargin β l t (![a,b,c] t) := by
  fin_cases t
  · exact le_trans (Finset.single_le_sum (fun k _ => hβ l a b k) (Finset.mem_univ c))
      (Finset.single_le_sum (fun j _ => Finset.sum_nonneg (fun k _ => hβ l a j k))
        (Finset.mem_univ b))
  · exact le_trans (Finset.single_le_sum (fun k _ => hβ l a b k) (Finset.mem_univ c))
      (Finset.single_le_sum (fun i _ => Finset.sum_nonneg (fun k _ => hβ l i b k))
        (Finset.mem_univ a))
  · exact le_trans (Finset.single_le_sum (fun j _ => hβ l a j c) (Finset.mem_univ b))
      (Finset.single_le_sum (fun i _ => Finset.sum_nonneg (fun j _ => hβ l i j c))
        (Finset.mem_univ a))

/-- Nonnegative zero margins force every incident cell to vanish. Thus absent
    categories are handled by feasibility itself, rather than assumed away. -/
theorem feasible_supported {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C}
    (hβ : Populations.Feasible u allowed (fun t => count (g t)) β) : Supported g β := by
  intro l a b c t hc
  have h := cell_le_margin hβ.1 l a b c t
  rw [hβ.2.2] at h
  change β l a b c≤count (g t) (![a,b,c] t)*u l (![a,b,c] t) at h
  rw [hc,zero_mul] at h
  exact le_antisymm h (hβ.1 l a b c)

omit [Fintype C] in
theorem aggregate_uniform (g : Fin 3 → I → C) (β : Populations.CategoryWeights C)
    (hs : Supported g β) : aggregate g (uniformLift g β)=β := by
  funext l a b c
  have h := uniform_product_fiber g β l a b c (fun _ _ => 1)
  simp only [mul_one,average_one] at h
  change aggregate g (uniformLift g β) l a b c=_ at h
  rw [h]
  by_cases ha : count (g 0) a=0
  · simp [hs l a b c 0 ha]
  by_cases hb : count (g 1) b=0
  · simp [hs l a b c 1 hb]
  by_cases hc : count (g 2) c=0
  · simp [hs l a b c 2 hc]
  simp [present,ha,hb,hc]

omit [Fintype C] in
theorem uniform_margin_constant (g : Fin 3 → I → C) (β : Populations.CategoryWeights C)
    (l : Fin 2) (t : Fin 3) (i j : I) (h : g t i=g t j) :
    Populations.categoryMargin (uniformLift g β) l t i=
      Populations.categoryMargin (uniformLift g β) l t j := by
  fin_cases t <;> dsimp [Populations.categoryMargin,uniformLift] at h ⊢ <;> rw [h]

/-- The actual uniform lift is feasible with every prescribed layer margin.
    No positive-population hypothesis is imposed on unused categories. -/
theorem uniform_feasible {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C}
    (hβ : Populations.Feasible u allowed (fun t => count (g t)) β) :
    LabeledFeasible u allowed g (uniformLift g β) := by
  refine ⟨?_,?_,?_⟩
  · intro l i j k
    exact div_nonneg (div_nonneg (div_nonneg (hβ.1 _ _ _ _) (count_nonneg _ _))
      (count_nonneg _ _)) (count_nonneg _ _)
  · intro l i j k hn
    simp [uniformLift,hβ.2.1 l (g 0 i) (g 1 j) (g 2 k) hn]
  · intro l t i
    have h := aggregate_margin g (uniformLift g β) l t (g t i)
    rw [aggregate_uniform g β (feasible_supported hβ),hβ.2.2] at h
    have hf : (∑ j ∈ fiber (g t) (g t i),
        Populations.categoryMargin (uniformLift g β) l t j)=
        count (g t) (g t i)*Populations.categoryMargin (uniformLift g β) l t i := by
      calc
        _ = ∑ _j ∈ fiber (g t) (g t i),
            Populations.categoryMargin (uniformLift g β) l t i := by
          apply Finset.sum_congr rfl
          intro j hj
          exact uniform_margin_constant g β l t j i (Finset.mem_filter.mp hj).2
        _ = _ := by simp [count]
    rw [hf] at h
    exact (mul_left_cancel₀ (ne_of_gt (count_pos_at (g t) i)) h).symm

end DegreeSix.Partitions
