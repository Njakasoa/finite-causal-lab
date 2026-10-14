import DegreeSix.FiniteMeasureProjection

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
open MeasureTheory
variable {L S S' A O Ξ : Type*}
variable [Fintype S] [Fintype S'] [Fintype A] [Fintype O] [MeasurableSpace Ξ]

/-- The independently sampled tester program may have an infinite seed
    space. Its finitely many deterministic table fibers must be measurable.
    No seed is provided as an input to the machine's transition. -/
def measurableSeededTranscriptLaw (M : Machine L S A O) (μ : Measure Ξ)
    [IsProbabilityMeasure μ] (d : Ξ → DeterministicPolicy A O)
    (hd : ∀ e, MeasurableSet (d ⁻¹' {e})) (i : L) : Distribution (History A O 3) :=
  bind (finiteMeasureProjection μ d hd)
    (fun e => transcriptLaw M (deterministicPolicy e) i)

/-- The projected law is exactly the expectation of the actual transcript
    probability after fixing the independently sampled tester program. -/
theorem measurable_seeded_transcript_integral (M : Machine L S A O) (μ : Measure Ξ)
    [IsProbabilityMeasure μ] (d : Ξ → DeterministicPolicy A O)
    (hd : ∀ e, MeasurableSet (d ⁻¹' {e})) (i : L) (h : History A O 3) :
    measurableSeededTranscriptLaw M μ d hd i h=
      ∫ ξ, transcriptLaw M (deterministicPolicy (d ξ)) i h ∂μ := by
  exact (finite_measure_projection_integral μ d hd
    (fun e => transcriptLaw M (deterministicPolicy e) i h)).symm

theorem measurable_seeded_tv_bound (M : Machine L S A O) (N : Machine L S' A O)
    (i : L) {R : ℝ}
    (hR : ∀ e : DeterministicPolicy A O,
      tv (transcriptLaw M (deterministicPolicy e) i)
        (transcriptLaw N (deterministicPolicy e) i) ≤ R)
    (μ : Measure Ξ) [IsProbabilityMeasure μ] (d : Ξ → DeterministicPolicy A O)
    (hd : ∀ e, MeasurableSet (d ⁻¹' {e})) :
    tv (measurableSeededTranscriptLaw M μ d hd i)
      (measurableSeededTranscriptLaw N μ d hd i) ≤ R :=
  tv_common_mixture_bound (finiteMeasureProjection μ d hd) _ _ hR

/-- Constant programs are present in every independent seed-space model. -/
theorem measurable_seeded_constant_transcript (M : Machine L S A O)
    (μ : Measure Ξ) [IsProbabilityMeasure μ] (e : DeterministicPolicy A O)
    (hd : ∀ d, MeasurableSet ((fun _ : Ξ => e) ⁻¹' {d})) (i : L) :
    measurableSeededTranscriptLaw M μ (fun _ => e) hd i=
      transcriptLaw M (deterministicPolicy e) i := by
  apply distribution_ext
  intro h
  rw [measurable_seeded_transcript_integral]
  simp [measureReal_def]

end DegreeSix.Causal
