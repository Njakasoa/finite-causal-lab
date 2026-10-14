import DegreeSix.PopulationInvariants
import Mathlib.Data.Rat.BigOperators
import Mathlib.Data.Rat.Cast.Order
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Populations
open scoped BigOperators

variable {C : Type*} [Fintype C]

theorem rational_multiple_integral (q : ℚ) (hq : 0≤q) {s : ℕ} (hs : q.den ∣ s) :
    ∃ k : ℕ, (k : ℝ)=(s : ℝ)*(q : ℝ) := by
  obtain ⟨a,ha⟩ := hs
  have hn : (q.num.toNat : ℤ)=q.num := Int.toNat_of_nonneg (Rat.num_nonneg.mpr hq)
  have hc : (q.num.toNat : ℝ)=(q.num : ℝ) := by exact_mod_cast hn
  refine ⟨a*q.num.toNat,?_⟩
  rw [Nat.cast_mul,hc,ha,Nat.cast_mul,Rat.cast_def]
  have hd : (q.den : ℝ)≠0 := by exact_mod_cast q.den_ne_zero
  field_simp
  <;> ring

/-- All denominators are cleared by one strictly positive integer, even when
    some categories are absent. No bound is imposed on the denominators. -/
theorem clear_population_denominators (n : Population C)
    (hr : RationalPopulation n) (hp : NonnegativePopulation n) :
    ∃ s : ℕ, ∃ k : Fin 3 → C → ℕ, 0<s ∧ ∀ t c, (k t c : ℝ)=(s : ℝ)*n t c := by
  classical
  unfold RationalPopulation at hr
  choose q hq using hr
  let s : ℕ := ∏ p : Fin 3 × C, (q p.1 p.2).den
  have hs : 0<s := Finset.prod_pos (fun p _ => (q p.1 p.2).den_pos)
  have hk : ∀ t c, ∃ k : ℕ, (k : ℝ)=(s : ℝ)*n t c := by
    intro t c
    have hqn : 0≤q t c := by
      have h : 0≤(q t c : ℝ) := by rw [hq]; exact hp t c
      exact_mod_cast h
    have hd : (q t c).den ∣ s :=
      Finset.dvd_prod_of_mem (fun p : Fin 3 × C => (q p.1 p.2).den) (Finset.mem_univ (t,c))
    simpa only [hq] using rational_multiple_integral (q t c) hqn hd
  choose k hk using hk
  exact ⟨s,k,hs,hk⟩

theorem cleared_population_row_total {n : Population C} {k : Fin 3 → C → ℕ}
    {s N : ℕ} (hk : ∀ t c, (k t c : ℝ)=(s : ℝ)*n t c)
    (hn : ∀ t, (∑ c, n t c)=(N : ℝ)) : ∀ t, (∑ c, k t c)=s*N := by
  intro t
  have h : ((∑ c, k t c : ℕ) : ℝ)=(s*N : ℕ) := by
    simp only [Nat.cast_sum,hk,← Finset.mul_sum,hn,Nat.cast_mul]
  exact_mod_cast h

theorem cleared_population_moment (w : C → ℝ) {n : Population C}
    {k : Fin 3 → C → ℕ} {s : ℕ}
    (hk : ∀ t c, (k t c : ℝ)=(s : ℝ)*n t c) (t : Fin 3) :
    (∑ c, (k t c : ℝ)*w c)=(s : ℝ)*moment w n t := by
  simp only [hk,moment,mul_assoc,← Finset.mul_sum]

/-- The scaled certificate is an actual witness at the integral populations,
    not an assertion that the fractional populations themselves are CP. -/
theorem clear_population_certificate {u : Fin 2 → C → ℝ}
    {allowed : Fin 2 → C → C → C → Prop} {δ : C → ℝ} {n : Population C} {R : ℝ}
    (hc : Certificate u allowed δ n R) (hr : RationalPopulation n)
    (hp : NonnegativePopulation n) :
    ∃ s : ℕ, ∃ k : Fin 3 → C → ℕ, 0<s ∧
      (∀ t c, (k t c : ℝ)=(s : ℝ)*n t c) ∧
      Certificate u allowed δ (fun t c => (k t c : ℝ)) ((s : ℝ)*R) := by
  obtain ⟨s,k,hs,hk⟩ := clear_population_denominators n hr hp
  have he : (fun t c => (k t c : ℝ))=(s : ℝ) • n := by
    funext t c
    exact hk t c
  refine ⟨s,k,hs,hk,?_⟩
  rw [he]
  exact certificate_smul hc (by positivity)

end DegreeSix.Populations
