import DegreeSix.CausalBlockPruning

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A : Type*} [Fintype L]

def CalendarSupported (f : Calendar L S) (b : CalendarEmissions L S) : Prop :=
  ∀ t s, (∃ i, f t i=s) → ∀ j, f t j≠s → b t s j=0

theorem pruned_calendar_supported (f : Calendar L S) (b : CalendarEmissions L S) :
    CalendarSupported f (prunedCalendarEmissions f b) :=
  fun t s h j hj => pruned_calendar_support f b t s h j hj

variable [Fintype S] [Fintype A]

theorem pruning_increases_calendar_probability (f : Calendar L S)
    (b : CalendarEmissions L S) (sFinal : S) (a : A) (i : L) :
    transcriptLaw (calendarMachine f b sFinal)
      (deterministicPolicy (constantDeterministicPolicy a)) i (constantTranscript a i)≤
    transcriptLaw (calendarMachine f (prunedCalendarEmissions f b) sFinal)
      (deterministicPolicy (constantDeterministicPolicy a)) i (constantTranscript a i) := by
  rw [calendar_constant_probability,calendar_constant_probability]
  apply mul_le_mul (pruned_emission_dominates (f 0) _ (b 0 _) i rfl)
  · exact mul_le_mul (pruned_emission_dominates (f 1) _ (b 1 _) i rfl)
      (pruned_emission_dominates (f 2) _ (b 2 _) i rfl)
      ((b 2 _).nonnegative i) ((prunedCalendarEmissions f b 1 _).nonnegative i)
  · exact mul_nonneg ((b 1 _).nonnegative i) ((b 2 _).nonnegative i)
  · exact (prunedCalendarEmissions f b 0 _).nonnegative i

variable [Nonempty S]

/-- Simultaneous normal form for all point preparations, proved from the
    original transcript law. Only the constant-action guarantee is claimed. -/
theorem exists_calendar_normal_form (M : Machine L S A L) (a : A) (sFinal : S) :
    ∃ f : Calendar L S, ∃ b : CalendarEmissions L S,
      CalendarSupported f b ∧
      ∀ i : L, transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i
        (constantTranscript a i)≤
        transcriptLaw (calendarMachine f b sFinal)
          (deterministicPolicy (constantDeterministicPolicy a)) i (constantTranscript a i) := by
  refine ⟨emissionCalendar M a,
    prunedCalendarEmissions (emissionCalendar M a) (emissionLaw M a),
    pruned_calendar_supported _ _,?_⟩
  intro i
  exact (redirected_machine_dominates M a sFinal i).trans
    (pruning_increases_calendar_probability _ _ sFinal a i)

end DegreeSix.Causal
