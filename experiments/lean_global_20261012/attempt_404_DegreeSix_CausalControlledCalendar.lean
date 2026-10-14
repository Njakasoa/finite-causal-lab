import DegreeSix.CausalControlledHistory

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A O : Type*} [Fintype L] [Fintype S] [Fintype A] [Fintype O]

/-- One common machine. Each fresh proposal determines both the emitted
    response and the next persistent state. No preparation or history is
    passed to its transition kernels. -/
def controlledCalendarMachine (response : L → A → O) (f : Calendar L S)
    (b : CalendarEmissions L S) (sFinal : S) : Machine L S A O where
  encode i := pure (f 0 i)
  transition
    | ⟨0,_⟩,s,a => map (fun z => (response z a,f 1 z)) (b 0 s)
    | ⟨1,_⟩,s,a => map (fun z => (response z a,f 2 z)) (b 1 s)
    | ⟨2,_⟩,s,a => map (fun z => (response z a,sFinal)) (b 2 s)

/-- The actual full transcript law under any adaptive deterministic
    policy, expanded in three proposals with causally computed actions. -/
theorem controlled_calendar_transcript_expansion (response : L → A → O)
    (f : Calendar L S) (b : CalendarEmissions L S) (sFinal : S)
    (π : DeterministicPolicy A O) (i : L) :
    transcriptLaw (controlledCalendarMachine response f b sFinal) (deterministicPolicy π) i=
      bind (b 0 (f 0 i)) (fun z0 => bind (b 1 (f 1 z0)) (fun z1 =>
        map (controlledHistoryThree response π z0 z1) (b 2 (f 2 z1)))) := by
  simp only [transcriptLaw,thirdLaw,secondLaw,firstLaw,initialLaw,advance,
    controlledCalendarMachine,deterministicPolicy,pure_bind,bind_assoc,bind_map,map_bind,
    map_pure,map_composition,Function.comp_def,controlledHistoryThree,controlledHistoryTwo,
    controlledHistoryOne]

/-- Response injectivity identifies success even for policies that choose
    their next action from an erroneous observable prefix. -/
theorem controlled_calendar_ideal_probability (response : L → A → O)
    (hinj : ∀ a, Function.Injective (fun i => response i a))
    (f : Calendar L S) (b : CalendarEmissions L S) (sFinal : S)
    (π : DeterministicPolicy A O) (i : L) :
    transcriptLaw (controlledCalendarMachine response f b sFinal) (deterministicPolicy π) i
      (idealTranscript response π i)=b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) := by
  have hh (z0 z1 z2 : L) : idealTranscript response π i=controlledHistoryThree response π z0 z1 z2 ↔
      z0=i ∧ z1=i ∧ z2=i := by
    rw [eq_comm]
    exact controlled_history_three_eq_ideal response hinj π z0 z1 z2 i
  rw [controlled_calendar_transcript_expansion]
  simp [bind,map,pure,hh,ite_and]

theorem controlled_calendar_error_is_product_failure (response : L → A → O)
    (hinj : ∀ a, Function.Injective (fun i => response i a))
    (f : Calendar L S) (b : CalendarEmissions L S) (sFinal : S)
    (π : DeterministicPolicy A O) (i : L) :
    tv (transcriptLaw (controlledCalendarMachine response f b sFinal) (deterministicPolicy π) i)
      (transcriptLaw (idealMachine response) (deterministicPolicy π) i)=
      1-b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) := by
  rw [deterministic_error_is_failure,controlled_calendar_ideal_probability response hinj]

end DegreeSix.Causal
