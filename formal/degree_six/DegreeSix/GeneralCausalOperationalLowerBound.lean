import DegreeSix.GeneralCausalOperationalContract
import DegreeSix.GeneralCausalSpectralLowerBound

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution tv)

variable {m T q r : ℕ} {L A : Type*} [Fintype L] [Fintype A]

omit [Fintype L] [Fintype A] in
theorem ideal_constant_history (response : L → A → L) (a₀ : A)
    (hzero : ∀ i, response i a₀ = i) (i : L) (k : ℕ) (hk : k ≤ T) :
    idealHistory response (constantDeterministicPolicy a₀) i k hk =
      constantHistory a₀ i k := by
  induction k with
  | zero => rfl
  | succ k ih =>
      simp only [idealHistory, constantHistory, ih, constantDeterministicPolicy, hzero]

omit [Fintype L] [Fintype A] in
theorem ideal_constant_transcript (response : L → A → L) (a₀ : A)
    (hzero : ∀ i, response i a₀ = i) (i : L) :
    idealTranscript (T := T) response (constantDeterministicPolicy a₀) i =
      constantTranscript a₀ i :=
  ideal_constant_history response a₀ hzero i T le_rfl

/-- The lower bound uses one available action whose ideal response is
    the prepared label. It fixes a point preparation after the machine. -/
theorem inverse_integer_minimum_failure_le_worst_case [Nonempty L]
    (hm : 0 < m) (hT : 0 < T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i)
    (M : Machine T L (Fin m) A L) :
    1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T ≤
      worstCaseError response M := by
  obtain ⟨i, hi⟩ := exists_label_transcript_success_le_inverse_integer_minimum
    hm hT hcard M a₀
  have he : error response M (deterministicPolicy (constantDeterministicPolicy a₀)) i =
      1 - transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a₀)) i
        (constantTranscript a₀ i) := by
    unfold error
    rw [deterministic_error_is_failure, ideal_constant_transcript response a₀ hzero]
  have hw := error_le_worst_case response M
    (deterministicPolicy (constantDeterministicPolicy a₀)) i
  linarith

theorem inverse_integer_minimum_failure_le_minimax [Nonempty L]
    (hm : 0 < m) (hT : 0 < T) (hcard : Fintype.card L = m * q + r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r) ^ T ≤
      minimaxError (S := Fin m) (T := T) response := by
  let i₀ : L := Classical.choice inferInstance
  let s₀ : Fin m := ⟨0, hm⟩
  let M₀ : Machine T L (Fin m) A L :=
    ⟨fun _ => DegreeSix.Causal.pure s₀, fun _ _ _ => DegreeSix.Causal.pure (i₀, s₀)⟩
  apply le_csInf ⟨_, Set.mem_range_self M₀⟩
  rintro x ⟨M, rfl⟩
  exact inverse_integer_minimum_failure_le_worst_case hm hT hcard response a₀ hzero M

end DegreeSix.GeneralCausal
