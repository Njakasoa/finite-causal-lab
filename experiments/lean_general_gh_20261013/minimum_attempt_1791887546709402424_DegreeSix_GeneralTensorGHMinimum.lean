import DegreeSix.GeneralTensorMarginBalancing
import DegreeSix.GeneralTensorGHMasses
import DegreeSix.GeneralTensorScalarLower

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
        nsmul_eq_mul]; ring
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

/-- GH.1 at the stable IG threshold: the actual infimum over all real
nonnegative tensors with natural margins equals the candidate scalar value.
The lower bound is tested against every feasible tensor, regardless of its
margin pattern, symmetry, support, or connectivity. -/
theorem finite_ig_gh_relaxed_minimum {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q) :
    ∃ (a b : ℕ) (z : ℝ) (A : RealTensor m T),
      A ∈ relaxedDomain m T q r ∧
      IsMinOn norm (relaxedDomain m T q r) A ∧
      relaxedMinimum m T q r = norm A ∧
      1 < z ∧
      ghStationarity T (layerIndex m T r)
        (DegreeSix.GeneralPopulation.IG.lowSize m r) r a b z = 0 ∧
      norm A =
        ((a : ℝ) * z ^ (layerIndex m T r) +
          (b : ℝ) * z ^ (layerIndex m T r + 1)) /
          ((DegreeSix.GeneralPopulation.IG.lowSize m r : ℝ) +
            (r : ℝ) * z ^ T) := by
  obtain ⟨a, b, z, A, hA, ha, hb, hz, hroot, hnorm⟩ :=
    finite_ig_gh_relaxed_reference hm hT hr hrm hq
  have hab : (a : ℝ) + (b : ℝ) = ((m * q + r : ℕ) : ℝ) := by
    rw [ha, hb]
    simpa only [Nat.cast_add, Nat.cast_mul] using finite_layer_mass_sum m T r q
  have hinc : (layerIndex m T r : ℝ) * (a : ℝ) +
      ((layerIndex m T r : ℝ) + 1) * (b : ℝ) =
        ((T * r * (q + 1) : ℕ) : ℝ) := by
    rw [ha, hb]
    simpa only [Nat.cast_mul, Nat.cast_add, Nat.cast_one, mul_assoc] using
      finite_high_incidence_identity m T r q
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hmin : IsMinOn norm (relaxedDomain m T q r) A := by
    intro B hB
    obtain ⟨hB0, hBmass, hBint⟩ :=
      (relaxed_iff_integer_margins m T q r B).mp hB
    change norm A ≤ norm B
    rw [hnorm]
    simpa only [DegreeSix.GeneralPopulation.IG.lowSize] using
      (integral_margins_scalar_lower hm0 hT0 hrm.le B hB0 hBint hBmass
        (layerIndex m T r) (a : ℝ) (b : ℝ) hab hinc hz.le)
  have heq : relaxedMinimum m T q r = norm A := by
    obtain ⟨B, hB, _, hBvalue⟩ := relaxed_minimum_attained hm0 hT0
    exact le_antisymm (relaxed_minimum_le hm0 hT0 hA)
      (by rw [hBvalue]; exact hmin hB)
  exact ⟨a, b, z, A, hA, hmin, heq, hz, hroot, hnorm⟩

end DegreeSix.GeneralTensor
