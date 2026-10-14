import DegreeSix.PopulationModes
import DegreeSix.ProfileBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Populations
open scoped BigOperators

variable {C : Type*} [Fintype C]

def transferDegrees (H : Fin 3 → ℕ) (s t : Fin 3) : Fin 3 → ℕ :=
  fun r => if r=s then H s-1 else if r=t then H t+1 else H r

def degreeMeasure (H : Fin 3 → ℕ) : ℕ := ∑ t, (H t)^2

def transferWeight (H : Fin 3 → ℕ) (s t : Fin 3) : ℝ :=
  1/((H s : ℝ)-(H t : ℝ))

def transferPopulation (H : Fin 3 → ℕ) (s t : Fin 3) (n : Population C) : Population C :=
  mixPopulation (transferWeight H s t) n (exchangePopulation s t n)

theorem transfer_distinct {H : Fin 3 → ℕ} {s t : Fin 3} (h : H t+2≤H s) : s≠t := by
  intro he
  subst t
  omega

theorem transfer_measure_descent {H : Fin 3 → ℕ} {s t : Fin 3} (h : H t+2≤H s) :
    degreeMeasure (transferDegrees H s t)<degreeMeasure H := by
  have hne := transfer_distinct h
  have hs : H s-1+1=H s := Nat.sub_add_cancel (by omega)
  fin_cases s <;> fin_cases t <;>
    simp_all [degreeMeasure,transferDegrees,Fin.sum_univ_three] <;> nlinarith

theorem transfer_degree_sum {H : Fin 3 → ℕ} {s t : Fin 3} (h : H t+2≤H s) :
    (∑ r, transferDegrees H s t r)=∑ r, H r := by
  have hne := transfer_distinct h
  fin_cases s <;> fin_cases t <;>
    simp_all [transferDegrees,Fin.sum_univ_three] <;> omega

theorem transfer_weight_bounds {H : Fin 3 → ℕ} {s t : Fin 3} (h : H t+2≤H s) :
    0≤transferWeight H s t ∧ transferWeight H s t≤1 := by
  have hr : (H t : ℝ)+2≤(H s : ℝ) := by exact_mod_cast h
  exact ⟨(Coupling.balancing_weight hr).1,(Coupling.balancing_weight hr).2.1⟩

/-- Actual population steps, not an assumed accessibility relation. The next
    population is the rational-weight mixture with an exchange of two modes. -/
inductive PopulationMoves : (Fin 3 → ℕ) → Population C → (Fin 3 → ℕ) → Population C → Prop
  | refl (H : Fin 3 → ℕ) (n : Population C) : PopulationMoves H n H n
  | step {H K : Fin 3 → ℕ} {n m : Population C}
      (prior : PopulationMoves H n K m) (s t : Fin 3) (h : K t+2≤K s) :
      PopulationMoves H n (transferDegrees K s t) (transferPopulation K s t m)

omit [Fintype C] in
theorem population_moves_trans {H K L : Fin 3 → ℕ} {n m p : Population C}
    (h : PopulationMoves H n K m) (h' : PopulationMoves K m L p) : PopulationMoves H n L p := by
  induction h' with
  | refl => exact h
  | step prior s t hd ih => exact .step (ih h) s t hd

omit [Fintype C] in
/-- Termination is proved by strict descent of an unbounded natural measure.
    This covers every initial degree vector, not a bounded enumeration. -/
theorem exists_balanced_population_moves (H : Fin 3 → ℕ) (n : Population C) :
    ∃ K m, PopulationMoves H n K m ∧ ∀ s t, K s≤K t+1 := by
  have aux : ∀ N : ℕ, ∀ H : Fin 3 → ℕ, ∀ n : Population C, degreeMeasure H=N →
      ∃ K m, PopulationMoves H n K m ∧ ∀ s t, K s≤K t+1 := by
    intro N
    induction N using Nat.strong_induction_on with
    | h N ih =>
      intro H n hN
      by_cases hb : ∀ s t, H s≤H t+1
      · exact ⟨H,n,.refl H n,hb⟩
      · push Not at hb
        obtain ⟨s,t,hd⟩ := hb
        have hd' : H t+2≤H s := by omega
        have hlt : degreeMeasure (transferDegrees H s t)<N := by
          rw [← hN]
          exact transfer_measure_descent hd'
        obtain ⟨K,m,hm,hb⟩ := ih _ hlt (transferDegrees H s t)
          (transferPopulation H s t n) rfl
        exact ⟨K,m,population_moves_trans (.step (.refl H n) s t hd') hm,hb⟩
  exact aux (degreeMeasure H) H n rfl

theorem population_moves_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {R : ℝ}
    (ha01 : ∀ l i j k, allowed l i j k ↔ allowed l j i k)
    (ha12 : ∀ l i j k, allowed l i j k ↔ allowed l i k j)
    {H K : Fin 3 → ℕ} {n m : Population C} (h : PopulationMoves H n K m)
    (hn : Certificate u allowed δ n R) : Certificate u allowed δ m R := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih =>
    exact certificate_exchange_mix (ih hn) ha01 ha12 s t
      (transfer_weight_bounds hd).1 (transfer_weight_bounds hd).2

def moment (w : C → ℝ) (n : Population C) (t : Fin 3) : ℝ := ∑ c, n t c*w c

theorem moment_transfer (w : C → ℝ) (H : Fin 3 → ℕ) (s t r : Fin 3) (n : Population C) :
    moment w (transferPopulation H s t n) r=
      (1-transferWeight H s t)*moment w n r+
        transferWeight H s t*moment w n (Equiv.swap s t r) := by
  simp [moment,transferPopulation,mixPopulation,exchangePopulation,add_mul,mul_assoc,
    Finset.sum_add_distrib,← Finset.mul_sum]

theorem moment_transfer_degrees (w : C → ℝ) {H : Fin 3 → ℕ} {s t : Fin 3}
    {n : Population C} (h : H t+2≤H s) (hn : ∀ r, moment w n r=(H r : ℝ)) :
    ∀ r, moment w (transferPopulation H s t n) r=(transferDegrees H s t r : ℝ) := by
  intro r
  have hr : (H t : ℝ)+2≤(H s : ℝ) := by exact_mod_cast h
  have hw := Coupling.balancing_weight hr
  have hne := transfer_distinct h
  rw [moment_transfer,hn,hn]
  by_cases hrs : r=s
  · subst r
    rw [Equiv.swap_apply_left]
    change (1-1/((H s : ℝ)-(H t : ℝ)))*(H s : ℝ)+
      1/((H s : ℝ)-(H t : ℝ))*(H t : ℝ)=(transferDegrees H s t s : ℝ)
    rw [hw.2.2.1]
    simp only [transferDegrees,ite_true]
    simpa only [Nat.cast_one] using (Nat.cast_sub (R := ℝ) (by omega : 1≤H s)).symm
  by_cases hrt : r=t
  · subst r
    rw [Equiv.swap_apply_right]
    have ht : transferDegrees H s t t=H t+1 := by simp [transferDegrees,Ne.symm hne]
    rw [ht,Nat.cast_add,Nat.cast_one]
    unfold transferWeight
    nlinarith [hw.2.2.2]
  · rw [Equiv.swap_apply_of_ne_of_ne hrs hrt]
    simp only [transferDegrees,hrs,hrt,ite_false]
    ring

theorem population_moves_moments (w : C → ℝ) {H K : Fin 3 → ℕ} {n m : Population C}
    (h : PopulationMoves H n K m) (hn : ∀ r, moment w n r=(H r : ℝ)) :
    ∀ r, moment w m r=(K r : ℝ) := by
  induction h with
  | refl => exact hn
  | step prior s t hd ih => exact moment_transfer_degrees w hd (ih hn)

omit [Fintype C] in
theorem population_moves_degree_sum {H K : Fin 3 → ℕ} {n m : Population C}
    (h : PopulationMoves H n K m) : (∑ r, K r)=∑ r, H r := by
  induction h with
  | refl => rfl
  | step prior s t hd ih => rw [transfer_degree_sum hd,ih]

/-- First global PB phase: construct a balanced population with no higher
    energy certificate, preserving its actual integer high-degree moments. -/
theorem balanced_population_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {R : ℝ}
    (ha01 : ∀ l i j k, allowed l i j k ↔ allowed l j i k)
    (ha12 : ∀ l i j k, allowed l i j k ↔ allowed l i k j)
    (w : C → ℝ) (H : Fin 3 → ℕ) (n : Population C)
    (hn : Certificate u allowed δ n R) (hm : ∀ r, moment w n r=(H r : ℝ)) :
    ∃ K m, Certificate u allowed δ m R ∧ (∀ r, moment w m r=(K r : ℝ)) ∧
      (∑ r, K r)=(∑ r, H r) ∧ (∀ s t, K s≤K t+1) ∧ PopulationMoves H n K m := by
  obtain ⟨K,m,h,hb⟩ := exists_balanced_population_moves H n
  exact ⟨K,m,population_moves_certificate ha01 ha12 h hn,
    population_moves_moments w h hm,population_moves_degree_sum h,hb,h⟩

end DegreeSix.Populations
