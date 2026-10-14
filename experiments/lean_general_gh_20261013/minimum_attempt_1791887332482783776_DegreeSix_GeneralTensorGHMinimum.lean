import DegreeSix.GeneralTensorMarginBalancing
import DegreeSix.GeneralTensorGHMasses

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG

/-- Exact sums of an integral two-level marginal profile; the high states
may be different in each mode in the surrounding relaxation. -/
theorem two_level_margins_mem_relaxed {m T q r : ℕ}
    (hT : 0 < T) (hrm : r < m) (high : Fin m → Bool)
    (hhigh : highSize high = r) (A : RealTensor m T)
    (hA : ∀ e, 0 ≤ A e)
    (hmargin : ∀ t i,
      margin A t i = if high i = true then (q : ℝ) + 1 else (q : ℝ)) :
    A ∈ relaxedDomain m T q r := by
  apply (relaxed_iff_integer_margins m T q r A).mpr
  refine ⟨hA, ?_, ?_⟩
  · let t₀ : Fin T := ⟨0, hT⟩
    have hmarg := sum_margins A t₀
    have hsum :
        (∑ i : Fin m,
          if high i = true then (q : ℝ) + 1 else (q : ℝ)) =
          (highSize high : ℝ) * ((q : ℝ) + 1) +
            (lowSize high : ℝ) * (q : ℝ) := by
      simp [highSize, lowSize, Finset.sum_ite, Finset.sum_const,
        nsmul_eq_mul] <;> ring
    have hlow : lowSize high = m - r := by
      have hcard := low_high_sizes high
      rw [hhigh] at hcard
      omega
    simp_rw [hmargin] at hmarg
    rw [hsum, hhigh, hlow] at hmarg
    rw [← hmarg]
    push_cast [Nat.cast_sub hrm.le]
    ring
  · intro t i
    by_cases hi : high i = true
    · refine ⟨q + 1, ?_⟩
      simp [hmargin t i, hi]
    · refine ⟨q, ?_⟩
      simp [hmargin t i, hi]

/-- The explicit CP construction is a feasible point of the *real*
integer-margin relaxation, with its genuine independent-mode norm. -/
theorem finite_ig_gh_relaxed_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    ∃ (a b : ℕ) (z : ℝ) (A : RealTensor m T),
      A ∈ relaxedDomain m T q r ∧
      (a : ℝ) = finiteLowerMass m T r q ∧
      (b : ℝ) = finiteUpperMass m T r q ∧
      1 < z ∧
      ghStationarity T (layerIndex m T r)
        (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b z = 0 ∧
      norm A =
        ((a : ℝ) * z ^ (layerIndex m T r) +
          (b : ℝ) * z ^ (layerIndex m T r + 1)) /
          ((DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) +
            (r : ℝ) * z ^ T) := by
  obtain ⟨high, a, b, z, A, hhigh, _, _, _, ha, hb, hz,
    hroot, hA, _, _, _, hmargin, hnorm⟩ :=
    finite_ig_gh_cp_reference hm hT hr hrm hq
  exact ⟨a, b, z, A,
    two_level_margins_mem_relaxed (by omega : 0 < T) hrm high hhigh A hA hmargin,
    ha, hb, hz, hroot, hnorm⟩

end DegreeSix.GeneralTensor
