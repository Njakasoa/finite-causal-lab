import DegreeSix.GeneralPopulationMoves
import DegreeSix.GeneralPopulationDilation

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Balancing
open scoped BigOperators
open DegreeSix.GeneralPopulation.Dilation

variable {M C : Type*} [Fintype M] [DecidableEq M]

omit [Fintype M] in
theorem transfer_rational {H : M → ℕ} {s t : M} {n : Population M C}
    (hn : Rational n) : Rational (transferPopulation H s t n) := by
  intro r c
  obtain ⟨a,ha⟩ := hn r c
  obtain ⟨b,hb⟩ := hn (Equiv.swap s t r) c
  let w : ℚ := 1/((H s : ℚ)-(H t : ℚ))
  have hw : (w : ℝ)=transferWeight H s t := by simp [w,transferWeight]
  refine ⟨(1-w)*a+w*b,?_⟩
  push_cast
  rw [ha,hb,hw]
  rfl

omit [Fintype M] in
theorem transfer_nonnegative {H : M → ℕ} {s t : M} {n : Population M C}
    (hd : H t+2≤H s) (hn : Nonnegative n) :
    Nonnegative (transferPopulation H s t n) := by
  intro r c
  have hw := transfer_weight_bounds hd
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr hw.2) (hn r c))
    (mul_nonneg hw.1 (hn (Equiv.swap s t r) c))

theorem transfer_category_total (H : M → ℕ) (s t : M) (n : Population M C) (c : C) :
    (∑ r, transferPopulation H s t n r c)=∑ r, n r c := by
  simp only [transferPopulation,mix,exchange,Finset.sum_add_distrib,← Finset.mul_sum]
  rw [Equiv.sum_comp (Equiv.swap s t) (fun r => n r c)]
  ring

omit [Fintype M] in
theorem transfer_common_moment [Fintype C] (w : C → ℝ) (H : M → ℕ)
    (s t : M) (n : Population M C) (z : ℝ) (hn : ∀ r, moment w n r=z) :
    ∀ r, moment w (transferPopulation H s t n) r=z := by
  intro r
  rw [moment_transfer,hn,hn]
  ring

omit [Fintype M] in
theorem moves_rational {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) (hn : Rational n) : Rational p := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact transfer_rational (ih hn)

omit [Fintype M] in
theorem moves_nonnegative {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) (hn : Nonnegative n) : Nonnegative p := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact transfer_nonnegative hd (ih hn)

theorem moves_category_total {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) (c : C) : (∑ r, p r c)=∑ r, n r c := by
  induction h with
  | refl => rfl
  | step prior s t hd ih => rw [transfer_category_total,ih]

omit [Fintype M] in
theorem moves_common_moment [Fintype C] (w : C → ℝ) {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) (z : ℝ) (hn : ∀ r, moment w n r=z) :
    ∀ r, moment w p r=z := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact transfer_common_moment w _ s t _ z (ih hn)

theorem moves_global_moment [Fintype C] (w : C → ℝ) {H K : M → ℕ} {n p : Population M C}
    (h : Moves H n K p) : (∑ r, moment w p r)=∑ r, moment w n r := by
  simp only [moment]
  rw [Finset.sum_comm,Finset.sum_comm (f := fun r c => n r c*w c)]
  apply Finset.sum_congr rfl
  intro c _
  simp only [← Finset.sum_mul,moves_category_total h]

/-- Global termination with actual integer moments and every invariant needed
    before dilation; the finite mode set is arbitrary, including the empty set. -/
theorem exists_balanced_invariants [Fintype C] (w : C → ℝ) (H : M → ℕ) (n : Population M C)
    (hm : ∀ r, moment w n r=(H r : ℝ)) (hr : Rational n) (hp : Nonnegative n) :
    ∃ K p, Moves H n K p ∧ (∀ s t, K s≤K t+1) ∧
      (∀ r, moment w p r=(K r : ℝ)) ∧ (∑ r, K r)=(∑ r, H r) ∧
      Rational p ∧ Nonnegative p ∧
      (∀ c, (∑ r, p r c)=∑ r, n r c) ∧
      (∀ v z, (∀ r, moment v n r=z) → ∀ r, moment v p r=z) := by
  obtain ⟨K,p,h,hb⟩ := exists_balanced_moves H n
  exact ⟨K,p,h,hb,moves_moments w h hm,moves_degree_sum h,
    moves_rational h hr,moves_nonnegative h hp,moves_category_total h,
    fun v z hz => moves_common_moment v h z hz⟩

end DegreeSix.GeneralPopulation.Balancing
