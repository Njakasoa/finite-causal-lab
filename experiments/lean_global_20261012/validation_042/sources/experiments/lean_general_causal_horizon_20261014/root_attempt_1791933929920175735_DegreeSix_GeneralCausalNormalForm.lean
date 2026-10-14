import DegreeSix.GeneralCausalConstantBound
import DegreeSix.GeneralCausalCalendarData
import DegreeSix.CausalBlockPruning

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical

variable {T : ℕ} {L S A : Type*} [Fintype L] [Fintype S] [Nonempty S]

def emissionCalendar (M : Machine T L S A L) (a : A) : Calendar T L S :=
  fun t i => bestEmissionState M a t i

/-- Redistribution by a representative avoids every division, including
    occupied fibers that initially have zero emission mass. -/
def prunedCalendarEmissions (f : Calendar T L S) (b : CalendarEmissions T L S) :
    CalendarEmissions T L S :=
  fun t s => DegreeSix.Causal.prunedEmission (f t) s (b t s)

omit [Fintype S] [Nonempty S] in
theorem pruned_calendar_supported (f : Calendar T L S) (b : CalendarEmissions T L S) :
    CalendarSupported f (prunedCalendarEmissions f b) := by
  intro t s hs j hj
  exact DegreeSix.Causal.pruned_emission_support (f t) s (b t s) hs j hj

omit [Fintype S] [Nonempty S] in
theorem pruning_increases_calendar_probability (f : Calendar T L S)
    (b : CalendarEmissions T L S) (i : L) :
    calendarSuccess f b i ≤ calendarSuccess f (prunedCalendarEmissions f b) i := by
  apply Finset.prod_le_prod₀
  · intro t _
    exact (b t (f t i)).nonnegative i
  · intro t _
    exact DegreeSix.Causal.pruned_emission_dominates (f t) (f t i) (b t (f t i)) i rfl

/-- One calendar and one set of normalized block laws dominate all point
    preparations simultaneously under the fixed constant-action test.
    The encoder and all kernel randomization are arbitrary. -/
theorem exists_calendar_normal_form (M : Machine T L S A L) (a : A) :
    ∃ f : Calendar T L S, ∃ b : CalendarEmissions T L S,
      CalendarSupported f b ∧
      ∀ i, constantSuccessProbability M a i i ≤ calendarSuccess f b i := by
  let f := emissionCalendar M a
  let b : CalendarEmissions T L S := emissionLaw M a
  refine ⟨f, prunedCalendarEmissions f b, pruned_calendar_supported f b, ?_⟩
  intro i
  exact (constant_probability_le_emission_product M a i i).trans
    (pruning_increases_calendar_probability f b i)

end DegreeSix.GeneralCausal
