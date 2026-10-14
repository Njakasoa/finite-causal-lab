import DegreeSix.CausalPolicyMixture

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S S' A O Ξ : Type*}
variable [Fintype S] [Fintype S'] [Fintype A] [Fintype O] [Fintype Ξ]

/-- The tester's private seed is drawn independently before the machine
    initialization. The seed is not an extra state of the machine. -/
def seededInitialLaw (M : Machine L S A O) (ρ : Distribution Ξ) (i : L) :
    Distribution ((History A O 0 × S) × Ξ) :=
  bind ρ (fun ξ => map (fun hs => (hs,ξ)) (initialLaw M i))

/-- The tester retains its seed. The machine still receives only its own
    state and the current action, through its original transition kernel. -/
def seededAdvance (M : Machine L S A O) (d : Ξ → DeterministicPolicy A O)
    (t : Fin 3) (hξ : (History A O t.val × S) × Ξ) :
    Distribution ((History A O (t.val+1) × S) × Ξ) :=
  map (fun hs => (hs,hξ.2)) (advance M (deterministicPolicy (d hξ.2)) t hξ.1)

def seededFirstLaw (M : Machine L S A O) (ρ : Distribution Ξ)
    (d : Ξ → DeterministicPolicy A O) (i : L) : Distribution ((History A O 1 × S) × Ξ) :=
  bind (seededInitialLaw M ρ i) (seededAdvance M d 0)

def seededSecondLaw (M : Machine L S A O) (ρ : Distribution Ξ)
    (d : Ξ → DeterministicPolicy A O) (i : L) : Distribution ((History A O 2 × S) × Ξ) :=
  bind (seededFirstLaw M ρ d i) (seededAdvance M d 1)

def seededThirdLaw (M : Machine L S A O) (ρ : Distribution Ξ)
    (d : Ξ → DeterministicPolicy A O) (i : L) : Distribution ((History A O 3 × S) × Ξ) :=
  bind (seededSecondLaw M ρ d i) (seededAdvance M d 2)

def seededTranscriptLaw (M : Machine L S A O) (ρ : Distribution Ξ)
    (d : Ξ → DeterministicPolicy A O) (i : L) : Distribution (History A O 3) :=
  map (fun hξ => hξ.1.1) (seededThirdLaw M ρ d i)

/-- Exact conditioning on the independently retained tester seed, proved
    from the seeded execution kernels. The simulator's state is unchanged. -/
theorem seeded_transcript_mixture (M : Machine L S A O) (ρ : Distribution Ξ)
    (d : Ξ → DeterministicPolicy A O) (i : L) :
    seededTranscriptLaw M ρ d i=
      bind ρ (fun ξ => transcriptLaw M (deterministicPolicy (d ξ)) i) := by
  simp only [seededTranscriptLaw,seededThirdLaw,seededSecondLaw,seededFirstLaw,
    seededInitialLaw,seededAdvance,transcriptLaw,thirdLaw,secondLaw,firstLaw,
    bind_assoc,bind_map,map_bind,map_composition,Function.comp_def]
  rfl

theorem finite_seeded_tv_bound (M : Machine L S A O) (N : Machine L S' A O)
    (i : L) {R : ℝ}
    (hR : ∀ d : DeterministicPolicy A O,
      tv (transcriptLaw M (deterministicPolicy d) i)
        (transcriptLaw N (deterministicPolicy d) i) ≤ R)
    (ρ : Distribution Ξ) (d : Ξ → DeterministicPolicy A O) :
    tv (seededTranscriptLaw M ρ d i) (seededTranscriptLaw N ρ d i) ≤ R := by
  rw [seeded_transcript_mixture,seeded_transcript_mixture]
  exact tv_common_mixture_bound ρ _ _ (fun ξ => hR (d ξ))

end DegreeSix.Causal
