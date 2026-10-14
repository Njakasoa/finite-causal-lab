import DegreeSix.GeneralCausalPreparationMinimax
import DegreeSix.FiniteDistributionCalculus
import Mathlib.Data.Fin.Embedding
import Mathlib.Data.Fintype.EquivFin

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution)

variable {T : ℕ} {L S R A O : Type*}
variable [Fintype S] [Fintype R] [Fintype O]

/-- A normalized finite encoder law cannot have an empty state space. -/
theorem distribution_state_nonempty {B : Type*} [Fintype B] (d : Distribution B) :
    Nonempty B := by
  by_contra hn
  have : IsEmpty B := not_nonempty_iff.mp hn
  have hd := d.normalized
  simp at hd

theorem machine_state_nonempty (M : Machine T L S A O) (i₀ : L) : Nonempty S :=
  distribution_state_nonempty (M.encode i₀)

/-- Transport to a larger persistent state type. The retraction is used
    only to define valid kernels also at unused target states. The law
    identities below require it to be a left inverse of the injection. -/
def stateEmbedding (M : Machine T L S A O) (e : S → R) (r : R → S) :
    Machine T L R A O where
  encode i := DegreeSix.Causal.map e (M.encode i)
  transition t z a := DegreeSix.Causal.map (fun ys => (ys.1,e ys.2))
    (M.transition t (r z) a)

/-- Canonical finite injection; its target need not have any extra memory. -/
def finStateEmbedding {m : ℕ} (hcard : Fintype.card S ≤ m) : S ↪ Fin m :=
  (Fintype.equivFin S).toEmbedding.trans (Fin.castLEEmb hcard)

/-- One padded machine is fixed before every preparation and every policy.
    Non-vacuity is derived from one encoder input, rather than assumed for
    an empty-budget competitor. -/
def padMachine {m : ℕ} (M : Machine T L S A O) (i₀ : L)
    (hcard : Fintype.card S ≤ m) : Machine T L (Fin m) A O := by
  letI : Nonempty S := machine_state_nonempty M i₀
  exact stateEmbedding M (finStateEmbedding hcard) (Function.invFun (finStateEmbedding hcard))

variable [Fintype A]

theorem state_embedding_initial (M : Machine T L S A O) (e : S → R) (r : R → S)
    (i : L) :
    initialLaw (stateEmbedding M e r) i=
      DegreeSix.Causal.map (fun hs => (hs.1,e hs.2)) (initialLaw M i) := by
  simp only [initialLaw,stateEmbedding,DegreeSix.Causal.map_composition]
  rfl

theorem state_embedding_advance (M : Machine T L S A O) (e : S → R) (r : R → S)
    (hr : Function.LeftInverse r e) (π : Policy T A O) (t : Fin T)
    (h : History A O t.val) (s : S) :
    advance (stateEmbedding M e r) π t (h,e s)=
      DegreeSix.Causal.map (fun hs => (hs.1,e hs.2)) (advance M π t (h,s)) := by
  simp only [advance,stateEmbedding,hr s,DegreeSix.Causal.bind_map,
    DegreeSix.Causal.map_bind,DegreeSix.Causal.map_pure]

/-- Equality of actual joint prefix laws. The observable history and
    private state are transported together, without any exterior seed. -/
theorem state_embedding_prefix (M : Machine T L S A O) (e : S → R) (r : R → S)
    (hr : Function.LeftInverse r e) (π : Policy T A O) (i : L)
    (k : ℕ) (hk : k ≤ T) :
    prefixLaw (stateEmbedding M e r) π i k hk=
      DegreeSix.Causal.map (fun hs => (hs.1,e hs.2)) (prefixLaw M π i k hk) := by
  induction k with
  | zero => exact state_embedding_initial M e r i
  | succ k ih =>
      rw [prefixLaw_succ,ih,DegreeSix.Causal.bind_map,prefixLaw_succ,DegreeSix.Causal.map_bind]
      apply DegreeSix.Causal.bind_congr
      intro hs
      exact state_embedding_advance M e r hr π ⟨k,Nat.lt_of_succ_le hk⟩ hs.1 hs.2

theorem state_embedding_transcript (M : Machine T L S A O) (e : S → R) (r : R → S)
    (hr : Function.LeftInverse r e) (π : Policy T A O) (i : L) :
    transcriptLaw (stateEmbedding M e r) π i=transcriptLaw M π i := by
  rw [transcriptLaw,state_embedding_prefix M e r hr,DegreeSix.Causal.map_composition]
  rfl

variable [Fintype L]

/-- A preparation mixture also preserves the full joint observable/private
    prefix law under the same fixed state injection. -/
theorem state_embedding_preparation_prefix (M : Machine T L S A O)
    (e : S → R) (r : R → S) (hr : Function.LeftInverse r e)
    (π : Policy T A O) (ρ : Distribution L) (k : ℕ) (hk : k ≤ T) :
    DegreeSix.Causal.bind ρ (fun i => prefixLaw (stateEmbedding M e r) π i k hk)=
      DegreeSix.Causal.map (fun hs => (hs.1,e hs.2))
        (DegreeSix.Causal.bind ρ (fun i => prefixLaw M π i k hk)) := by
  rw [DegreeSix.Causal.map_bind]
  apply DegreeSix.Causal.bind_congr
  intro i
  exact state_embedding_prefix M e r hr π i k hk

theorem state_embedding_preparation (M : Machine T L S A O) (e : S → R) (r : R → S)
    (hr : Function.LeftInverse r e) (π : Policy T A O) (ρ : Distribution L) :
    preparationLaw (stateEmbedding M e r) π ρ=preparationLaw M π ρ := by
  unfold preparationLaw
  exact congrArg (DegreeSix.Causal.bind ρ) (funext (state_embedding_transcript M e r hr π))

omit [Fintype O] in
theorem state_embedding_error (response : L → A → L) (M : Machine T L S A L)
    (e : S → R) (r : R → S) (hr : Function.LeftInverse r e)
    (π : Policy T A L) (i : L) :
    error response (stateEmbedding M e r) π i=error response M π i := by
  rw [error,state_embedding_transcript M e r hr]
  rfl

omit [Fintype O] in
theorem state_embedding_worst_case (response : L → A → L) (M : Machine T L S A L)
    (e : S → R) (r : R → S) (hr : Function.LeftInverse r e) :
    worstCaseError response (stateEmbedding M e r)=worstCaseError response M := by
  unfold worstCaseError
  congr 1
  exact congrArg Set.range (funext (fun ip => state_embedding_error response M e r hr ip.2 ip.1))

omit [Fintype O] in
theorem state_embedding_preparation_error (response : L → A → L) (M : Machine T L S A L)
    (e : S → R) (r : R → S) (hr : Function.LeftInverse r e)
    (π : Policy T A L) (ρ : Distribution L) :
    preparationError response (stateEmbedding M e r) π ρ=preparationError response M π ρ := by
  rw [preparationError,state_embedding_preparation M e r hr]
  rfl

omit [Fintype O] in
theorem state_embedding_preparation_worst_case (response : L → A → L) (M : Machine T L S A L)
    (e : S → R) (r : R → S) (hr : Function.LeftInverse r e) :
    preparationWorstCaseError response (stateEmbedding M e r)=preparationWorstCaseError response M := by
  unfold preparationWorstCaseError
  congr 1
  exact congrArg Set.range (funext (fun rp => state_embedding_preparation_error response M e r hr rp.2 rp.1))

omit [Fintype L] in
theorem pad_machine_prefix {m : ℕ} (M : Machine T L S A O) (i₀ : L)
    (hcard : Fintype.card S ≤ m) (π : Policy T A O) (i : L)
    (k : ℕ) (hk : k ≤ T) :
    prefixLaw (padMachine M i₀ hcard) π i k hk=
      DegreeSix.Causal.map (fun hs => (hs.1,finStateEmbedding hcard hs.2))
        (prefixLaw M π i k hk) := by
  have : Nonempty S := machine_state_nonempty M i₀
  exact state_embedding_prefix M _ _
    (Function.leftInverse_invFun (finStateEmbedding hcard).injective) π i k hk

/-- The same padded encoder and kernels work before every preparation
    and behavioral policy, including the full private-state prefix law. -/
theorem pad_machine_preparation_prefix {m : ℕ} (M : Machine T L S A O) (i₀ : L)
    (hcard : Fintype.card S ≤ m) (π : Policy T A O) (ρ : Distribution L)
    (k : ℕ) (hk : k ≤ T) :
    DegreeSix.Causal.bind ρ (fun i => prefixLaw (padMachine M i₀ hcard) π i k hk)=
      DegreeSix.Causal.map (fun hs => (hs.1,finStateEmbedding hcard hs.2))
        (DegreeSix.Causal.bind ρ (fun i => prefixLaw M π i k hk)) := by
  rw [DegreeSix.Causal.map_bind]
  apply DegreeSix.Causal.bind_congr
  intro i
  exact pad_machine_prefix M i₀ hcard π i k hk

omit [Fintype L] in
theorem pad_machine_transcript {m : ℕ} (M : Machine T L S A O) (i₀ : L)
    (hcard : Fintype.card S ≤ m) (π : Policy T A O) (i : L) :
    transcriptLaw (padMachine M i₀ hcard) π i=transcriptLaw M π i := by
  have : Nonempty S := machine_state_nonempty M i₀
  exact state_embedding_transcript M _ _
    (Function.leftInverse_invFun (finStateEmbedding hcard).injective) π i

theorem pad_machine_preparation {m : ℕ} (M : Machine T L S A O) (i₀ : L)
    (hcard : Fintype.card S ≤ m) (π : Policy T A O) (ρ : Distribution L) :
    preparationLaw (padMachine M i₀ hcard) π ρ=preparationLaw M π ρ := by
  unfold preparationLaw
  exact congrArg (DegreeSix.Causal.bind ρ) (funext (pad_machine_transcript M i₀ hcard π))

/-- A single finite padded machine is constructed before quantifying over
    every label, every preparation, every policy and every prefix length. -/
theorem exists_pad_machine_all_laws {m : ℕ} (M : Machine T L S A O) (i₀ : L)
    (hcard : Fintype.card S ≤ m) :
    ∃ N : Machine T L (Fin m) A O,
      (∀ (π : Policy T A O) (i : L) (k : ℕ) (hk : k ≤ T),
        prefixLaw N π i k hk=
          DegreeSix.Causal.map (fun hs => (hs.1,finStateEmbedding hcard hs.2))
            (prefixLaw M π i k hk)) ∧
      (∀ (π : Policy T A O) (i : L), transcriptLaw N π i=transcriptLaw M π i) ∧
      (∀ (π : Policy T A O) (ρ : Distribution L),
        preparationLaw N π ρ=preparationLaw M π ρ) := by
  refine ⟨padMachine M i₀ hcard,?_,?_,?_⟩
  · exact pad_machine_prefix M i₀ hcard
  · exact pad_machine_transcript M i₀ hcard
  · exact pad_machine_preparation M i₀ hcard

omit [Fintype O] in
theorem pad_machine_worst_case {m : ℕ} (response : L → A → L)
    (M : Machine T L S A L) (i₀ : L) (hcard : Fintype.card S ≤ m) :
    worstCaseError response (padMachine M i₀ hcard)=worstCaseError response M := by
  have : Nonempty S := machine_state_nonempty M i₀
  exact state_embedding_worst_case response M _ _
    (Function.leftInverse_invFun (finStateEmbedding hcard).injective)

omit [Fintype O] in
theorem pad_machine_preparation_worst_case {m : ℕ} (response : L → A → L)
    (M : Machine T L S A L) (i₀ : L) (hcard : Fintype.card S ≤ m) :
    preparationWorstCaseError response (padMachine M i₀ hcard)=preparationWorstCaseError response M := by
  have : Nonempty S := machine_state_nonempty M i₀
  exact state_embedding_preparation_worst_case response M _ _
    (Function.leftInverse_invFun (finStateEmbedding hcard).injective)

end DegreeSix.GeneralCausal
