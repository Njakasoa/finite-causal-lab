import DegreeSix.CausalFiniteProbability

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators
open DegreeSix.Causal (Distribution pure bind map tv)

/-- The tester's complete observable past, with each action before its
    observation. This history is not an argument of a machine kernel. -/
abbrev History (Action Observation : Type*) (k : ℕ) := Fin k → Action × Observation

/-- A fresh behavioral action draw conditional on the observable past.
    The finite horizon is fixed before the policy and preparation. -/
abbrev Policy (T : ℕ) (Action Observation : Type*) [Fintype Action] :=
  (t : Fin T) → History Action Observation t.val → Distribution Action

abbrev DeterministicPolicy (T : ℕ) (Action Observation : Type*) :=
  (t : Fin T) → History Action Observation t.val → Action

/-- One fixed causal machine is used for all labels and all policies.
    The preparation label is read only by encode. The state is its sole
    persistent memory; time is external, and emission/update is one fresh
    conditional draw after the current action has been chosen. -/
structure Machine (T : ℕ) (Label State Action Observation : Type*)
    [Fintype State] [Fintype Observation] where
  encode : Label → Distribution State
  transition : Fin T → State → Action → Distribution (Observation × State)

variable {T : ℕ} {L S A O : Type*}
variable [Fintype L] [Fintype S] [Fintype A] [Fintype O]

def emptyHistory : History A O 0 := Fin.elim0

def deterministicPolicy (π : DeterministicPolicy T A O) : Policy T A O :=
  fun t h => pure (π t h)

def initialLaw (M : Machine T L S A O) (i : L) :
    Distribution (History A O 0 × S) :=
  map (fun s => (emptyHistory,s)) (M.encode i)

/-- Choose an action, emit and update, then append the observed pair. -/
def advance (M : Machine T L S A O) (π : Policy T A O) (t : Fin T)
    (hs : History A O t.val × S) : Distribution (History A O (t.val+1) × S) :=
  bind (π t hs.1) (fun a => bind (M.transition t hs.2 a)
    (fun ys => pure (Fin.snoc hs.1 (a,ys.1),ys.2)))

/-- The actual joint law of the observable prefix and current private
    state. The bound is only an index proof, never a success hypothesis. -/
def prefixLaw (M : Machine T L S A O) (π : Policy T A O) (i : L) :
    (k : ℕ) → k ≤ T → Distribution (History A O k × S)
  | 0, _ => initialLaw M i
  | k+1, hk => bind (prefixLaw M π i k (Nat.le_of_succ_le hk))
      (advance M π ⟨k,Nat.lt_of_succ_le hk⟩)

omit [Fintype L] in
@[simp]
theorem prefixLaw_zero (M : Machine T L S A O) (π : Policy T A O)
    (i : L) (hk : 0 ≤ T) : prefixLaw M π i 0 hk=initialLaw M i := rfl

omit [Fintype L] in
@[simp]
theorem prefixLaw_succ (M : Machine T L S A O) (π : Policy T A O)
    (i : L) (k : ℕ) (hk : k+1 ≤ T) :
    prefixLaw M π i (k+1) hk=
      bind (prefixLaw M π i k (Nat.le_of_succ_le hk))
        (advance M π ⟨k,Nat.lt_of_succ_le hk⟩) := rfl

def transcriptLaw (M : Machine T L S A O) (π : Policy T A O) (i : L) :
    Distribution (History A O T) := map Prod.fst (prefixLaw M π i T le_rfl)

/-- The machine and policy are chosen once before this preparation law. -/
def preparationLaw (M : Machine T L S A O) (π : Policy T A O)
    (ρ : Distribution L) : Distribution (History A O T) :=
  bind ρ (transcriptLaw M π)

/-- The ideal source stores its own label; its memory is not charged to
    the simulator's state type. -/
def idealMachine (response : L → A → O) : Machine T L L A O :=
  ⟨fun i => pure i,fun _ i a => pure (response i a,i)⟩

/-- The ideal history is defined through the same action-before-observation
    recursion, for every prefix including the empty horizon. -/
def idealHistory (response : L → A → O) (π : DeterministicPolicy T A O)
    (i : L) : (k : ℕ) → k ≤ T → History A O k
  | 0, _ => emptyHistory
  | k+1, hk =>
      let h := idealHistory response π i k (Nat.le_of_succ_le hk)
      let a := π ⟨k,Nat.lt_of_succ_le hk⟩ h
      Fin.snoc h (a,response i a)

def idealTranscript (response : L → A → O) (π : DeterministicPolicy T A O)
    (i : L) : History A O T := idealHistory response π i T le_rfl

omit [Fintype S] in
theorem ideal_deterministic_prefix (response : L → A → O)
    (π : DeterministicPolicy T A O) (i : L) (k : ℕ) (hk : k ≤ T) :
    prefixLaw (idealMachine response) (deterministicPolicy π) i k hk=
      pure (idealHistory response π i k hk,i) := by
  induction k with
  | zero => simp [prefixLaw,initialLaw,idealMachine,idealHistory]
  | succ k ih =>
      rw [prefixLaw_succ,ih]
      simp [advance,deterministicPolicy,idealMachine,idealHistory]

omit [Fintype S] in
theorem ideal_deterministic_transcript (response : L → A → O)
    (π : DeterministicPolicy T A O) (i : L) :
    transcriptLaw (idealMachine response) (deterministicPolicy π) i=
      pure (idealTranscript response π i) := by
  simp [transcriptLaw,ideal_deterministic_prefix,idealTranscript]

omit [Fintype L] in
theorem transcript_law_normalized (M : Machine T L S A O)
    (π : Policy T A O) (i : L) : ∑ h, transcriptLaw M π i h=1 :=
  (transcriptLaw M π i).normalized

omit [Fintype L] in
theorem transcript_law_nonnegative (M : Machine T L S A O)
    (π : Policy T A O) (i : L) (h : History A O T) :
    0 ≤ transcriptLaw M π i h := (transcriptLaw M π i).nonnegative h

theorem deterministic_error_is_failure (M : Machine T L S A O)
    (response : L → A → O) (π : DeterministicPolicy T A O) (i : L) :
    tv (transcriptLaw M (deterministicPolicy π) i)
      (transcriptLaw (idealMachine response) (deterministicPolicy π) i)=
        1-transcriptLaw M (deterministicPolicy π) i (idealTranscript response π i) := by
  rw [ideal_deterministic_transcript,DegreeSix.Causal.tv_pure]

/-- A common bound for every point preparation survives every mixture. -/
theorem preparation_error_bound (M : Machine T L S A O)
    (response : L → A → O) (π : Policy T A O) {R : ℝ}
    (hR : ∀ i, tv (transcriptLaw M π i)
      (transcriptLaw (idealMachine response) π i) ≤ R) (ρ : Distribution L) :
    tv (preparationLaw M π ρ) (preparationLaw (idealMachine response) π ρ) ≤ R :=
  DegreeSix.Causal.tv_common_mixture_bound ρ _ _ hR

end DegreeSix.GeneralCausal
