import DegreeSix.CausalCalendarMachine

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
variable {L A O : Type*}

def controlledHistoryOne (response : L → A → O) (π : DeterministicPolicy A O)
    (z0 : L) : History A O 1 :=
  Fin.snoc emptyHistory (π 0 emptyHistory,response z0 (π 0 emptyHistory))

def controlledHistoryTwo (response : L → A → O) (π : DeterministicPolicy A O)
    (z0 z1 : L) : History A O 2 :=
  let h := controlledHistoryOne response π z0
  Fin.snoc h (π 1 h,response z1 (π 1 h))

def controlledHistoryThree (response : L → A → O) (π : DeterministicPolicy A O)
    (z0 z1 z2 : L) : History A O 3 :=
  let h := controlledHistoryTwo response π z0 z1
  Fin.snoc h (π 2 h,response z2 (π 2 h))

/-- Equality of extended histories identifies the previous full history
    before applying response injectivity at their common current action. -/
theorem controlled_history_step_eq (response : L → A → O)
    (hinj : ∀ a, Function.Injective (fun i => response i a)) {t : ℕ}
    (chooseAction : History A O t → A) (h k : History A O t) (z i : L) :
    Fin.snoc (α := fun _ : Fin (t+1) => A × O) h (chooseAction h,response z (chooseAction h))=
      Fin.snoc (α := fun _ : Fin (t+1) => A × O) k
        (chooseAction k,response i (chooseAction k)) ↔ h=k ∧ z=i := by
  constructor
  · intro he
    obtain ⟨hk,hpair⟩ := Fin.snoc_inj.mp he
    refine ⟨hk,?_⟩
    have hr := congrArg Prod.snd hpair
    rw [hk] at hr
    exact hinj (chooseAction k) hr
  · rintro ⟨rfl,rfl⟩
    rfl

theorem controlled_history_one_eq (response : L → A → O)
    (hinj : ∀ a, Function.Injective (fun i => response i a))
    (π : DeterministicPolicy A O) (z i : L) :
    controlledHistoryOne response π z=controlledHistoryOne response π i ↔ z=i := by
  unfold controlledHistoryOne
  rw [controlled_history_step_eq response hinj]
  simp

theorem controlled_history_two_eq (response : L → A → O)
    (hinj : ∀ a, Function.Injective (fun i => response i a))
    (π : DeterministicPolicy A O) (z0 z1 i : L) :
    controlledHistoryTwo response π z0 z1=controlledHistoryTwo response π i i ↔ z0=i ∧ z1=i := by
  unfold controlledHistoryTwo
  rw [controlled_history_step_eq response hinj,controlled_history_one_eq response hinj]

theorem ideal_transcript_eq_controlled (response : L → A → O)
    (π : DeterministicPolicy A O) (i : L) :
    idealTranscript response π i=controlledHistoryThree response π i i i := rfl

theorem controlled_history_three_eq_ideal (response : L → A → O)
    (hinj : ∀ a, Function.Injective (fun i => response i a))
    (π : DeterministicPolicy A O) (z0 z1 z2 i : L) :
    controlledHistoryThree response π z0 z1 z2=idealTranscript response π i ↔
      z0=i ∧ z1=i ∧ z2=i := by
  rw [ideal_transcript_eq_controlled]
  unfold controlledHistoryThree
  rw [controlled_history_step_eq response hinj,controlled_history_two_eq response hinj]
  exact and_assoc

end DegreeSix.Causal
