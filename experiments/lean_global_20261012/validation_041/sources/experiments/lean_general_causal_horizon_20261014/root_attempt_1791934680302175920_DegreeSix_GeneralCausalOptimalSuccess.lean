import DegreeSix.GeneralCausalOperationalMinimax

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical

variable {T : ℕ} {L S A : Type*} [Fintype L] [Fintype S] [Fintype A]

/-- The actual worst constant-word probability after fixing one machine
    and one constant action. The formula does not contain a tensor. -/
def worstConstantSuccess (M : Machine T L S A L) (a₀ : A) : ℝ :=
  sInf (Set.range (fun i : L => transcriptLaw M
    (deterministicPolicy (constantDeterministicPolicy a₀)) i (constantTranscript a₀ i)))

/-- Optimize over one common stochastic encoder and transducer, before
    the point preparation is selected. -/
def optimalConstantSuccess (T : ℕ) (L S A : Type*) [Fintype L] [Fintype S] [Fintype A]
    (a₀ : A) : ℝ := sSup (Set.range (fun M : Machine T L S A L => worstConstantSuccess M a₀))

theorem worst_constant_success_le (M : Machine T L S A L) (a₀ : A) (i : L) :
    worstConstantSuccess M a₀ ≤ transcriptLaw M
      (deterministicPolicy (constantDeterministicPolicy a₀)) i (constantTranscript a₀ i) := by
  apply csInf_le
  · refine ⟨0, ?_⟩
    rintro x ⟨j, rfl⟩
    exact (transcriptLaw M _ j).nonnegative _
  · exact Set.mem_range_self i

variable {m q r : ℕ} [Nonempty L]

theorem worst_constant_success_le_inverse_integer_minimum (hm : 0 < m) (hT : 0 < T)
    (hcard : Fintype.card L = m * q + r) (M : Machine T L (Fin m) A L) (a₀ : A) :
    worstConstantSuccess M a₀ ≤ 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  obtain ⟨i, hi⟩ := exists_label_transcript_success_le_inverse_integer_minimum hm hT hcard M a₀
  exact (worst_constant_success_le M a₀ i).trans hi

theorem optimal_constant_success_spectral_formula (hm : 0 < m) (hT : 2 ≤ T)
    (hcard : Fintype.card L = m * q + r) (a₀ : A) :
    optimalConstantSuccess T L (Fin m) A a₀ =
      1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
  let response : L → A → L := fun i _ => i
  obtain ⟨M, he, _⟩ := exists_machine_spectral_worst hm hT hcard response a₀ (fun _ => rfl)
  have hM : worstConstantSuccess M a₀ =
      1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T := by
    apply le_antisymm
    · exact worst_constant_success_le_inverse_integer_minimum hm (by omega) hcard M a₀
    · apply le_csInf ⟨_, Set.mem_range_self (Classical.choice inferInstance)⟩
      rintro x ⟨i, rfl⟩
      have hw := error_le_worst_case response M
        (deterministicPolicy (constantDeterministicPolicy a₀)) i
      unfold error at hw
      rw [deterministic_error_is_failure,
        ideal_constant_transcript response a₀ (fun _ => rfl), he] at hw
      linarith
  have hne : (Set.range (fun N : Machine T L (Fin m) A L => worstConstantSuccess N a₀)).Nonempty :=
    ⟨_, Set.mem_range_self M⟩
  have hb : BddAbove (Set.range (fun N : Machine T L (Fin m) A L => worstConstantSuccess N a₀)) := by
    refine ⟨1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T, ?_⟩
    rintro x ⟨N, rfl⟩
    exact worst_constant_success_le_inverse_integer_minimum hm (by omega) hcard N a₀
  apply le_antisymm
  · apply csSup_le hne
    rintro x ⟨N, rfl⟩
    exact worst_constant_success_le_inverse_integer_minimum hm (by omega) hcard N a₀
  · rw [← hM]
    exact le_csSup hb (Set.mem_range_self M)

theorem minimax_eq_one_sub_optimal_success (hm : 0 < m) (hT : 2 ≤ T)
    (hcard : Fintype.card L = m * q + r) (response : L → A → L)
    (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    minimaxError (S := Fin m) (T := T) response =
      1 - optimalConstantSuccess T L (Fin m) A a₀ := by
  rw [minimax_spectral_formula hm hT hcard response a₀ hzero,
    optimal_constant_success_spectral_formula hm hT hcard a₀]

end DegreeSix.GeneralCausal
