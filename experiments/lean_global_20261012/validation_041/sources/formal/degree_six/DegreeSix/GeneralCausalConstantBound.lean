import DegreeSix.GeneralCausalModel
import Mathlib.Algebra.BigOperators.Fin

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution)

variable {T : ℕ} {L S A O : Type*} [Fintype S] [Fintype O]

/-- The observation marginal at a fixed action; no history or preparation
    is passed to the transition kernel. -/
def emissionLaw (M : Machine T L S A O) (a : A) (t : Fin T) (s : S) :
    Distribution O := DegreeSix.Causal.map Prod.fst (M.transition t s a)

theorem emission_law_weight (M : Machine T L S A O) (a : A) (t : Fin T)
    (s : S) (y : O) :
    emissionLaw M a t s y = ∑ s', M.transition t s a (y, s') := by
  simp [emissionLaw, DegreeSix.Causal.map, DegreeSix.Causal.bind,
    DegreeSix.Causal.pure, Fintype.sum_prod_type_right]

/-- Exact finite suffix probability for the indicated ordered sequence of
    rounds, with constant action and observation. -/
def constantSuffix (M : Machine T L S A O) (a : A) (y : O) :
    List (Fin T) → S → ℝ
  | [], _ => 1
  | t :: ts, s => ∑ s', M.transition t s a (y, s') * constantSuffix M a y ts s'

/-- The encoder is used once, before the chronologically ordered rounds. -/
def constantSuccessProbability (M : Machine T L S A O) (a : A) (i : L) (y : O) : ℝ :=
  ∑ s, M.encode i s * constantSuffix M a y (List.finRange T) s

theorem constant_suffix_nonnegative (M : Machine T L S A O) (a : A) (y : O)
    (ts : List (Fin T)) (s : S) : 0 ≤ constantSuffix M a y ts s := by
  induction ts generalizing s with
  | nil => simp [constantSuffix]
  | cons t ts ih =>
      exact Finset.sum_nonneg (fun s' _ =>
        mul_nonneg ((M.transition t s a).nonnegative _) (ih s'))

theorem constant_success_nonnegative (M : Machine T L S A O) (a : A) (i : L) (y : O) :
    0 ≤ constantSuccessProbability M a i y :=
  Finset.sum_nonneg (fun s _ => mul_nonneg ((M.encode i).nonnegative s)
    (constant_suffix_nonnegative M a y _ s))

/-- A separate upper bound for every emission round bounds the entire
    suffix, even when the maximizing states cannot form one original path. -/
theorem constant_suffix_le_product (M : Machine T L S A O) (a : A) (y : O)
    (B : Fin T → ℝ) (hB : ∀ t, 0 ≤ B t)
    (hbound : ∀ t s, emissionLaw M a t s y ≤ B t)
    (ts : List (Fin T)) (s : S) :
    constantSuffix M a y ts s ≤ (ts.map B).prod := by
  induction ts generalizing s with
  | nil => simp [constantSuffix]
  | cons t ts ih =>
      have hp : 0 ≤ (ts.map B).prod := by
        apply List.prod_nonneg
        intro b hb
        obtain ⟨u, _, rfl⟩ := List.mem_map.mp hb
        exact hB u
      calc
        constantSuffix M a y (t :: ts) s ≤
            ∑ s', M.transition t s a (y, s') * (ts.map B).prod :=
          Finset.sum_le_sum (fun s' _ => mul_le_mul_of_nonneg_left (ih s')
            ((M.transition t s a).nonnegative _))
        _ = emissionLaw M a t s y * (ts.map B).prod := by
          rw [← Finset.sum_mul, emission_law_weight]
        _ ≤ B t * (ts.map B).prod := mul_le_mul_of_nonneg_right (hbound t s) hp
        _ = ((t :: ts).map B).prod := by simp

theorem constant_success_le_product (M : Machine T L S A O) (a : A) (i : L) (y : O)
    (B : Fin T → ℝ) (hB : ∀ t, 0 ≤ B t)
    (hbound : ∀ t s, emissionLaw M a t s y ≤ B t) :
    constantSuccessProbability M a i y ≤ ∏ t, B t := by
  have hp : ((List.finRange T).map B).prod = ∏ t, B t := by
    rw [← List.ofFn_eq_map, List.prod_ofFn]
  unfold constantSuccessProbability
  calc
    _ ≤ ∑ s, M.encode i s * ((List.finRange T).map B).prod :=
      Finset.sum_le_sum (fun s _ => mul_le_mul_of_nonneg_left
        (constant_suffix_le_product M a y B hB hbound _ s) ((M.encode i).nonnegative s))
    _ = _ := by rw [← Finset.sum_mul, (M.encode i).normalized, one_mul, hp]

variable [Nonempty S]

theorem emission_max_exists (M : Machine T L S A O) (a : A) (t : Fin T) (y : O) :
    ∃ s : S, ∀ s', emissionLaw M a t s' y ≤ emissionLaw M a t s y := by
  obtain ⟨s, _, hs⟩ := Finset.exists_max_image Finset.univ
    (fun s : S => emissionLaw M a t s y)
    ⟨Classical.choice inferInstance, Finset.mem_univ _⟩
  exact ⟨s, fun s' => hs s' (Finset.mem_univ _)⟩

def bestEmissionState (M : Machine T L S A O) (a : A) (t : Fin T) (y : O) : S :=
  Classical.choose (emission_max_exists M a t y)

theorem emission_le_best (M : Machine T L S A O) (a : A) (t : Fin T) (s : S) (y : O) :
    emissionLaw M a t s y ≤ emissionLaw M a t (bestEmissionState M a t y) y :=
  Classical.choose_spec (emission_max_exists M a t y) s

def bestEmission (M : Machine T L S A O) (a : A) (t : Fin T) (y : O) : ℝ :=
  emissionLaw M a t (bestEmissionState M a t y) y

theorem best_emission_bounds (M : Machine T L S A O) (a : A) (t : Fin T) (y : O) :
    0 ≤ bestEmission M a t y ∧ bestEmission M a t y ≤ 1 :=
  ⟨(emissionLaw M a t _).nonnegative y,
    DegreeSix.Causal.distribution_weight_le_one _ y⟩

/-- The same per-round calendar choices dominate all point preparations
    under this fixed constant action. No adaptive-policy dominance is asserted. -/
theorem constant_probability_le_emission_product (M : Machine T L S A O)
    (a : A) (i : L) (y : O) :
    constantSuccessProbability M a i y ≤ ∏ t, bestEmission M a t y :=
  constant_success_le_product M a i y (fun t => bestEmission M a t y)
    (fun t => (best_emission_bounds M a t y).1) (fun t s => emission_le_best M a t s y)

end DegreeSix.GeneralCausal
