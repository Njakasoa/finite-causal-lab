import DegreeSix.GeneralCausalFiniteSeed

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.Causal (Distribution pure tv)

variable {T : ℕ} {L S A : Type*}
variable [Fintype L] [Fintype S] [Fintype A]

/-- All canonical finite initial seed sizes are included. The seed is
    retained unchanged and each conditional policy may use fresh behavioral
    randomization. A representation of updated private memory or arbitrary
    measurable seeds is a separate obligation, not assumed here. -/
abbrev FiniteSeedCase (T : ℕ) (L A : Type*) [Fintype L] [Fintype A] :=
  Σ k : ℕ, Distribution (Fin k) × (Fin k → Policy T A L) × Distribution L

def finiteSeedError (response : L → A → L) (M : Machine T L S A L)
    {K : Type*} [Fintype K] (ν : Distribution K) (policies : K → Policy T A L)
    (ρ : Distribution L) : ℝ :=
  tv (finiteSeedPreparationLaw M ν policies ρ)
    (finiteSeedPreparationLaw (idealMachine response) ν policies ρ)

/-- A genuine supremum over all finite seed sizes, distributions,
    conditional adaptive policies, and preparation laws, after fixing M. -/
def finiteSeedWorstCaseError (response : L → A → L) (M : Machine T L S A L) : ℝ :=
  sSup (Set.range (fun c : FiniteSeedCase T L A =>
    finiteSeedError response M c.2.1 c.2.2.1 c.2.2.2))

def finiteSeedMinimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (finiteSeedWorstCaseError (T := T) (S := S) response))

/-- No cardinal bound on the private tester seed enters this estimate. -/
theorem finite_seed_error_le_worst {K : Type*} [Fintype K]
    (response : L → A → L) (M : Machine T L S A L)
    (ν : Distribution K) (policies : K → Policy T A L) (ρ : Distribution L) :
    finiteSeedError response M ν policies ρ ≤ worstCaseError response M := by
  exact finite_seed_preparation_error_bound M response ν policies ρ
    (fun π => preparation_error_le_worst response M π ρ)

theorem finite_seed_error_pure {K : Type*} [Fintype K]
    (response : L → A → L) (M : Machine T L S A L)
    (z : K) (policies : K → Policy T A L) (ρ : Distribution L) :
    finiteSeedError response M (pure z) policies ρ = preparationError response M (policies z) ρ := by
  unfold finiteSeedError preparationError
  rw [finite_seed_pure_preparation,finite_seed_pure_preparation]

/-- The equality holds for every fixed machine, not only an optimizer.
    Seed independence is enforced by the initial product law above. -/
theorem finite_seed_worst_case_eq_point (response : L → A → L)
    (M : Machine T L S A L) (a₀ : A) (i₀ : L) :
    finiteSeedWorstCaseError response M = worstCaseError response M := by
  let π₀ : Policy T A L := deterministicPolicy (constantDeterministicPolicy a₀)
  let z : Fin 1 := ⟨0,by omega⟩
  let c₀ : FiniteSeedCase T L A := ⟨1,pure z,(fun _ => π₀),pure i₀⟩
  have hb : BddAbove (Set.range (fun c : FiniteSeedCase T L A =>
      finiteSeedError response M c.2.1 c.2.2.1 c.2.2.2)) := by
    refine ⟨1, ?_⟩
    rintro x ⟨c,rfl⟩
    exact DegreeSix.Causal.tv_le_one _ _
  apply le_antisymm
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self c₀⟩
    · rintro x ⟨c,rfl⟩
      exact finite_seed_error_le_worst response M _ _ _
  · apply csSup_le
    · exact ⟨_,Set.mem_range_self (i₀,π₀)⟩
    · rintro x ⟨⟨i,π⟩,rfl⟩
      let c : FiniteSeedCase T L A := ⟨1,pure z,(fun _ => π),pure i⟩
      have hc : finiteSeedError response M c.2.1 c.2.2.1 c.2.2.2 =
          error response M π i := by
        change finiteSeedError response M (pure z) (fun _ => π) (pure i) = _
        rw [finite_seed_error_pure,pure_preparation_error]
      change error response M π i ≤ finiteSeedWorstCaseError response M
      rw [← hc]
      exact le_csSup hb (Set.mem_range_self c)

theorem finite_seed_worst_case_eq_preparation (response : L → A → L)
    (M : Machine T L S A L) (a₀ : A) (i₀ : L) :
    finiteSeedWorstCaseError response M = preparationWorstCaseError response M := by
  rw [finite_seed_worst_case_eq_point response M a₀ i₀,
    preparation_worst_case_eq_point response M a₀ i₀]

theorem finite_seed_minimax_eq_point (response : L → A → L) (a₀ : A) (i₀ : L) :
    finiteSeedMinimaxError (T := T) (S := S) response =
      minimaxError (T := T) (S := S) response := by
  unfold finiteSeedMinimaxError minimaxError
  congr 1
  exact congrArg Set.range (funext (fun M => finite_seed_worst_case_eq_point response M a₀ i₀))

theorem finite_seed_minimax_spectral_formula {m q r : ℕ} [Nonempty L]
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    finiteSeedMinimaxError (T := T) (S := Fin m) response =
      1 - 1 / (DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  rw [finite_seed_minimax_eq_point response a₀ (Classical.choice inferInstance)]
  exact minimax_spectral_formula hm hT hcard response a₀ hzero

theorem finite_seed_minimax_attained {m q r : ℕ} [Nonempty L]
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L = m*q+r)
    (response : L → A → L) (a₀ : A) (hzero : ∀ i, response i a₀ = i) :
    ∃ M : Machine T L (Fin m) A L,
      finiteSeedWorstCaseError response M = finiteSeedMinimaxError (T := T) (S := Fin m) response := by
  obtain ⟨M,he⟩ := minimax_attained hm hT hcard response a₀ hzero
  refine ⟨M, ?_⟩
  rw [finite_seed_worst_case_eq_point response M a₀ (Classical.choice inferInstance),
    finite_seed_minimax_eq_point response a₀ (Classical.choice inferInstance)]
  exact he

end DegreeSix.GeneralCausal
