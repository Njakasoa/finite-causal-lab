import DegreeSix.CausalD6OperationalMinimax

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open MeasureTheory

/-- A single choice for each q, made before every preparation, policy,
    seed space and program. This is an existence choice, not an algorithm. -/
def d6OptimalMachine (q : ℕ) : D6Machine q := Classical.choose (d6_minimax_attained q)

theorem d6_optimal_machine_worst (q : ℕ) :
    d6WorstCaseError q (d6OptimalMachine q)=d6MinimaxError q :=
  Classical.choose_spec (d6_minimax_attained q)

theorem d6_optimal_machine_behavioral_bound (q : ℕ) (π : D6Policy q) (i : D6Label q) :
    d6Error q (d6OptimalMachine q) π i ≤ d6MinimaxError q := by
  rw [← d6_optimal_machine_worst]
  exact d6_error_le_worst_case q _ π i

theorem d6_optimal_machine_preparation_bound (q : ℕ) (π : D6Policy q)
    (ρ : Distribution (D6Label q)) :
    tv (preparationLaw (d6OptimalMachine q) π ρ)
      (preparationLaw (idealMachine (d6Response q)) π ρ) ≤ d6MinimaxError q := by
  rw [← d6_optimal_machine_worst]
  exact d6_preparation_error_le_worst q _ π ρ

theorem d6_optimal_machine_finite_seed_bound {Ξ : Type*} [Fintype Ξ]
    (q : ℕ) (i : D6Label q) (ρ : Distribution Ξ) (d : Ξ → D6DeterministicPolicy q) :
    tv (seededTranscriptLaw (d6OptimalMachine q) ρ d i)
      (seededTranscriptLaw (idealMachine (d6Response q)) ρ d i) ≤ d6MinimaxError q := by
  rw [← d6_optimal_machine_worst]
  exact d6_finite_seeded_error_le_worst q _ i ρ d

/-- The seed is private to the tester and independent of the machine;
    the probability space may be infinite. All table fibers are explicit
    measurable-set hypotheses, as required by the projected law. -/
theorem d6_optimal_machine_measurable_seed_bound {Ξ : Type*} [MeasurableSpace Ξ]
    (q : ℕ) (i : D6Label q) (μ : Measure Ξ) [IsProbabilityMeasure μ]
    (d : Ξ → D6DeterministicPolicy q) (hd : ∀ e, MeasurableSet (d ⁻¹' {e})) :
    tv (measurableSeededTranscriptLaw (d6OptimalMachine q) μ d hd i)
      (measurableSeededTranscriptLaw (idealMachine (d6Response q)) μ d hd i) ≤ d6MinimaxError q := by
  rw [← d6_optimal_machine_worst]
  exact d6_measurable_seeded_error_le_worst q _ i μ d hd

theorem d6_optimal_machine_finite_seed_preparation_bound {Ξ : Type*} [Fintype Ξ]
    (q : ℕ) (ρ : Distribution (D6Label q)) (η : Distribution Ξ)
    (d : Ξ → D6DeterministicPolicy q) :
    tv (bind ρ (fun i => seededTranscriptLaw (d6OptimalMachine q) η d i))
      (bind ρ (fun i => seededTranscriptLaw (idealMachine (d6Response q)) η d i)) ≤ d6MinimaxError q :=
  tv_common_mixture_bound ρ _ _ (fun i => d6_optimal_machine_finite_seed_bound q i η d)

theorem d6_optimal_machine_measurable_seed_preparation_bound {Ξ : Type*} [MeasurableSpace Ξ]
    (q : ℕ) (ρ : Distribution (D6Label q)) (μ : Measure Ξ) [IsProbabilityMeasure μ]
    (d : Ξ → D6DeterministicPolicy q) (hd : ∀ e, MeasurableSet (d ⁻¹' {e})) :
    tv (bind ρ (fun i => measurableSeededTranscriptLaw (d6OptimalMachine q) μ d hd i))
      (bind ρ (fun i => measurableSeededTranscriptLaw (idealMachine (d6Response q)) μ d hd i)) ≤
        d6MinimaxError q :=
  tv_common_mixture_bound ρ _ _ (fun i => d6_optimal_machine_measurable_seed_bound q i μ d hd)

end DegreeSix.Causal
