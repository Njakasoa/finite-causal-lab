import DegreeSix.CausalFiniteProbability
import Mathlib.MeasureTheory.Integral.Bochner.SumMeasure
import Mathlib.MeasureTheory.Integral.IntegrableOn
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.CausalMeasure
open scoped BigOperators
open MeasureTheory
open DegreeSix.Causal (Distribution bind)

variable {Ω D X : Type*} [MeasurableSpace Ω] [MeasurableSpace D]
variable [Fintype D] [MeasurableSingletonClass D] [Fintype X]

/-- The actual finite pushforward of an arbitrary probability seed.
    Every weight is a real measure of a measurable fiber, not free data. -/
def finitePushforward (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f : Ω → D) (hf : Measurable f) : Distribution D where
  weight d := μ.real (f ⁻¹' {d})
  nonnegative _ := ENNReal.toReal_nonneg
  normalized := by
    have h := sum_measureReal_preimage_singleton (μ := μ) (f := f) Finset.univ
      (fun d _ => hf (measurableSet_singleton d))
    simpa using h

/-- Measurability and integrability follow from a finite range and the
    probability bound 0≤K(d)(x)≤1, which normalization supplies. -/
theorem finite_law_comp_integrable (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f : Ω → D) (hf : Measurable f) (K : D → Distribution X) (x : X) :
    Integrable (fun ω => K (f ω) x) μ := by
  apply Integrable.of_bound ((measurable_of_finite (fun d => K d x)).comp hf).aestronglyMeasurable 1
  filter_upwards [] with ω
  change ‖K (f ω) x‖ ≤ 1
  rw [Real.norm_eq_abs,abs_of_nonneg ((K (f ω)).nonnegative x)]
  exact DegreeSix.Causal.distribution_weight_le_one _ _

/-- Integration of a conditional finite law is exactly its pushforward
    mixture. This identity uses the same seed map before every family K. -/
theorem integral_finite_law_eq_mixture (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f : Ω → D) (hf : Measurable f) (K : D → Distribution X) (x : X) :
    (∫ ω, K (f ω) x ∂μ) = bind (finitePushforward μ f hf) K x := by
  have hm := measurable_of_finite (fun d => K d x)
  have hi : Integrable (fun d => K d x) (μ.map f) := by
    apply Integrable.of_bound hm.aestronglyMeasurable 1
    filter_upwards [] with d
    rw [Real.norm_eq_abs,abs_of_nonneg ((K d).nonnegative x)]
    exact DegreeSix.Causal.distribution_weight_le_one _ _
  rw [← integral_map_of_stronglyMeasurable hf hm.stronglyMeasurable,integral_fintype hi]
  change (∑ d, (μ.map f).real {d} * K d x) = ∑ d, μ.real (f ⁻¹' {d}) * K d x
  apply Finset.sum_congr rfl
  intro d _
  rw [Measure.real,Measure.map_apply hf (measurableSet_singleton d)]
  rfl

/-- An actual integrated conditional law: its weights are integrals.
    Nonnegativity and normalization are proved, not assumptions. -/
def integratedFiniteLaw (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f : Ω → D) (hf : Measurable f) (K : D → Distribution X) : Distribution X where
  weight x := ∫ ω, K (f ω) x ∂μ
  nonnegative x := integral_nonneg (fun ω => (K (f ω)).nonnegative x)
  normalized := by
    simp_rw [integral_finite_law_eq_mixture μ f hf K]
    exact (bind (finitePushforward μ f hf) K).normalized

theorem integrated_finite_law_mixture (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f : Ω → D) (hf : Measurable f) (K : D → Distribution X) :
    integratedFiniteLaw μ f hf K = bind (finitePushforward μ f hf) K := by
  apply DegreeSix.Causal.distribution_ext
  exact integral_finite_law_eq_mixture μ f hf K

/-- The displayed integral is not an undefined nonintegrable Bochner
    expression: its integrability and probability bounds are derived. -/
theorem integrated_finite_law_bounds (μ : Measure Ω) [IsProbabilityMeasure μ]
    (f : Ω → D) (hf : Measurable f) (K : D → Distribution X) (x : X) :
    0 ≤ (∫ ω, K (f ω) x ∂μ) ∧ (∫ ω, K (f ω) x ∂μ) ≤ 1 :=
  ⟨(integratedFiniteLaw μ f hf K).nonnegative x,
    DegreeSix.Causal.distribution_weight_le_one (integratedFiniteLaw μ f hf K) x⟩

end DegreeSix.CausalMeasure
