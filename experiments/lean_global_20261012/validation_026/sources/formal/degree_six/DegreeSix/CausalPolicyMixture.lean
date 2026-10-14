import DegreeSix.CausalTableExecution

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A O : Type*} [Fintype S] [Fintype A] [Fintype O]

def runLastRandom (M : Machine L S A O) (π : Policy A O) (i : L)
    (f0 : History A O 0 → A) (f1 : History A O 1 → A) : Distribution (History A O 3) :=
  bind (initialLaw M i) (fun h0 =>
    bind (actionStep M 0 h0 (f0 h0.1)) (fun h1 =>
      bind (actionStep M 1 h1 (f1 h1.1)) (fun h2 =>
        bind (π 2 h2.1) (fun a2 => map Prod.fst (actionStep M 2 h2 a2)))))

def runLastTwoRandom (M : Machine L S A O) (π : Policy A O) (i : L)
    (f0 : History A O 0 → A) : Distribution (History A O 3) :=
  bind (initialLaw M i) (fun h0 =>
    bind (actionStep M 0 h0 (f0 h0.1)) (fun h1 =>
      bind (π 1 h1.1) (fun a1 =>
        bind (actionStep M 1 h1 a1) (fun h2 =>
          bind (π 2 h2.1) (fun a2 => map Prod.fst (actionStep M 2 h2 a2))))))

/-- A future table may be sampled at its first use: earlier machine draws
    and earlier action tables do not depend on it. -/
theorem average_last_table (M : Machine L S A O) (π : Policy A O) (i : L)
    (f0 : History A O 0 → A) (f1 : History A O 1 → A) :
    bind (tableLaw (π 2)) (fun f2 => runTables M i f0 f1 f2)=runLastRandom M π i f0 f1 := by
  unfold runTables runLastRandom
  rw [bind_commute]
  apply bind_congr
  intro h0
  rw [bind_commute]
  apply bind_congr
  intro h1
  rw [bind_commute]
  apply bind_congr
  intro h2
  exact table_law_evaluation (π 2) h2.1 (fun a2 => map Prod.fst (actionStep M 2 h2 a2))

theorem average_middle_table (M : Machine L S A O) (π : Policy A O) (i : L)
    (f0 : History A O 0 → A) :
    bind (tableLaw (π 1)) (fun f1 => runLastRandom M π i f0 f1)=runLastTwoRandom M π i f0 := by
  unfold runLastRandom runLastTwoRandom
  rw [bind_commute]
  apply bind_congr
  intro h0
  rw [bind_commute]
  apply bind_congr
  intro h1
  exact table_law_evaluation (π 1) h1.1 (fun a1 =>
    bind (actionStep M 1 h1 a1) (fun h2 =>
      bind (π 2 h2.1) (fun a2 => map Prod.fst (actionStep M 2 h2 a2))))

theorem average_first_table (M : Machine L S A O) (π : Policy A O) (i : L) :
    bind (tableLaw (π 0)) (fun f0 => runLastTwoRandom M π i f0)=transcriptLaw M π i := by
  rw [transcript_behavioral_expansion]
  unfold runLastTwoRandom
  rw [bind_commute]
  apply bind_congr
  intro h0
  exact table_law_evaluation (π 0) h0.1 (fun a0 =>
    bind (actionStep M 0 h0 a0) (fun h1 =>
      bind (π 1 h1.1) (fun a1 =>
        bind (actionStep M 1 h1 a1) (fun h2 =>
          bind (π 2 h2.1) (fun a2 => map Prod.fst (actionStep M 2 h2 a2))))))

/-- One law on deterministic tables, determined by the tester alone.
    It is independent of the machine, its states, and the preparation. -/
def policyMixture (π : Policy A O) : Distribution (DeterministicPolicy A O) :=
  bind (tableLaw (π 0)) (fun f0 =>
    bind (tableLaw (π 1)) (fun f1 =>
      map (assemblePolicy f0 f1) (tableLaw (π 2))))

/-- Exact equality with the original full transcript law. The same
    mixture works simultaneously for every machine and every label. -/
theorem transcript_policy_mixture (M : Machine L S A O) (π : Policy A O) (i : L) :
    transcriptLaw M π i=bind (policyMixture π)
      (fun d => transcriptLaw M (deterministicPolicy d) i) := by
  symm
  unfold policyMixture
  simp only [bind_assoc,bind_map]
  simp only [transcript_assembled_policy]
  trans bind (tableLaw (π 0)) (fun f0 => runLastTwoRandom M π i f0)
  · apply bind_congr
    intro f0
    trans bind (tableLaw (π 1)) (fun f1 => runLastRandom M π i f0 f1)
    · apply bind_congr
      intro f1
      exact average_last_table M π i f0 f1
    · exact average_middle_table M π i f0
  · exact average_first_table M π i

variable {S' : Type*} [Fintype S']

/-- The ideal law need not be a point mass for a randomized tester.
    Convexity uses the same table mixture in the two experiments. -/
theorem behavioral_tv_bound_from_deterministic (M : Machine L S A O)
    (N : Machine L S' A O) (i : L) {R : ℝ}
    (hR : ∀ d : DeterministicPolicy A O,
      tv (transcriptLaw M (deterministicPolicy d) i)
        (transcriptLaw N (deterministicPolicy d) i) ≤ R) (π : Policy A O) :
    tv (transcriptLaw M π i) (transcriptLaw N π i) ≤ R := by
  rw [transcript_policy_mixture M π i,transcript_policy_mixture N π i]
  exact tv_common_mixture_bound (policyMixture π) _ _ hR

end DegreeSix.Causal
