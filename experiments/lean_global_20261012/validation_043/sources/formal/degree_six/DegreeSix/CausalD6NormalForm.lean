import DegreeSix.CausalNormalForm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical

theorem d6_response_zero (q : ℕ) (i : D6Label q) : d6Response q i (d6ZeroLabel q)=i := by
  apply Fin.ext
  simp [d6Response,d6ZeroLabel,Nat.mod_eq_of_lt i.is_lt]

theorem d6_ideal_zero_transcript (q : ℕ) (i : D6Label q) :
    idealTranscript (d6Response q) (constantDeterministicPolicy (d6ZeroLabel q)) i=
      constantTranscript (d6ZeroLabel q) i := by
  simp [idealTranscript,constantDeterministicPolicy,d6_response_zero,
    constantTranscript,threeObservationHistory]

theorem d6_zero_policy_constant (q : ℕ) :
    d6ZeroPolicy q=deterministicPolicy (constantDeterministicPolicy (d6ZeroLabel q)) := rfl

theorem d6_zero_error_is_failure (q : ℕ) (M : D6Machine q) (i : D6Label q) :
    d6Error q M (d6ZeroPolicy q) i=
      1-transcriptLaw M (d6ZeroPolicy q) i (constantTranscript (d6ZeroLabel q) i) := by
  rw [d6_zero_policy_constant,d6_deterministic_error_is_failure,d6_ideal_zero_transcript]

/-- Every D6 machine, including at q=0, has one calendar machine with
    supported occupied rows and no greater zero-action error for any label. -/
theorem d6_exists_calendar_normal_form (q : ℕ) (M : D6Machine q) :
    ∃ f : Calendar (D6Label q) D6State, ∃ b : CalendarEmissions (D6Label q) D6State,
      CalendarSupported f b ∧
      ∀ i, d6Error q (calendarMachine f b 0) (d6ZeroPolicy q) i≤
        d6Error q M (d6ZeroPolicy q) i := by
  obtain ⟨f,b,hb,h⟩ := exists_calendar_normal_form M (d6ZeroLabel q) (0 : D6State)
  refine ⟨f,b,hb,?_⟩
  intro i
  rw [d6_zero_error_is_failure,d6_zero_error_is_failure,d6_zero_policy_constant]
  exact sub_le_sub_left (h i) 1

/-- The original worst-case guarantee implies simultaneous calendar
    success bounds. This is a necessary bound, before action transport. -/
theorem d6_calendar_success_from_worst (q : ℕ) (M : D6Machine q) :
    ∃ f : Calendar (D6Label q) D6State, ∃ b : CalendarEmissions (D6Label q) D6State,
      CalendarSupported f b ∧ ∀ i,
        1-d6WorstCaseError q M≤b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) := by
  obtain ⟨f,b,hb,h⟩ := d6_exists_calendar_normal_form q M
  refine ⟨f,b,hb,?_⟩
  intro i
  have hi := (h i).trans (d6_error_le_worst_case q M _ i)
  rw [d6_zero_error_is_failure,d6_zero_policy_constant,calendar_constant_probability] at hi
  linarith

end DegreeSix.Causal
