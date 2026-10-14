import DegreeSix.GeneralCausalOperationalMinimax

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution tv)

variable {T : ℕ} {L S A : Type*} [Fintype L] [Fintype S] [Fintype A]

def preparationError (response : L → A → L) (M : Machine T L S A L)
    (π : Policy T A L) (ρ : Distribution L) : ℝ :=
  tv (preparationLaw M π ρ) (preparationLaw (idealMachine response) π ρ)

/-- The actual supremum over every preparation law and behavioral
    adaptive policy, after the same machine has been chosen. -/
def preparationWorstCaseError (response : L → A → L) (M : Machine T L S A L) : ℝ :=
  sSup (Set.range (fun rp : Distribution L × Policy T A L => preparationError response M rp.2 rp.1))

def preparationMinimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (preparationWorstCaseError (T := T) (S := S) response))

theorem pure_preparation_error (response : L → A → L) (M : Machine T L S A L)
    (π : Policy T A L) (i : L) :
    preparationError response M π (DegreeSix.Causal.pure i) = error response M π i := by
  simp [preparationError, preparationLaw, error]

/-- Point preparations and all mixtures have exactly the same worst
    error for every fixed common encoder and transducer. -/
theorem preparation_worst_case_eq_point (response : L → A → L) (M : Machine T L S A L)
    (a₀ : A) (i₀ : L) : preparationWorstCaseError response M = worstCaseError response M := by
  let π₀ : Policy T A L := deterministicPolicy (constantDeterministicPolicy a₀)
  have hb : BddAbove (Set.range (fun rp : Distribution L × Policy T A L =>
      preparationError response M rp.2 rp.1)) := by
    refine ⟨1, ?_⟩
    rintro x ⟨rp, rfl⟩
    exact DegreeSix.Causal.tv_le_one _ _
  apply le_antisymm
  · apply csSup_le
    · exact ⟨_, Set.mem_range_self (DegreeSix.Causal.pure i₀, π₀)⟩
    · rintro x ⟨rp, rfl⟩
      exact preparation_error_le_worst response M rp.2 rp.1
  · apply csSup_le
    · exact ⟨_, Set.mem_range_self (i₀, π₀)⟩
    · rintro x ⟨⟨i, π⟩, rfl⟩
      change error response M π i ≤ preparationWorstCaseError response M
      rw [← pure_preparation_error response M π i]
      exact le_csSup hb (Set.mem_range_self (DegreeSix.Causal.pure i, π))

theorem preparation_minimax_eq_point (response : L → A → L) (a₀ : A) (i₀ : L) :
    preparationMinimaxError (T := T) (S := S) response =
      minimaxError (T := T) (S := S) response := by
  unfold preparationMinimaxError minimaxError
  congr 1
  exact congrArg Set.range (funext (fun M => preparation_worst_case_eq_point response M a₀ i₀))

theorem preparation_minimax_spectral_formula {m q r : ℕ} [Nonempty L]
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    preparationMinimaxError (T := T) (S := Fin m) response =
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  rw [preparation_minimax_eq_point response a₀ (Classical.choice inferInstance)]
  exact minimax_spectral_formula hm hT hcard response a₀ hzero

theorem preparation_minimax_attained {m q r : ℕ} [Nonempty L]
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    ∃ M : Machine T L (Fin m) A L,
      preparationWorstCaseError response M = preparationMinimaxError (T := T) (S := Fin m) response := by
  obtain ⟨M, he⟩ := minimax_attained hm hT hcard response a₀ hzero
  refine ⟨M, ?_⟩
  rw [preparation_worst_case_eq_point response M a₀ (Classical.choice inferInstance),
    preparation_minimax_eq_point response a₀ (Classical.choice inferInstance)]
  exact he

end DegreeSix.GeneralCausal
