import DegreeSix.CausalFiniteProbability

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical

/-- The block of every label at each of the `T` rounds. -/
abbrev Calendar (T : ℕ) (L S : Type*) := Fin T → L → S

/-- One probability law on labels for every round and state. -/
abbrev CalendarEmissions (T : ℕ) (L S : Type*) [Fintype L] :=
  Fin T → S → DegreeSix.Causal.Distribution L

/-- Occupied blocks emit only their own labels. Empty blocks are unrestricted. -/
def CalendarSupported {T : ℕ} {L S : Type*} [Fintype L]
    (f : Calendar T L S) (b : CalendarEmissions T L S) : Prop :=
  ∀ t s, (∃ i, f t i = s) → ∀ j, f t j ≠ s → b t s j = 0

/-- Probability of emitting a given label at every round of its calendar. -/
def calendarSuccess {T : ℕ} {L S : Type*} [Fintype L]
    (f : Calendar T L S) (b : CalendarEmissions T L S) (i : L) : ℝ :=
  ∏ t, b t (f t i) i

theorem calendar_success_nonnegative {T : ℕ} {L S : Type*} [Fintype L]
    (f : Calendar T L S) (b : CalendarEmissions T L S) (i : L) :
    0 ≤ calendarSuccess f b i :=
  Finset.prod_nonneg (fun t _ => (b t (f t i)).nonnegative i)

end DegreeSix.GeneralCausal
