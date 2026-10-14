import DegreeSix.CausalEmissionBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A : Type*} [Fintype L] [Fintype S] [Fintype A]

abbrev Calendar (L S : Type*) := Fin 3 → L → S
abbrev CalendarEmissions (L S : Type*) [Fintype L] := Fin 3 → S → Distribution L

/-- A single admissible machine for every label. After an output y the
    next state is the next calendar block of y. No label or history is
    supplied to a transition, and actions are ignored until transport. -/
def calendarMachine (f : Calendar L S) (b : CalendarEmissions L S)
    (sFinal : S) : Machine L S A L where
  encode i := pure (f 0 i)
  transition
    | ⟨0,_⟩,s,_ => map (fun y => (y,f 1 y)) (b 0 s)
    | ⟨1,_⟩,s,_ => map (fun y => (y,f 2 y)) (b 1 s)
    | ⟨2,_⟩,s,_ => map (fun y => (y,sFinal)) (b 2 s)

theorem calendar_transcript_expansion (f : Calendar L S) (b : CalendarEmissions L S)
    (sFinal : S) (a : A) (i : L) :
    transcriptLaw (calendarMachine f b sFinal)
      (deterministicPolicy (constantDeterministicPolicy a)) i=
      bind (b 0 (f 0 i)) (fun y0 => bind (b 1 (f 1 y0)) (fun y1 =>
        map (threeObservationHistory a y0 y1) (b 2 (f 2 y1)))) := by
  rw [constant_transcript_expansion]
  simp only [calendarMachine,pure_bind,bind_map,map_composition,Function.comp_def]
  rfl

theorem calendar_constant_probability (f : Calendar L S) (b : CalendarEmissions L S)
    (sFinal : S) (a : A) (i : L) :
    transcriptLaw (calendarMachine f b sFinal)
      (deterministicPolicy (constantDeterministicPolicy a)) i (constantTranscript a i)=
      b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) := by
  have hh (y0 y1 y2 : L) : constantTranscript a i=threeObservationHistory a y0 y1 y2 ↔
      y0=i ∧ y1=i ∧ y2=i := by
    rw [eq_comm]
    exact three_history_eq_constant a y0 y1 y2 i
  rw [calendar_transcript_expansion]
  simp [bind,map,pure,hh,ite_and]

variable [Nonempty S]

def emissionCalendar (M : Machine L S A L) (a : A) : Calendar L S :=
  fun t i => bestEmissionState M a t i

def redirectedMachine (M : Machine L S A L) (a : A) (sFinal : S) : Machine L S A L :=
  calendarMachine (emissionCalendar M a) (emissionLaw M a) sFinal

/-- Purification and redirection improve all label successes together,
    with exactly the original state type and one common machine. -/
theorem redirected_machine_dominates (M : Machine L S A L) (a : A) (sFinal : S) :
    ∀ i : L, transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i
      (constantTranscript a i)≤
      transcriptLaw (redirectedMachine M a sFinal)
        (deterministicPolicy (constantDeterministicPolicy a)) i (constantTranscript a i) := by
  intro i
  rw [redirectedMachine,calendar_constant_probability]
  exact constant_probability_le_emission_product M a i i

end DegreeSix.Causal
