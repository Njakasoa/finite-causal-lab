import DegreeSix.PopulationTermination

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Populations
open scoped BigOperators

variable {C : Type*}

def RationalPopulation (n : Population C) : Prop :=
  ∀ t c, ∃ q : ℚ, (q : ℝ)=n t c

def NonnegativePopulation (n : Population C) : Prop := ∀ t c, 0≤n t c

theorem transfer_rational {H : Fin 3 → ℕ} {s t : Fin 3} {n : Population C}
    (hn : RationalPopulation n) : RationalPopulation (transferPopulation H s t n) := by
  intro r c
  obtain ⟨a,ha⟩ := hn r c
  obtain ⟨b,hb⟩ := hn (Equiv.swap s t r) c
  let w : ℚ := 1/((H s : ℚ)-(H t : ℚ))
  have hw : (w : ℝ)=transferWeight H s t := by
    simp [w,transferWeight]
  refine ⟨(1-w)*a+w*b,?_⟩
  push_cast
  rw [ha,hb,hw]
  rfl

theorem transfer_nonnegative {H : Fin 3 → ℕ} {s t : Fin 3} {n : Population C}
    (hd : H t+2≤H s) (hn : NonnegativePopulation n) :
    NonnegativePopulation (transferPopulation H s t n) := by
  intro r c
  have hw := transfer_weight_bounds hd
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr hw.2) (hn r c))
    (mul_nonneg hw.1 (hn (Equiv.swap s t r) c))

theorem transfer_category_total (H : Fin 3 → ℕ) (s t : Fin 3) (n : Population C) (c : C) :
    (∑ r, transferPopulation H s t n r c)=∑ r, n r c := by
  fin_cases s <;> fin_cases t <;>
    simp [Fin.sum_univ_three,transferPopulation,mixPopulation,exchangePopulation,
      Equiv.swap_apply_def] <;> ring

theorem transfer_common_moment [Fintype C] (w : C → ℝ) (H : Fin 3 → ℕ)
    (s t : Fin 3) (n : Population C) (z : ℝ) (hn : ∀ r, moment w n r=z) :
    ∀ r, moment w (transferPopulation H s t n) r=z := by
  intro r
  rw [moment_transfer,hn,hn]
  ring

theorem population_moves_rational {H K : Fin 3 → ℕ} {n m : Population C}
    (h : PopulationMoves H n K m) (hn : RationalPopulation n) : RationalPopulation m := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact transfer_rational (ih hn)

theorem population_moves_nonnegative {H K : Fin 3 → ℕ} {n m : Population C}
    (h : PopulationMoves H n K m) (hn : NonnegativePopulation n) :
    NonnegativePopulation m := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact transfer_nonnegative hd (ih hn)

theorem population_moves_category_total {H K : Fin 3 → ℕ} {n m : Population C}
    (h : PopulationMoves H n K m) (c : C) : (∑ r, m r c)=∑ r, n r c := by
  induction h with
  | refl => rfl
  | step prior s t hd ih => rw [transfer_category_total,ih]

theorem population_moves_common_moment [Fintype C] (w : C → ℝ)
    {H K : Fin 3 → ℕ} {n m : Population C} (h : PopulationMoves H n K m)
    (z : ℝ) (hn : ∀ r, moment w n r=z) : ∀ r, moment w m r=z := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact transfer_common_moment w _ s t _ z (ih hn)

theorem population_moves_global_moment [Fintype C] (w : C → ℝ)
    {H K : Fin 3 → ℕ} {n m : Population C} (h : PopulationMoves H n K m) :
    (∑ r, moment w m r)=∑ r, moment w n r := by
  simp only [moment]
  rw [Finset.sum_comm,Finset.sum_comm (f := fun r c => n r c*w c)]
  apply Finset.sum_congr rfl
  intro c _
  simp only [← Finset.sum_mul,population_moves_category_total h]

/-- First PB phase with a constructed terminating chain, rational nonnegative
    populations, all category totals and every common row moment preserved.
    These invariants include side counts, centered charges and global high
    charge after the corresponding category weights are instantiated. -/
theorem balanced_population_invariants [Fintype C] {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {R : ℝ}
    (ha01 : ∀ l i j k, allowed l i j k ↔ allowed l j i k)
    (ha12 : ∀ l i j k, allowed l i j k ↔ allowed l i k j)
    (w : C → ℝ) (H : Fin 3 → ℕ) (n : Population C)
    (hc : Certificate u allowed δ n R) (hm : ∀ r, moment w n r=(H r : ℝ))
    (hr : RationalPopulation n) (hp : NonnegativePopulation n) :
    ∃ K m, Certificate u allowed δ m R ∧ (∀ r, moment w m r=(K r : ℝ)) ∧
      (∑ r, K r)=(∑ r, H r) ∧ (∀ s t, K s≤K t+1) ∧
      RationalPopulation m ∧ NonnegativePopulation m ∧
      (∀ c, (∑ r, m r c)=∑ r, n r c) ∧
      (∀ v z, (∀ r, moment v n r=z) → ∀ r, moment v m r=z) ∧
      PopulationMoves H n K m := by
  obtain ⟨K,m,hc',hm',hs,hb,h⟩ := balanced_population_certificate ha01 ha12 w H n hc hm
  exact ⟨K,m,hc',hm',hs,hb,population_moves_rational h hr,
    population_moves_nonnegative h hp,population_moves_category_total h,
    fun v z hz => population_moves_common_moment v h z hz,h⟩

end DegreeSix.Populations
