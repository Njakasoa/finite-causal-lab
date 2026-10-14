import DegreeSix.GeneralCausalTableRealization
import DegreeSix.GeneralCausalPreparationMinimax
import DegreeSix.FiniteMeasureDistribution
import DegreeSix.FiniteDistributionCalculus

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open MeasureTheory
open DegreeSix.Causal (Distribution bind tv)

/-- A private initial seed chooses a contingent action at every finite
    observable history. Every coordinate is measurable. This object has
    no label or simulator-state argument; its seed is inaccessible to M. -/
structure MeasurableTester (T : ℕ) (Ω A O : Type*)
    [MeasurableSpace Ω] [MeasurableSpace A] where
  decision : Ω → DeterministicPolicy T A O
  coordinate_measurable : ∀ (t : Fin T) (h : History A O t.val),
    Measurable (fun ω => decision ω t h)

variable {T : ℕ} {Ω L S A O : Type*}
variable [MeasurableSpace Ω] [MeasurableSpace A] [MeasurableSingletonClass A]
variable [Fintype A] [Fintype O]

omit [MeasurableSingletonClass A] [Fintype A] [Fintype O] in
theorem measurable_tester_table_measurable (τ : MeasurableTester T Ω A O) :
    Measurable τ.decision :=
  measurable_pi_iff.mpr (fun t => measurable_pi_iff.mpr (τ.coordinate_measurable t))

/-- The finite table law is derived from the probability seed. -/
def measurableSeedTableLaw (μ : Measure Ω) [IsProbabilityMeasure μ]
    (τ : MeasurableTester T Ω A O) : Distribution (DeterministicPolicy T A O) :=
  DegreeSix.CausalMeasure.finitePushforward μ τ.decision (measurable_tester_table_measurable τ)

/-- One policy determined by the seed and contingent decisions before
    every simulator, preparation label, preparation law and private state. -/
def measurableSeedPolicy (μ : Measure Ω) [IsProbabilityMeasure μ]
    (τ : MeasurableTester T Ω A O) (a0 : A) : Policy T A O :=
  policyFromTables (measurableSeedTableLaw μ τ) a0

variable [Fintype S]

/-- Actual hidden-seed prefix law, obtained by integrating the true
    conditional causal recursion. No mixture identity is assumed here.
    The full joint measure on Ω×paths is not used as its definition. -/
def measurableSeedPrefixLaw (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (i : L) (k : ℕ) (hk : k ≤ T) : Distribution (History A O k × S) :=
  DegreeSix.CausalMeasure.integratedFiniteLaw μ τ.decision (measurable_tester_table_measurable τ)
    (fun d => prefixLaw M (deterministicPolicy d) i k hk)

def measurableSeedTranscriptLaw (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (i : L) : Distribution (History A O T) :=
  DegreeSix.CausalMeasure.integratedFiniteLaw μ τ.decision (measurable_tester_table_measurable τ)
    (fun d => transcriptLaw M (deterministicPolicy d) i)

/-- Integrability is proved using normalization of the conditional
    probability laws; it is not an extra seed hypothesis. -/
theorem measurable_seed_prefix_integrable (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (i : L) (k : ℕ) (hk : k ≤ T) (hs : History A O k × S) :
    Integrable (fun ω => prefixLaw M (deterministicPolicy (τ.decision ω)) i k hk hs) μ :=
  DegreeSix.CausalMeasure.finite_law_comp_integrable μ τ.decision
    (measurable_tester_table_measurable τ)
    (fun d => prefixLaw M (deterministicPolicy d) i k hk) hs

theorem measurable_seed_prefix_eq_behavioral (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (a0 : A) (i : L) (k : ℕ) (hk : k ≤ T) :
    measurableSeedPrefixLaw M μ τ i k hk = prefixLaw M (measurableSeedPolicy μ τ a0) i k hk := by
  rw [measurableSeedPrefixLaw,DegreeSix.CausalMeasure.integrated_finite_law_mixture]
  exact (prefixLaw_policyFromTables M (measurableSeedTableLaw μ τ) a0 i k hk).symm

theorem measurable_seed_transcript_eq_behavioral (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (a0 : A) (i : L) :
    measurableSeedTranscriptLaw M μ τ i = transcriptLaw M (measurableSeedPolicy μ τ a0) i := by
  rw [measurableSeedTranscriptLaw,DegreeSix.CausalMeasure.integrated_finite_law_mixture]
  exact (transcriptLaw_policyFromTables M (measurableSeedTableLaw μ τ) a0 i).symm

/-- The prefix and transcript definitions are consistent marginals of
    the same integrated causal recursion. -/
theorem measurable_seed_transcript_is_prefix_marginal (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O) (a0 : A) (i : L) :
    DegreeSix.Causal.map Prod.fst (measurableSeedPrefixLaw M μ τ i T le_rfl) =
      measurableSeedTranscriptLaw M μ τ i := by
  rw [measurable_seed_prefix_eq_behavioral M μ τ a0,
    measurable_seed_transcript_eq_behavioral M μ τ a0]
  rfl

variable [Fintype L]

/-- The same preparation law is independent of the seed and is integrated
    inside each genuine conditional execution before marginalization. -/
def measurableSeedPreparationLaw (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (ρ : Distribution L) : Distribution (History A O T) :=
  DegreeSix.CausalMeasure.integratedFiniteLaw μ τ.decision (measurable_tester_table_measurable τ)
    (fun d => preparationLaw M (deterministicPolicy d) ρ)

theorem measurable_seed_preparation_eq_behavioral (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (a0 : A) (ρ : Distribution L) :
    measurableSeedPreparationLaw M μ τ ρ = preparationLaw M (measurableSeedPolicy μ τ a0) ρ := by
  rw [measurableSeedPreparationLaw,DegreeSix.CausalMeasure.integrated_finite_law_mixture]
  exact (preparationLaw_policyFromTables M (measurableSeedTableLaw μ τ) a0 ρ).symm

theorem measurable_seed_preparation_is_mixture (M : Machine T L S A O)
    (μ : Measure Ω) [IsProbabilityMeasure μ] (τ : MeasurableTester T Ω A O)
    (a0 : A) (ρ : Distribution L) :
    measurableSeedPreparationLaw M μ τ ρ = bind ρ (measurableSeedTranscriptLaw M μ τ) := by
  rw [measurable_seed_preparation_eq_behavioral M μ τ a0]
  apply DegreeSix.Causal.bind_congr
  intro i
  exact (measurable_seed_transcript_eq_behavioral M μ τ a0 i).symm

/-- A single explicitly constructed policy serves all machines, labels
    and preparations; it is not selected after observing the simulator. -/
theorem exists_measurable_seed_common_policy (μ : Measure Ω) [IsProbabilityMeasure μ]
    (τ : MeasurableTester T Ω A O) (a0 : A) :
    ∃ π : Policy T A O,
      (∀ (M : Machine T L S A O) (i : L) (k : ℕ) (hk : k ≤ T),
        measurableSeedPrefixLaw M μ τ i k hk = prefixLaw M π i k hk) ∧
      (∀ (M : Machine T L S A O) (ρ : Distribution L),
        measurableSeedPreparationLaw M μ τ ρ = preparationLaw M π ρ) := by
  refine ⟨measurableSeedPolicy μ τ a0,?_,?_⟩
  · exact fun M i k hk => measurable_seed_prefix_eq_behavioral M μ τ a0 i k hk
  · exact fun M ρ => measurable_seed_preparation_eq_behavioral M μ τ a0 ρ

omit [Fintype O] in
/-- Every independent measurable contingent-table tester satisfies the
    genuine behavioral worst-case bound of the same common machine. -/
theorem measurable_seed_preparation_error_le_worst (response : L → A → L)
    (M : Machine T L S A L) (μ : Measure Ω) [IsProbabilityMeasure μ]
    (τ : MeasurableTester T Ω A L) (a0 : A) (ρ : Distribution L) :
    tv (measurableSeedPreparationLaw M μ τ ρ)
      (measurableSeedPreparationLaw (idealMachine response) μ τ ρ) ≤ worstCaseError response M := by
  rw [measurable_seed_preparation_eq_behavioral M μ τ a0,
    measurable_seed_preparation_eq_behavioral (idealMachine response) μ τ a0]
  exact preparation_error_le_worst response M _ ρ

end DegreeSix.GeneralCausal
