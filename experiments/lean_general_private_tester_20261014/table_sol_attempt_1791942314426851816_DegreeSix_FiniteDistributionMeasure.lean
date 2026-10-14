import DegreeSix.FiniteMeasureDistribution

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.CausalMeasure
open scoped BigOperators Classical
open MeasureTheory
open DegreeSix.Causal (Distribution bind)

variable {D X : Type*} [Fintype D] [MeasurableSpace D]

/-- An actual measure whose masses come from the finite probability
    distribution. This supplies finite seeds inside the measurable class. -/
def distributionMeasure (ν : Distribution D) : Measure D :=
  ∑ d, ENNReal.ofReal (ν d) • Measure.dirac d

instance distributionMeasure_isProbabilityMeasure (ν : Distribution D) :
    IsProbabilityMeasure (distributionMeasure ν) := by
  constructor
  simp only [distributionMeasure,Measure.finsetSum_apply,Measure.smul_apply,
    Measure.dirac_apply_of_mem (Set.mem_univ _),smul_eq_mul,mul_one]
  rw [← ENNReal.ofReal_sum_of_nonneg (fun d _ => ν.nonnegative d),ν.normalized]
  norm_num

theorem distributionMeasure_singleton [MeasurableSingletonClass D]
    (ν : Distribution D) (d : D) :
    distributionMeasure ν {d}=ENNReal.ofReal (ν d) := by
  simp [distributionMeasure,Measure.finsetSum_apply,Measure.smul_apply,
    Measure.dirac_apply,Set.indicator,eq_comm]

theorem distributionMeasure_real_singleton [MeasurableSingletonClass D]
    (ν : Distribution D) (d : D) : (distributionMeasure ν).real {d}=ν d := by
  rw [Measure.real,distributionMeasure_singleton,ENNReal.toReal_ofReal (ν.nonnegative d)]

/-- Taking the identity decision on this probability space recovers
    exactly the original normalized finite distribution. -/
theorem finitePushforward_distributionMeasure [MeasurableSingletonClass D]
    (ν : Distribution D) :
    finitePushforward (distributionMeasure ν) id measurable_id=ν := by
  apply DegreeSix.Causal.distribution_ext
  intro d
  change (distributionMeasure ν).real (id ⁻¹' {d})=ν d
  simpa using distributionMeasure_real_singleton ν d

theorem integratedFiniteLaw_distributionMeasure [MeasurableSingletonClass D] [Fintype X]
    (ν : Distribution D) (K : D → Distribution X) :
    integratedFiniteLaw (distributionMeasure ν) id measurable_id K=bind ν K := by
  rw [integrated_finite_law_mixture,finitePushforward_distributionMeasure]

end DegreeSix.CausalMeasure
