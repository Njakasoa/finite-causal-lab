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

theorem count_mul_average (g : I → C) (p : I → ℝ) (c : C) :
    count g c*average g p c=∑ i ∈ fiber g c, p i := by
  by_cases h : count g c=0
  · have he : fiber g c=∅ := Finset.card_eq_zero.mp (by
      unfold count at h
      exact_mod_cast h)
    simp [h,he]
  · exact mul_div_cancel₀ _ h

theorem average_one (g : I → C) : average g (fun _ => 1)=present g := by
  funext c
  change (count g c/count g c)=present g c
  by_cases h : count g c=0
  · simp [present,h]
  · simp [present,h]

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

end DegreeSix.Partitions
