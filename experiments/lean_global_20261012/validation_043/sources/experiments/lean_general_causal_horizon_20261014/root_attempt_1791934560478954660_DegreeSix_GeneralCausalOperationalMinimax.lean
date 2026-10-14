import DegreeSix.GeneralCausalOperationalLowerBound
import DegreeSix.GeneralCausalControlledCalendar
import DegreeSix.GeneralCausalCalendarSpectralOptimality

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution tv)

variable {m T q r : ℕ} {L A : Type*}
variable [Fintype L] [Nonempty L] [Fintype A]

/-- One actual admissible machine attains the spectral value and the
    bound for all preparations and adaptive behavioral policies. -/
theorem exists_machine_spectral_worst (hm : 0 < m) (hT : 2 ≤ T)
    (hcard : Fintype.card L = m * q + r) (response : L → A → L)
    (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    ∃ M : Machine T L (Fin m) A L,
      worstCaseError response M = 1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T ∧
      ∀ (ρ : Distribution L) (π : Policy T A L),
        tv (preparationLaw M π ρ) (preparationLaw (idealMachine response) π ρ) ≤
          1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  obtain ⟨f, b, _, _, hs⟩ := integer_minimum_calendar_attainment (L := L) hm hT hcard
  let M := controlledCalendarMachine response (by omega : 0 < T) f b (⟨0, hm⟩ : Fin m)
  have hu : worstCaseError response M ≤
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
    apply csSup_le
    · exact ⟨_, Set.mem_range_self
        (Classical.choice inferInstance, deterministicPolicy (constantDeterministicPolicy a₀))⟩
    · rintro x ⟨⟨i, π⟩, rfl⟩
      have he := controlled_calendar_error_le response (by omega : 0 < T)
        f b (⟨0, hm⟩ : Fin m) π i
      change error response M π i ≤ _
      unfold error
      exact he.trans (sub_le_sub_left (hs i) 1)
  have hl := inverse_integer_minimum_failure_le_worst_case hm (by omega : 0 < T)
    hcard response a₀ hzero M
  refine ⟨M, le_antisymm hu hl, ?_⟩
  intro ρ π
  exact (preparation_error_le_worst response M π ρ).trans hu

/-- Equality of the actual infimum/supremum operational problem with the
    inverse-power formula. A neutral ideal action supplies the lower bound;
    the upper bound already covers every adaptive randomized policy. -/
theorem minimax_spectral_formula (hm : 0 < m) (hT : 2 ≤ T)
    (hcard : Fintype.card L = m * q + r) (response : L → A → L)
    (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    minimaxError (S := Fin m) (T := T) response =
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  obtain ⟨M, he, _⟩ := exists_machine_spectral_worst hm hT hcard response a₀ hzero
  have hb : BddBelow (Set.range (worstCaseError (S := Fin m) (T := T) response)) := by
    refine ⟨0, ?_⟩
    rintro x ⟨N, rfl⟩
    exact (worst_case_error_bounds response N a₀ (Classical.choice inferInstance)).1
  have hu : minimaxError (S := Fin m) (T := T) response ≤
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
    rw [← he]
    exact csInf_le hb (Set.mem_range_self M)
  exact le_antisymm hu
    (inverse_integer_minimum_failure_le_minimax hm (by omega : 0 < T) hcard response a₀ hzero)

theorem minimax_attained (hm : 0 < m) (hT : 2 ≤ T)
    (hcard : Fintype.card L = m * q + r) (response : L → A → L)
    (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    ∃ M : Machine T L (Fin m) A L,
      worstCaseError response M = minimaxError (S := Fin m) (T := T) response := by
  obtain ⟨M, he, _⟩ := exists_machine_spectral_worst hm hT hcard response a₀ hzero
  exact ⟨M, he.trans (minimax_spectral_formula hm hT hcard response a₀ hzero).symm⟩

end DegreeSix.GeneralCausal
