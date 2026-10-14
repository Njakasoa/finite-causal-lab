import DegreeSix.PopulationLift

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Partitions
open scoped BigOperators

variable {I C : Type*} [Fintype I] [Fintype C] [DecidableEq C]

def variance (g : I → C) (p : I → ℝ) (c : C) : ℝ :=
  average g (fun i => (p i)^2) c-(average g p c)^2

omit [Fintype C] in
theorem variance_identity (g : I → C) (p : I → ℝ) (c : C) :
    count g c*variance g p c=
      ∑ i ∈ fiber g c, (p i-average g p c)^2 := by
  have h1 := count_mul_average g p c
  have h2 := count_mul_average g (fun i => (p i)^2) c
  simp only [sub_sq,Finset.sum_add_distrib,Finset.sum_sub_distrib,
    ← Finset.sum_mul,← Finset.mul_sum,Finset.sum_const,nsmul_eq_mul]
  unfold variance
  unfold count at h1 h2 ⊢
  rw [← h1,← h2]
  ring

omit [Fintype C] in
theorem variance_nonneg (g : I → C) (p : I → ℝ) (c : C) : 0≤variance g p c := by
  by_cases hc : count g c=0
  · simp [variance,average,hc]
  · have hp : 0<count g c := lt_of_le_of_ne (count_nonneg g c) (Ne.symm hc)
    have h := Finset.sum_nonneg (fun i (_ : i ∈ fiber g c) =>
      sq_nonneg (p i-average g p c))
    rw [← variance_identity] at h
    exact nonneg_of_mul_nonneg_right h hp

omit [Fintype C] in
theorem supported_counts_ne_zero {g : Fin 3 → I → C}
    {β : Populations.CategoryWeights C} (hs : Supported g β)
    (l : Fin 2) (a b c : C) (hβ : β l a b c≠0) (t : Fin 3) :
    count (g t) (![a,b,c] t)≠0 := fun h => hβ (hs l a b c t h)

theorem uniform_product_test_with (g : Fin 3 → I → C)
    (β : Populations.CategoryWeights C) (hs : Supported g β) (l : Fin 2)
    (p : Populations.Population I) (x : Populations.Population C)
    (hx : ∀ t c, count (g t) c≠0 → average (g t) (p t) c=x t c) :
    (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*p 0 i*p 1 j*p 2 k)=
      ∑ a, ∑ b, ∑ c, β l a b c*x 0 a*x 1 b*x 2 c := by
  rw [uniform_product_test]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro b _
  apply Finset.sum_congr rfl
  intro c _
  by_cases hβ : β l a b c=0
  · simp [hβ]
  · rw [hx 0 a (supported_counts_ne_zero hs l a b c hβ 0),
      hx 1 b (supported_counts_ne_zero hs l a b c hβ 1),
      hx 2 c (supported_counts_ne_zero hs l a b c hβ 2)]

/-- Exact second-moment decomposition for every layer. The variance terms are
    what controls arbitrary labeled potentials, not only constant ones. -/
theorem uniform_square_test (g : Fin 3 → I → C)
    (β : Populations.CategoryWeights C) (hs : Supported g β) (l : Fin 2)
    (p : Populations.Population I) :
    (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*(p 0 i+p 1 j+p 2 k)^2)=
      ∑ a, ∑ b, ∑ c, β l a b c*
        ((average (g 0) (p 0) a+average (g 1) (p 1) b+average (g 2) (p 2) c)^2+
          variance (g 0) (p 0) a+variance (g 1) (p 1) b+variance (g 2) (p 2) c) := by
  let m : Populations.Population C := fun t => average (g t) (p t)
  let v : Populations.Population C := fun t => average (g t) (fun i => (p t i)^2)
  have h0 := uniform_product_test_with g β hs l
    ![fun i => (p 0 i)^2,fun _ => 1,fun _ => 1] ![v 0,fun _ => 1,fun _ => 1]
    (by intro t c hc; fin_cases t <;> first | rfl | (rw [average_one]; exact if_neg hc))
  have h1 := uniform_product_test_with g β hs l
    ![fun _ => 1,fun i => (p 1 i)^2,fun _ => 1] ![fun _ => 1,v 1,fun _ => 1]
    (by intro t c hc; fin_cases t <;> first | rfl | (rw [average_one]; exact if_neg hc))
  have h2 := uniform_product_test_with g β hs l
    ![fun _ => 1,fun _ => 1,fun i => (p 2 i)^2] ![fun _ => 1,fun _ => 1,v 2]
    (by intro t c hc; fin_cases t <;> first | rfl | (rw [average_one]; exact if_neg hc))
  have h01 := uniform_product_test_with g β hs l
    ![p 0,p 1,fun _ => 1] ![m 0,m 1,fun _ => 1]
    (by intro t c hc; fin_cases t <;> first | rfl | (rw [average_one]; exact if_neg hc))
  have h02 := uniform_product_test_with g β hs l
    ![p 0,fun _ => 1,p 2] ![m 0,fun _ => 1,m 2]
    (by intro t c hc; fin_cases t <;> first | rfl | (rw [average_one]; exact if_neg hc))
  have h12 := uniform_product_test_with g β hs l
    ![fun _ => 1,p 1,p 2] ![fun _ => 1,m 1,m 2]
    (by intro t c hc; fin_cases t <;> first | rfl | (rw [average_one]; exact if_neg hc))
  have split (i j k : I) :
      uniformLift g β l i j k*(p 0 i+p 1 j+p 2 k)^2=
      uniformLift g β l i j k*(p 0 i)^2*1*1+
      uniformLift g β l i j k*1*(p 1 j)^2*1+
      uniformLift g β l i j k*1*1*(p 2 k)^2+
      2*(uniformLift g β l i j k*p 0 i*p 1 j*1)+
      2*(uniformLift g β l i j k*p 0 i*1*p 2 k)+
      2*(uniformLift g β l i j k*1*p 1 j*p 2 k) := by ring
  conv_lhs => simp only [split,Finset.sum_add_distrib,← Finset.mul_sum]
  change (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*(p 0 i)^2*1*1)=
    (∑ a, ∑ b, ∑ c, β l a b c*v 0 a*1*1) at h0
  change (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*1*(p 1 j)^2*1)=
    (∑ a, ∑ b, ∑ c, β l a b c*1*v 1 b*1) at h1
  change (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*1*1*(p 2 k)^2)=
    (∑ a, ∑ b, ∑ c, β l a b c*1*1*v 2 c) at h2
  change (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*p 0 i*p 1 j*1)=
    (∑ a, ∑ b, ∑ c, β l a b c*m 0 a*m 1 b*1) at h01
  change (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*p 0 i*1*p 2 k)=
    (∑ a, ∑ b, ∑ c, β l a b c*m 0 a*1*m 2 c) at h02
  change (∑ i, ∑ j, ∑ k, uniformLift g β l i j k*1*p 1 j*p 2 k)=
    (∑ a, ∑ b, ∑ c, β l a b c*1*m 1 b*m 2 c) at h12
  rw [h0,h1,h2,h01,h02,h12]
  simp only [← Finset.sum_add_distrib,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro a _
  apply Finset.sum_congr rfl
  intro b _
  apply Finset.sum_congr rfl
  intro c _
  dsimp only [m,v,variance]
  ring

end DegreeSix.Partitions
