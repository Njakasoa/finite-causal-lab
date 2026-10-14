import DegreeSix.FiniteTableLaw

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A O : Type*} [Fintype S] [Fintype A] [Fintype O]

/-- One deterministic action table at each of the three distinct times. -/
def assemblePolicy (f0 : History A O 0 → A) (f1 : History A O 1 → A)
    (f2 : History A O 2 → A) : DeterministicPolicy A O
  | ⟨0,_⟩ => f0
  | ⟨1,_⟩ => f1
  | ⟨2,_⟩ => f2

/-- The action has already been chosen. The only remaining random draw is
    the displayed machine kernel; its sole persistent memory remains S. -/
def actionStep (M : Machine L S A O) (t : Fin 3) (hs : History A O t.val × S)
    (a : A) : Distribution (History A O (t.val+1) × S) :=
  bind (M.transition t hs.2 a) (fun ys => pure (Fin.snoc hs.1 (a,ys.1),ys.2))

theorem advance_action_step (M : Machine L S A O) (π : Policy A O) (t : Fin 3)
    (hs : History A O t.val × S) :
    advance M π t hs=bind (π t hs.1) (actionStep M t hs) := rfl

theorem deterministic_advance_action_step (M : Machine L S A O)
    (d : DeterministicPolicy A O) (t : Fin 3) (hs : History A O t.val × S) :
    advance M (deterministicPolicy d) t hs=actionStep M t hs (d t hs.1) := by
  exact pure_bind (d t hs.1) _

def runTables (M : Machine L S A O) (i : L)
    (f0 : History A O 0 → A) (f1 : History A O 1 → A) (f2 : History A O 2 → A) :
    Distribution (History A O 3) :=
  bind (initialLaw M i) (fun h0 =>
    bind (actionStep M 0 h0 (f0 h0.1)) (fun h1 =>
      bind (actionStep M 1 h1 (f1 h1.1)) (fun h2 =>
        map Prod.fst (actionStep M 2 h2 (f2 h2.1)))))

/-- This is an exact expansion of the existing transcript law, rather
    than a replacement definition of a different operational problem. -/
theorem transcript_assembled_policy (M : Machine L S A O) (i : L)
    (f0 : History A O 0 → A) (f1 : History A O 1 → A) (f2 : History A O 2 → A) :
    transcriptLaw M (deterministicPolicy (assemblePolicy f0 f1 f2)) i=
      runTables M i f0 f1 f2 := by
  simp only [transcriptLaw,thirdLaw,secondLaw,firstLaw,map_bind,bind_assoc,
    deterministic_advance_action_step,assemblePolicy,runTables]
  rfl

theorem transcript_behavioral_expansion (M : Machine L S A O) (π : Policy A O) (i : L) :
    transcriptLaw M π i=
      bind (initialLaw M i) (fun h0 =>
        bind (π 0 h0.1) (fun a0 =>
          bind (actionStep M 0 h0 a0) (fun h1 =>
            bind (π 1 h1.1) (fun a1 =>
              bind (actionStep M 1 h1 a1) (fun h2 =>
                bind (π 2 h2.1) (fun a2 =>
                  map Prod.fst (actionStep M 2 h2 a2))))))) := by
  simp only [transcriptLaw,thirdLaw,secondLaw,firstLaw,advance_action_step,
    map_bind,bind_assoc]
  rfl

end DegreeSix.Causal
