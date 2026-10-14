import DegreeSix.FiniteSeededTester
import Mathlib.MeasureTheory.Measure.Real
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability
import Mathlib.MeasureTheory.Integral.Bochner.Set

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
open MeasureTheory
variable {Ξ D : Type*} [MeasurableSpace Ξ] [Fintype D]

/-- An arbitrary probability space projects to finitely many observable
    program tables. Every fiber is required to be measurable explicitly. -/
def finiteMeasureProjection (μ : Measure Ξ) [IsProbabilityMeasure μ] (f : Ξ → D)
    (hf : ∀ d, MeasurableSet (f ⁻¹' {d})) : Distribution D :=
  ⟨fun d => μ.real (f ⁻¹' {d}),
    fun _ => ENNReal.toReal_nonneg,
    by
      have h := sum_measureReal_preimage_singleton (μ := μ) Finset.univ (fun d _ => hf d)
      simpa [measureReal_def] using h⟩

theorem finite_measure_projection_weight (μ : Measure Ξ) [IsProbabilityMeasure μ]
    (f : Ξ → D) (hf : ∀ d, MeasurableSet (f ⁻¹' {d})) (d : D) :
    finiteMeasureProjection μ f hf d=μ.real (f ⁻¹' {d}) := rfl

/-- A function of a finite program table has an exact finite expectation,
    even when the original independent seed space is infinite. -/
theorem finite_measure_projection_integral (μ : Measure Ξ) [IsProbabilityMeasure μ]
    (f : Ξ → D) (hf : ∀ d, MeasurableSet (f ⁻¹' {d})) (g : D → ℝ) :
    (∫ ξ, g (f ξ) ∂μ)=∑ d, finiteMeasureProjection μ f hf d*g d := by
  have he (ξ : Ξ) : g (f ξ)=
      ∑ d : D, (f ⁻¹' {d}).indicator (fun _ => g d) ξ := by
    simp [Set.indicator,Set.mem_preimage,Set.mem_singleton_iff]
  simp_rw [he]
  rw [integral_finset_sum]
  · apply Finset.sum_congr rfl
    intro d _
    rw [integral_indicator_const (g d) (hf d)]
    rfl
  · intro d _
    exact (integrable_const (g d)).indicator (hf d)

end DegreeSix.Causal
