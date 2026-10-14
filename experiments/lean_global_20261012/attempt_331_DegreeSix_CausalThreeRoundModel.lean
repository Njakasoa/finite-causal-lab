import DegreeSix.CausalFiniteProbability

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators

/-- Full observable past: actions followed by observations. It belongs to
    the tester and is not an additional input to the machine transition. -/
abbrev History (Action Observation : Type*) (t : ℕ) := Fin t → Action × Observation

/-- Behavioral randomized policies may use the entire past. Each displayed
    conditional law is sampled independently of the machine's private draw. -/
abbrev Policy (Action Observation : Type*) [Fintype Action] :=
  (t : Fin 3) → History Action Observation t.val → Distribution Action

abbrev DeterministicPolicy (Action Observation : Type*) :=
  (t : Fin 3) → History Action Observation t.val → Action

/-- The preparation label is read once by initialize. At later tours the
    machine receives only external time, current state and current action.
    The emitted observation and updated state come from one fresh kernel. -/
structure Machine (Label State Action Observation : Type*) [Fintype State] [Fintype Observation] where
  encode : Label → Distribution State
  transition : Fin 3 → State → Action → Distribution (Observation × State)

variable {L S A O : Type*} [Fintype L] [Fintype S] [Fintype A] [Fintype O]

def emptyHistory : History A O 0 := Fin.elim0

def deterministicPolicy (π : DeterministicPolicy A O) : Policy A O :=
  fun t h => pure (π t h)

def initialLaw (M : Machine L S A O) (i : L) : Distribution (History A O 0 × S) :=
  map (fun s => (emptyHistory,s)) (M.encode i)

/-- The tester chooses its action first, then the machine emits and updates
    its sole persistent state. The observable pair is appended afterward. -/
def advance (M : Machine L S A O) (π : Policy A O) (t : Fin 3)
    (hs : History A O t.val × S) : Distribution (History A O (t.val+1) × S) :=
  bind (π t hs.1) (fun a => bind (M.transition t hs.2 a)
    (fun ys => pure (Fin.snoc hs.1 (a,ys.1),ys.2)))

def firstLaw (M : Machine L S A O) (π : Policy A O) (i : L) :
    Distribution (History A O 1 × S) := bind (initialLaw M i) (advance M π 0)

def secondLaw (M : Machine L S A O) (π : Policy A O) (i : L) :
    Distribution (History A O 2 × S) := bind (firstLaw M π i) (advance M π 1)

def thirdLaw (M : Machine L S A O) (π : Policy A O) (i : L) :
    Distribution (History A O 3 × S) := bind (secondLaw M π i) (advance M π 2)

def transcriptLaw (M : Machine L S A O) (π : Policy A O) (i : L) :
    Distribution (History A O 3) := map Prod.fst (thirdLaw M π i)

/-- The same fixed machine and policy are used under every preparation. -/
def preparationLaw (M : Machine L S A O) (π : Policy A O) (ρ : Distribution L) :
    Distribution (History A O 3) := bind ρ (transcriptLaw M π)

/-- The ideal source stores the preparation label as its own state and
    responds to the current action. Its memory budget is not the simulator's. -/
def idealMachine (response : L → A → O) : Machine L L A O :=
  ⟨fun i => pure i,fun _ i a => pure (response i a,i)⟩

def idealTranscript (response : L → A → O) (π : DeterministicPolicy A O) (i : L) :
    History A O 3 :=
  let h0 : History A O 0 := emptyHistory
  let a0 := π 0 h0
  let h1 := Fin.snoc h0 (a0,response i a0)
  let a1 := π 1 h1
  let h2 := Fin.snoc h1 (a1,response i a1)
  let a2 := π 2 h2
  Fin.snoc h2 (a2,response i a2)

omit [Fintype L] in
theorem transcript_law_normalized (M : Machine L S A O) (π : Policy A O) (i : L) :
    ∑ h, transcriptLaw M π i h=1 := (transcriptLaw M π i).normalized

omit [Fintype L] in
theorem transcript_law_nonnegative (M : Machine L S A O) (π : Policy A O) (i : L)
    (h : History A O 3) : 0 ≤ transcriptLaw M π i h :=
  (transcriptLaw M π i).nonnegative h

/-- An ideal transcript is a point mass only after fixing a deterministic
    policy and a point preparation. -/
theorem ideal_deterministic_transcript (response : L → A → O)
    (π : DeterministicPolicy A O) (i : L) :
    transcriptLaw (idealMachine response) (deterministicPolicy π) i=pure (idealTranscript response π i) := by
  simp [transcriptLaw,thirdLaw,secondLaw,firstLaw,initialLaw,idealMachine,
    advance,deterministicPolicy,idealTranscript]

theorem deterministic_error_is_failure (M : Machine L S A O) (response : L → A → O)
    (π : DeterministicPolicy A O) (i : L) :
    tv (transcriptLaw M (deterministicPolicy π) i)
      (transcriptLaw (idealMachine response) (deterministicPolicy π) i)=
        1-transcriptLaw M (deterministicPolicy π) i (idealTranscript response π i) := by
  rw [ideal_deterministic_transcript,tv_pure]

/-- A uniform point-preparation bound implies the same bound for every
    preparation mixture, with the simulator and policy chosen beforehand. -/
theorem preparation_error_bound (M : Machine L S A O) (response : L → A → O)
    (π : Policy A O) {R : ℝ}
    (hR : ∀ i, tv (transcriptLaw M π i) (transcriptLaw (idealMachine response) π i) ≤ R)
    (ρ : Distribution L) : tv (preparationLaw M π ρ)
      (preparationLaw (idealMachine response) π ρ) ≤ R :=
  tv_common_mixture_bound ρ _ _ hR

end DegreeSix.Causal
