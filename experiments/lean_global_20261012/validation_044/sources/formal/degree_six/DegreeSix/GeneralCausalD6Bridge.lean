import DegreeSix.GeneralCausalOperationalContract
import DegreeSix.GeneralCausalExecution
import DegreeSix.CausalD6Contract

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open DegreeSix.Causal (Distribution)

variable {L S A O : Type*} [Fintype L] [Fintype S] [Fintype A] [Fintype O]

/-- The old three-round kernels form exactly one new horizon-three machine. -/
def fromThreeRound (M : DegreeSix.Causal.Machine L S A O) : Machine 3 L S A O :=
  ⟨M.encode,M.transition⟩

omit [Fintype L] [Fintype A] in
theorem to_from_three_round (M : DegreeSix.Causal.Machine L S A O) :
    toThreeRound (fromThreeRound M)=M := by cases M; rfl

omit [Fintype L] [Fintype A] in
theorem from_to_three_round (M : Machine 3 L S A O) :
    fromThreeRound (toThreeRound M)=M := by cases M; rfl

/-- Both simulator optimization domains are in explicit bijection;
    no restriction on encoders or kernels is added by the new model. -/
def threeRoundMachineEquiv : Machine 3 L S A O ≃ DegreeSix.Causal.Machine L S A O :=
  ⟨toThreeRound,fromThreeRound,from_to_three_round,to_from_three_round⟩

omit [Fintype L] in
theorem from_three_round_transcript_law (M : DegreeSix.Causal.Machine L S A O)
    (π : Policy 3 A O) (i : L) :
    transcriptLaw (fromThreeRound M) π i=DegreeSix.Causal.transcriptLaw M π i := rfl

theorem from_three_round_preparation_law (M : DegreeSix.Causal.Machine L S A O)
    (π : Policy 3 A O) (ρ : Distribution L) :
    preparationLaw (fromThreeRound M) π ρ=DegreeSix.Causal.preparationLaw M π ρ := rfl

abbrev GeneralD6Machine (q : ℕ) :=
  Machine 3 (DegreeSix.Causal.D6Label q) DegreeSix.Causal.D6State
    (DegreeSix.Causal.D6Label q) (DegreeSix.Causal.D6Label q)

/-- Point-preparation errors agree for every natural q, every fixed
    simulator, and every adaptive behavioral policy. -/
theorem d6_error_identification (q : ℕ) (M : GeneralD6Machine q)
    (π : Policy 3 (DegreeSix.Causal.D6Label q) (DegreeSix.Causal.D6Label q))
    (i : DegreeSix.Causal.D6Label q) :
    error (DegreeSix.Causal.d6Response q) M π i=
      DegreeSix.Causal.d6Error q (toThreeRound M) π i := rfl

theorem d6_worst_case_identification (q : ℕ) (M : GeneralD6Machine q) :
    worstCaseError (DegreeSix.Causal.d6Response q) M=
      DegreeSix.Causal.d6WorstCaseError q (toThreeRound M) := rfl

theorem d6_worst_case_range_identification (q : ℕ) :
    Set.range (worstCaseError (S := DegreeSix.Causal.D6State) (T := 3)
      (DegreeSix.Causal.d6Response q))=Set.range (DegreeSix.Causal.d6WorstCaseError q) := by
  ext r
  constructor
  · rintro ⟨M,rfl⟩
    exact ⟨toThreeRound M,(d6_worst_case_identification q M).symm⟩
  · rintro ⟨M,rfl⟩
    exact ⟨fromThreeRound M,rfl⟩

/-- The operational infimum itself, over every machine, is unchanged.
    The equality requires no large-q threshold or profile assumption. -/
theorem d6_minimax_identification (q : ℕ) :
    minimaxError (S := DegreeSix.Causal.D6State) (T := 3) (DegreeSix.Causal.d6Response q)=
      DegreeSix.Causal.d6MinimaxError q := by
  unfold minimaxError DegreeSix.Causal.d6MinimaxError
  rw [d6_worst_case_range_identification]

end DegreeSix.GeneralCausal
