import DegreeSix.GeneralCausalMeasurableTester
import DegreeSix.GeneralCausalTableProduct
import DegreeSix.GeneralCausalPreparationMinimax
import DegreeSix.FiniteDistributionMeasure

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open MeasureTheory
open DegreeSix.Causal (Distribution tv)
open DegreeSix.CausalMeasure (distributionMeasure)
universe u v

/-- Every probability space with seed type in Type u is in this domain:
    the seed type, its measurable space and probability measure are data.
    A case contains one preparation independent of that seed, and only
    measurable contingent decisions, with no simulator or label argument.
    Updated private memory is not represented by this structure. -/
structure MeasurableSeedCase (T : ℕ) (L A : Type u)
    [Fintype L] [MeasurableSpace A] where
  Seed : Type u
  seedSpace : MeasurableSpace Seed
  seedMeasure : @Measure Seed seedSpace
  probability : @IsProbabilityMeasure Seed seedSpace seedMeasure
  tester : @MeasurableTester T Seed A L seedSpace _
  preparation : Distribution L

variable {T : ℕ} {L A : Type u} {S : Type v}
variable [Fintype L] [Fintype S] [Fintype A]
variable [MeasurableSpace A] [MeasurableSingletonClass A]

/-- The hidden-seed error is the TV distance between the integrated true
    laws of the same independently seeded tester in the two machines. -/
def measurableSeedError {Ω : Type*} [MeasurableSpace Ω]
    (response : L → A → L) (M : Machine T L S A L)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A L)
    (ρ : Distribution L) : ℝ :=
  tv (measurableSeedPreparationLaw M μ τ ρ)
    (measurableSeedPreparationLaw (idealMachine response) μ τ ρ)

def measurableSeedCaseError (response : L → A → L) (M : Machine T L S A L)
    (c : MeasurableSeedCase T L A) : ℝ := by
  letI := c.seedSpace
  letI := c.probability
  exact measurableSeedError response M c.seedMeasure c.tester c.preparation

/-- A genuine supremum over all seed types in Type u, all their
    measurable spaces and probability measures, all measurable contingent
    decisions and all preparations, after fixing the common machine. -/
def measurableSeedWorstCaseError (response : L → A → L)
    (M : Machine T L S A L) : ℝ :=
  sSup (Set.range (measurableSeedCaseError response M))

/-- The simulator is selected before the probability seed and preparation.
    This is an actual infimum over all machines with state type S. -/
def measurableSeedMinimaxError (response : L → A → L) : ℝ :=
  sInf (Set.range (measurableSeedWorstCaseError (T := T) (S := S) response))

/-- The identity contingent decision is measurable on the finite table
    space with the product measurable structure inherited from A. -/
def tableIdentityTester : MeasurableTester T (DeterministicPolicy T A L) A L where
  decision := id
  coordinate_measurable t h := (measurable_pi_apply h).comp (measurable_pi_apply t)

theorem measurable_seed_table_identity_preparation (M : Machine T L S A L)
    (ν : Distribution (DeterministicPolicy T A L)) (ρ : Distribution L) :
    measurableSeedPreparationLaw M (distributionMeasure ν) tableIdentityTester ρ=
      mixedPreparationLaw M ν ρ := by
  simpa only [measurableSeedPreparationLaw,tableIdentityTester,mixedPreparationLaw] using
    DegreeSix.CausalMeasure.integratedFiniteLaw_distributionMeasure ν
      (fun d => preparationLaw M (deterministicPolicy d) ρ)

/-- Behavioral policies are represented constructively by the product
    distribution of all contingent decisions, converted to an actual
    probability measure. The finite cylinder theorem proves this inclusion. -/
def behavioralMeasurableSeedCase (π : Policy T A L) (ρ : Distribution L) :
    MeasurableSeedCase T L A where
  Seed := DeterministicPolicy T A L
  seedSpace := inferInstance
  seedMeasure := distributionMeasure (tableProductDistribution π)
  probability := inferInstance
  tester := tableIdentityTester
  preparation := ρ

theorem behavioral_measurable_seed_case_error (response : L → A → L)
    (M : Machine T L S A L) (π : Policy T A L) (ρ : Distribution L) :
    measurableSeedCaseError response M (behavioralMeasurableSeedCase π ρ)=
      preparationError response M π ρ := by
  change tv
      (measurableSeedPreparationLaw M (distributionMeasure (tableProductDistribution π))
        tableIdentityTester ρ)
      (measurableSeedPreparationLaw (idealMachine response)
        (distributionMeasure (tableProductDistribution π)) tableIdentityTester ρ)=_
  rw [measurable_seed_table_identity_preparation,measurable_seed_table_identity_preparation,
    ← preparationLaw_eq_tableProductMixture π M ρ,
    ← preparationLaw_eq_tableProductMixture π (idealMachine response) ρ]
  rfl

theorem measurable_seed_case_error_eq_behavioral (response : L → A → L)
    (M : Machine T L S A L) (c : MeasurableSeedCase T L A) (a0 : A) :
    letI := c.seedSpace
    letI := c.probability
    measurableSeedCaseError response M c=
      preparationError response M (measurableSeedPolicy c.seedMeasure c.tester a0) c.preparation := by
  let _ : MeasurableSpace c.Seed := c.seedSpace
  let _ : IsProbabilityMeasure c.seedMeasure := c.probability
  change tv (measurableSeedPreparationLaw M c.seedMeasure c.tester c.preparation)
      (measurableSeedPreparationLaw (idealMachine response) c.seedMeasure c.tester c.preparation)=_
  rw [measurable_seed_preparation_eq_behavioral M c.seedMeasure c.tester a0,
    measurable_seed_preparation_eq_behavioral (idealMachine response) c.seedMeasure c.tester a0]
  rfl

/-- Both inclusions are constructive at the law level. The left side
    still ranges over every probability space in the declared universe. -/
theorem measurable_seed_error_values_eq_behavioral (response : L → A → L)
    (M : Machine T L S A L) (a0 : A) :
    Set.range (measurableSeedCaseError response M)=
      Set.range (fun rp : Distribution L × Policy T A L => preparationError response M rp.2 rp.1) := by
  ext x
  constructor
  · rintro ⟨c,rfl⟩
    let _ : MeasurableSpace c.Seed := c.seedSpace
    let _ : IsProbabilityMeasure c.seedMeasure := c.probability
    exact ⟨(c.preparation,measurableSeedPolicy c.seedMeasure c.tester a0),
      (measurable_seed_case_error_eq_behavioral response M c a0).symm⟩
  · rintro ⟨⟨ρ,π⟩,rfl⟩
    exact ⟨behavioralMeasurableSeedCase π ρ,behavioral_measurable_seed_case_error response M π ρ⟩

theorem measurable_seed_worst_case_eq_preparation (response : L → A → L)
    (M : Machine T L S A L) (a0 : A) :
    measurableSeedWorstCaseError response M=preparationWorstCaseError response M := by
  unfold measurableSeedWorstCaseError preparationWorstCaseError
  rw [measurable_seed_error_values_eq_behavioral response M a0]

theorem measurable_seed_worst_case_eq_point (response : L → A → L)
    (M : Machine T L S A L) (a0 : A) (i0 : L) :
    measurableSeedWorstCaseError response M=worstCaseError response M := by
  rw [measurable_seed_worst_case_eq_preparation response M a0,
    preparation_worst_case_eq_point response M a0 i0]

theorem measurable_seed_worst_case_bounds (response : L → A → L)
    (M : Machine T L S A L) (a0 : A) (i0 : L) :
    0 ≤ measurableSeedWorstCaseError response M ∧ measurableSeedWorstCaseError response M ≤ 1 := by
  rw [measurable_seed_worst_case_eq_point response M a0 i0]
  exact worst_case_error_bounds response M a0 i0

theorem measurable_seed_minimax_eq_preparation (response : L → A → L) (a0 : A) :
    measurableSeedMinimaxError (T := T) (S := S) response=
      preparationMinimaxError (T := T) (S := S) response := by
  unfold measurableSeedMinimaxError preparationMinimaxError
  congr 1
  exact congrArg Set.range (funext (fun M => measurable_seed_worst_case_eq_preparation response M a0))

theorem measurable_seed_minimax_eq_point (response : L → A → L) (a0 : A) (i0 : L) :
    measurableSeedMinimaxError (T := T) (S := S) response=
      minimaxError (T := T) (S := S) response := by
  rw [measurable_seed_minimax_eq_preparation response a0,
    preparation_minimax_eq_point response a0 i0]

theorem measurable_seed_minimax_spectral_formula {m q r : ℕ} [Nonempty L]
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i) :
    measurableSeedMinimaxError (T := T) (S := Fin m) response=
      1-1/(DegreeSix.GeneralTensor.integerMinimum m T q r)^T := by
  rw [measurable_seed_minimax_eq_point response a0 (Classical.choice inferInstance)]
  exact minimax_spectral_formula hm hT hcard response a0 hzero

theorem measurable_seed_minimax_attained {m q r : ℕ} [Nonempty L]
    (hm : 0 < m) (hT : 2 ≤ T) (hcard : Fintype.card L=m*q+r)
    (response : L → A → L) (a0 : A) (hzero : ∀ i, response i a0=i) :
    ∃ M : Machine T L (Fin m) A L,
      measurableSeedWorstCaseError response M=
        measurableSeedMinimaxError (T := T) (S := Fin m) response := by
  obtain ⟨M,he⟩ := minimax_attained hm hT hcard response a0 hzero
  refine ⟨M,?_⟩
  rw [measurable_seed_worst_case_eq_point response M a0 (Classical.choice inferInstance),
    measurable_seed_minimax_eq_point response a0 (Classical.choice inferInstance)]
  exact he

end DegreeSix.GeneralCausal
