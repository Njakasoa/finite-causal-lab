import DegreeSix.CausalControlledCalendar
import DegreeSix.CausalD6SpectralLowerBound
import Mathlib.Algebra.Group.Fin.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal

theorem d6_response_eq_add (q : ℕ) (i a : D6Label q) : d6Response q i a=i+a := rfl

theorem d6_response_injective (q : ℕ) (a : D6Label q) :
    Function.Injective (fun i => d6Response q i a) := by
  intro i j h
  change i+a=j+a at h
  exact add_right_cancel h

def d6ControlledCalendar (q : ℕ) (f : Calendar (D6Label q) D6State)
    (b : CalendarEmissions (D6Label q) D6State) : D6Machine q :=
  controlledCalendarMachine (d6Response q) f b 0

theorem d6_controlled_deterministic_error (q : ℕ) (f : Calendar (D6Label q) D6State)
    (b : CalendarEmissions (D6Label q) D6State) (π : D6DeterministicPolicy q) (i : D6Label q) :
    d6Error q (d6ControlledCalendar q f b) (deterministicPolicy π) i=
      1-b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) :=
  controlled_calendar_error_is_product_failure (d6Response q) (d6_response_injective q) f b 0 π i

/-- The one calendar machine is fixed before every label and adaptive
    policy. The original behavioral supremum is attained deterministically. -/
theorem d6_controlled_worst_case_upper (q : ℕ) (f : Calendar (D6Label q) D6State)
    (b : CalendarEmissions (D6Label q) D6State) (s : ℝ)
    (hs : ∀ i, s ≤ b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i)) :
    d6WorstCaseError q (d6ControlledCalendar q f b) ≤ 1-s := by
  obtain ⟨i,π,hπ⟩ := d6_worst_case_attained_deterministically q (d6ControlledCalendar q f b)
  rw [← hπ,d6_controlled_deterministic_error]
  exact sub_le_sub_left (hs i) 1

theorem d6_controlled_behavioral_error_upper (q : ℕ) (f : Calendar (D6Label q) D6State)
    (b : CalendarEmissions (D6Label q) D6State) (s : ℝ)
    (hs : ∀ i, s ≤ b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i))
    (π : D6Policy q) (i : D6Label q) :
    d6Error q (d6ControlledCalendar q f b) π i ≤ 1-s :=
  (d6_error_le_worst_case q _ π i).trans (d6_controlled_worst_case_upper q f b s hs)

end DegreeSix.Causal
