import DegreeSix.GeneralCausalConstantBound
import DegreeSix.CausalThreeRoundModel
import Mathlib.Data.List.OfFn
import Mathlib.Data.List.FinRange

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution pure bind map tv)

variable {T : ℕ} {L S A O : Type*}
variable [Fintype L] [Fintype S] [Fintype A] [Fintype O]

def constantDeterministicPolicy (a : A) : DeterministicPolicy T A O := fun _ _ => a

def constantHistory (a : A) (y : O) : (k : ℕ) → History A O k
  | 0 => emptyHistory
  | k+1 => Fin.snoc (constantHistory a y k) (a,y)

def constantTranscript (a : A) (y : O) : History A O T := constantHistory a y T

/-- Chronological time indices for a prefix. -/
def prefixTimes : (k : ℕ) → k ≤ T → List (Fin T)
  | 0, _ => []
  | k+1, hk => prefixTimes k (Nat.le_of_succ_le hk) ++ [⟨k,Nat.lt_of_succ_le hk⟩]

omit [Fintype L] [Fintype S] [Fintype A] [Fintype O] in
theorem prefix_times_ofFn (k : ℕ) (hk : k ≤ T) :
    prefixTimes k hk=List.ofFn (fun j : Fin k => (⟨j.val,Nat.lt_of_lt_of_le j.isLt hk⟩ : Fin T)) := by
  induction k with
  | zero => simp [prefixTimes]
  | succ k ih =>
      rw [prefixTimes,ih,List.ofFn_succ',List.concat_eq_append]
      rfl

omit [Fintype L] [Fintype S] [Fintype A] [Fintype O] in
theorem prefix_times_full : prefixTimes T (le_refl T)=List.finRange T := by
  rw [prefix_times_ofFn]
  exact List.ofFn_id T

/-- Forward propagation of the actual subprobability weights after
    requiring every displayed observation to be y. The initial weight
    can be arbitrary; no extra memory is introduced by this algebraic sum. -/
def constantForward (M : Machine T L S A O) (a : A) (y : O) :
    List (Fin T) → (S → ℝ) → S → ℝ
  | [], p => p
  | t :: ts, p => constantForward M a y ts
      (fun s' => ∑ s, p s * M.transition t s a (y,s'))

omit [Fintype L] [Fintype A] in
theorem constant_forward_append (M : Machine T L S A O) (a : A) (y : O)
    (xs ys : List (Fin T)) (p : S → ℝ) :
    constantForward M a y (xs++ys) p=
      constantForward M a y ys (constantForward M a y xs p) := by
  induction xs generalizing p with
  | nil => rfl
  | cons t ts ih => simpa only [List.cons_append,constantForward] using ih _

omit [Fintype L] [Fintype A] in
/-- The forward state sum is exactly the backward suffix probability.
    This equality does not discard or optimize any state path. -/
theorem constant_forward_total (M : Machine T L S A O) (a : A) (y : O)
    (ts : List (Fin T)) (p : S → ℝ) :
    (∑ s, constantForward M a y ts p s)=∑ s, p s * constantSuffix M a y ts s := by
  induction ts generalizing p with
  | nil => simp [constantForward,constantSuffix]
  | cons t ts ih =>
      rw [constantForward,ih]
      simp only [constantSuffix,Finset.sum_mul,Finset.mul_sum,mul_assoc]
      rw [Finset.sum_comm]

omit [Fintype L] in
theorem constant_advance_weight (M : Machine T L S A O) (a : A) (t : Fin T)
    (h k : History A O t.val) (s s' : S) (y : O) :
    advance M (deterministicPolicy (constantDeterministicPolicy a)) t (h,s)
      (Fin.snoc k (a,y),s') = if h=k then M.transition t s a (y,s') else 0 := by
  by_cases hh : h=k <;>
    simp [advance,deterministicPolicy,constantDeterministicPolicy,DegreeSix.Causal.bind,
      DegreeSix.Causal.pure,Fintype.sum_prod_type_right,Fin.snoc_inj,hh,ite_and,eq_comm]

omit [Fintype L] in
/-- A prescribed last observable pair selects precisely its previous
    prefix and sums the private predecessor state. -/
theorem bind_constant_advance_weight (M : Machine T L S A O) (a : A) (t : Fin T)
    (d : Distribution (History A O t.val × S)) (h : History A O t.val)
    (y : O) (s' : S) :
    bind d (advance M (deterministicPolicy (constantDeterministicPolicy a)) t)
      (Fin.snoc h (a,y),s') = ∑ s, d (h,s) * M.transition t s a (y,s') := by
  simp [DegreeSix.Causal.bind,Fintype.sum_prod_type_right,constant_advance_weight]

omit [Fintype L] in
/-- The constant observable prefix coefficient in the original operational
    law equals the chronological forward sum of transition weights. -/
theorem constant_prefix_weight (M : Machine T L S A O) (a : A) (i : L) (y : O)
    (k : ℕ) (hk : k ≤ T) (s : S) :
    prefixLaw M (deterministicPolicy (constantDeterministicPolicy a)) i k hk
      (constantHistory a y k,s)=constantForward M a y (prefixTimes k hk) (M.encode i) s := by
  induction k generalizing s with
  | zero =>
      simp [prefixLaw,initialLaw,constantHistory,prefixTimes,constantForward,
        DegreeSix.Causal.map,DegreeSix.Causal.bind,DegreeSix.Causal.pure]
  | succ k ih =>
      rw [prefixLaw_succ]
      change bind _ _ (Fin.snoc (α := fun _ : Fin (k+1) => A × O)
        (constantHistory a y k) (a,y),s)=_
      rw [bind_constant_advance_weight M a ⟨k,Nat.lt_of_succ_le hk⟩ _
        (constantHistory a y k) y s]
      simp_rw [ih]
      rw [prefixTimes,constant_forward_append]
      rfl

omit [Fintype L] in
theorem transcript_law_weight (M : Machine T L S A O) (π : Policy T A O)
    (i : L) (h : History A O T) :
    transcriptLaw M π i h=∑ s, prefixLaw M π i T le_rfl (h,s) := by
  simp [transcriptLaw,DegreeSix.Causal.map,DegreeSix.Causal.bind,
    DegreeSix.Causal.pure,Fintype.sum_prod_type_right]

omit [Fintype L] in
/-- The success objective used in the calendar bound is the actual
    constant-transcript probability of the fixed causal machine. -/
theorem constant_transcript_probability (M : Machine T L S A O) (a : A)
    (i : L) (y : O) :
    transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i
      (constantTranscript a y)=constantSuccessProbability M a i y := by
  rw [transcript_law_weight]
  simp only [constantTranscript,constant_prefix_weight]
  rw [constant_forward_total,prefix_times_full]
  rfl

/-- Forget only the horizon parameter at T=3; kernels and memory remain
    exactly those of the pre-existing three-round causal model. -/
def toThreeRound (M : Machine 3 L S A O) : DegreeSix.Causal.Machine L S A O :=
  ⟨M.encode,M.transition⟩

omit [Fintype L] in
theorem three_round_transcript_law (M : Machine 3 L S A O) (π : Policy 3 A O) (i : L) :
    transcriptLaw M π i=DegreeSix.Causal.transcriptLaw (toThreeRound M) π i := rfl

theorem three_round_preparation_law (M : Machine 3 L S A O) (π : Policy 3 A O)
    (ρ : Distribution L) :
    preparationLaw M π ρ=DegreeSix.Causal.preparationLaw (toThreeRound M) π ρ := rfl

end DegreeSix.GeneralCausal
