import DegreeSix.GeneralCausalPreparationMinimax
import DegreeSix.FiniteDistributionCalculus

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution pure bind map tv)

variable {T : ℕ} {L S A O K : Type*}
variable [Fintype S] [Fintype A] [Fintype O] [Fintype K]

/-- The tester samples an independent finite seed once and keeps it private.
    It is not a state coordinate or a kernel argument of the simulator. -/
def finiteSeedInitial (M : Machine T L S A O) (ν : Distribution K) (i : L) :
    Distribution (K × (History A O 0 × S)) :=
  bind ν (fun z => map (fun s => (z,(emptyHistory,s))) (M.encode i))

/-- The same seed is retained while the machine still sees only its own
    state, the current action and the external clock. Each conditional
    policy may use the full observable past and fresh private draws. -/
def finiteSeedAdvance (M : Machine T L S A O) (policies : K → Policy T A O) (t : Fin T)
    (zhs : K × (History A O t.val × S)) :
    Distribution (K × (History A O (t.val+1) × S)) :=
  map (fun hs => (zhs.1,hs)) (advance M (policies zhs.1) t zhs.2)

/-- Actual joint recursion with the tester seed kept at every round.
    The initial product enforces independence from the preparation label
    and the encoder's random draw; no seed is shared with the machine. -/
def finiteSeedPrefixLaw (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (i : L) :
    (k : ℕ) → k ≤ T → Distribution (K × (History A O k × S))
  | 0, _ => finiteSeedInitial M ν i
  | k+1, hk => bind (finiteSeedPrefixLaw M ν policies i k (Nat.le_of_succ_le hk))
      (finiteSeedAdvance M policies ⟨k,Nat.lt_of_succ_le hk⟩)

def finiteSeedTranscriptLaw (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (i : L) : Distribution (History A O T) :=
  map (fun zhs => zhs.2.1) (finiteSeedPrefixLaw M ν policies i T le_rfl)

/-- This is a theorem about the actual joint recursion, rather than an
    assumed mixture representation of the transcript law. -/
theorem finite_seed_prefix_mixture (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (i : L) (k : ℕ) (hk : k ≤ T) :
    finiteSeedPrefixLaw M ν policies i k hk =
      bind ν (fun z => map (fun hs => (z,hs)) (prefixLaw M (policies z) i k hk)) := by
  induction k with
  | zero =>
      simp only [finiteSeedPrefixLaw,finiteSeedInitial,prefixLaw,initialLaw,
        DegreeSix.Causal.map_composition]
      rfl
  | succ k ih =>
      rw [finiteSeedPrefixLaw,ih,DegreeSix.Causal.bind_assoc]
      apply DegreeSix.Causal.bind_congr
      intro z
      simp only [DegreeSix.Causal.bind_map,finiteSeedAdvance,prefixLaw_succ,
        DegreeSix.Causal.map_bind]

/-- The seed marginal remains its initial law, for every prefix and label. -/
theorem finite_seed_marginal (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (i : L) (k : ℕ) (hk : k ≤ T) :
    map Prod.fst (finiteSeedPrefixLaw M ν policies i k hk) = ν := by
  rw [finite_seed_prefix_mixture,DegreeSix.Causal.map_bind]
  simp only [DegreeSix.Causal.map_composition]
  have h : ∀ z : K, map (Prod.fst ∘ fun hs : History A O k × S => (z,hs))
      (prefixLaw M (policies z) i k hk) = pure z := by
    intro z
    exact DegreeSix.Causal.bind_constant (prefixLaw M (policies z) i k hk) (pure z)
  simp_rw [h]
  exact DegreeSix.Causal.bind_pure ν

/-- Observable transcripts forget the private tester seed, not the
    machine's history or any of its charged persistent state. -/
theorem finite_seed_transcript_mixture (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (i : L) :
    finiteSeedTranscriptLaw M ν policies i = bind ν (fun z => transcriptLaw M (policies z) i) := by
  rw [finiteSeedTranscriptLaw,finite_seed_prefix_mixture,DegreeSix.Causal.map_bind]
  apply DegreeSix.Causal.bind_congr
  intro z
  rw [DegreeSix.Causal.map_composition]
  rfl

variable [Fintype L]

/-- One preparation law, independent of the tester's initial seed. -/
def finiteSeedPreparationLaw (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (ρ : Distribution L) : Distribution (History A O T) :=
  bind ρ (finiteSeedTranscriptLaw M ν policies)

theorem finite_seed_preparation_mixture (M : Machine T L S A O) (ν : Distribution K)
    (policies : K → Policy T A O) (ρ : Distribution L) :
    finiteSeedPreparationLaw M ν policies ρ = bind ν (fun z => preparationLaw M (policies z) ρ) := by
  calc
    _ = bind ρ (fun i => bind ν (fun z => transcriptLaw M (policies z) i)) :=
      DegreeSix.Causal.bind_congr ρ (fun i => finite_seed_transcript_mixture M ν policies i)
    _ = _ := DegreeSix.Causal.bind_commute ρ ν (fun i z => transcriptLaw M (policies z) i)

/-- Every common behavioral bound survives an independent finite private
    persistent seed, without increasing the simulator's state budget. -/
theorem finite_seed_preparation_error_bound (M : Machine T L S A O)
    (response : L → A → O) (ν : Distribution K) (policies : K → Policy T A O)
    (ρ : Distribution L) {R : ℝ}
    (hR : ∀ π : Policy T A O,
      tv (preparationLaw M π ρ) (preparationLaw (idealMachine response) π ρ) ≤ R) :
    tv (finiteSeedPreparationLaw M ν policies ρ)
      (finiteSeedPreparationLaw (idealMachine response) ν policies ρ) ≤ R := by
  rw [finite_seed_preparation_mixture,finite_seed_preparation_mixture]
  exact DegreeSix.Causal.tv_common_mixture_bound ν _ _ (fun z => hR (policies z))

/-- A point seed realizes every behavioral policy in the seeded model. -/
theorem finite_seed_pure_preparation (M : Machine T L S A O) (z : K)
    (policies : K → Policy T A O) (ρ : Distribution L) :
    finiteSeedPreparationLaw M (pure z) policies ρ = preparationLaw M (policies z) ρ := by
  rw [finite_seed_preparation_mixture,DegreeSix.Causal.pure_bind]

end DegreeSix.GeneralCausal
