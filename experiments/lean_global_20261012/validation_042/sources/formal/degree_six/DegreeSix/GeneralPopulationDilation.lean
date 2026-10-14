import DegreeSix.PopulationDenominators

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Dilation
open scoped BigOperators

variable {M C : Type*}

def Population (M C : Type*) := M → C → ℝ

def Rational (n : Population M C) : Prop :=
  ∀ t c, ∃ q : ℚ, (q : ℝ) = n t c

def Nonnegative (n : Population M C) : Prop := ∀ t c, 0 ≤ n t c

/-- One positive dilation clears every population denominator for arbitrary
finite sets of modes and categories. Empty index sets cause no exception. -/
theorem clear_denominators [Fintype M] [Fintype C]
    (n : Population M C) (hr : Rational n) (hp : Nonnegative n) :
    ∃ s : ℕ, ∃ k : M → C → ℕ,
      0 < s ∧ ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c := by
  classical
  choose q hq using hr
  let s : ℕ := ∏ p : M × C, (q p.1 p.2).den
  have hs : 0 < s := Finset.prod_pos (fun p _ => (q p.1 p.2).den_pos)
  have hk : ∀ t c, ∃ k : ℕ, (k : ℝ) = (s : ℝ) * n t c := by
    intro t c
    have hqn : 0 ≤ q t c := by
      have h : 0 ≤ (q t c : ℝ) := by rw [hq]; exact hp t c
      exact_mod_cast h
    have hd : (q t c).den ∣ s :=
      Finset.dvd_prod_of_mem (fun p : M × C => (q p.1 p.2).den)
        (Finset.mem_univ (t, c))
    simpa only [hq] using Populations.rational_multiple_integral (q t c) hqn hd
  choose k hk using hk
  exact ⟨s, k, hs, hk⟩

/-- Every linear row moment scales exactly, with arbitrary real weights. -/
theorem scaled_row_moment [Fintype C] (w : M → C → ℝ)
    {n : Population M C} {k : M → C → ℕ} {s : ℕ}
    (hk : ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c) (t : M) :
    (∑ c, (k t c : ℝ) * w t c) = (s : ℝ) * ∑ c, n t c * w t c := by
  simp only [hk, mul_assoc, ← Finset.mul_sum]

/-- The same identity holds for global linear moments, without equal rows. -/
theorem scaled_global_moment [Fintype M] [Fintype C] (w : M → C → ℝ)
    {n : Population M C} {k : M → C → ℕ} {s : ℕ}
    (hk : ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c) :
    (∑ t, ∑ c, (k t c : ℝ) * w t c) =
      (s : ℝ) * ∑ t, ∑ c, n t c * w t c := by
  simp only [scaled_row_moment w hk, ← Finset.mul_sum]

theorem scaled_row_total [Fintype C]
    {n : Population M C} {k : M → C → ℕ} {s : ℕ} (N : M → ℕ)
    (hk : ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c)
    (hn : ∀ t, (∑ c, n t c) = (N t : ℝ)) :
    ∀ t, (∑ c, k t c) = s * N t := by
  intro t
  have h : ((∑ c, k t c : ℕ) : ℝ) = (s * N t : ℕ) := by
    simp only [Nat.cast_sum, hk, ← Finset.mul_sum, hn, Nat.cast_mul]
  exact_mod_cast h

theorem scaled_category_total [Fintype M]
    {n : Population M C} {k : M → C → ℕ} {s : ℕ} (N : C → ℕ)
    (hk : ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c)
    (hn : ∀ c, (∑ t, n t c) = (N c : ℝ)) :
    ∀ c, (∑ t, k t c) = s * N c := by
  intro c
  have h : ((∑ t, k t c : ℕ) : ℝ) = (s * N c : ℕ) := by
    simp only [Nat.cast_sum, hk, ← Finset.mul_sum, hn, Nat.cast_mul]
  exact_mod_cast h

/-- Integral degree moments return integral sums after dilation. No
integrality is imposed on the individual rational populations. -/
theorem scaled_integral_degree_sum [Fintype C] (d : M → C → ℕ)
    {n : Population M C} {k : M → C → ℕ} {s : ℕ} (H : M → ℕ)
    (hk : ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c)
    (hH : ∀ t, (∑ c, n t c * (d t c : ℝ)) = (H t : ℝ)) :
    ∀ t, (∑ c, k t c * d t c) = s * H t := by
  intro t
  have h := scaled_row_moment (fun t c => (d t c : ℝ)) hk t
  rw [hH] at h
  exact_mod_cast h

/-- A category is absent after dilation exactly when it was absent before.
The strictly positive scale is essential for the reverse implication. -/
theorem scaled_zero_iff {n : Population M C} {k : M → C → ℕ} {s : ℕ}
    (hs : 0 < s) (hk : ∀ t c, (k t c : ℝ) = (s : ℝ) * n t c)
    (t : M) (c : C) : k t c = 0 ↔ n t c = 0 := by
  have hs' : (s : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hs)
  have hnat : k t c = 0 ↔ (k t c : ℝ) = 0 := by norm_cast
  rw [hnat, hk, mul_eq_zero]
  simp only [hs', false_or]

/-- The selected dilation simultaneously preserves all totals and all linear
moments. This is an existential construction, not a bounded search. -/
theorem clear_denominators_with_invariants [Fintype M] [Fintype C]
    (n : Population M C) (hr : Rational n) (hp : Nonnegative n) :
    ∃ s : ℕ, ∃ k : M → C → ℕ, 0 < s ∧
      (∀ t c, (k t c : ℝ) = (s : ℝ) * n t c) ∧
      (∀ w : M → C → ℝ, ∀ t,
        (∑ c, (k t c : ℝ) * w t c) = (s : ℝ) * ∑ c, n t c * w t c) ∧
      (∀ t c, k t c = 0 ↔ n t c = 0) := by
  obtain ⟨s, k, hs, hk⟩ := clear_denominators n hr hp
  exact ⟨s, k, hs, hk, fun w t => scaled_row_moment w hk t,
    fun t c => scaled_zero_iff hs hk t c⟩

end DegreeSix.GeneralPopulation.Dilation
