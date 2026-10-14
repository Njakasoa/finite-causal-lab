import DegreeSix.GeneralTensorFiniteProductExpansion

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

def amplitudeRawRemainderGeneral {m T : ℕ} (q : ℕ)
    (A : RealTensor m T) (y w : Potential m T) : ℝ :=
  ∑ e, weightedTensor A y e * amplitudeProductRemainder
    (fun t => amplitudeTestStep q * w t (e t))

theorem amplitude_raw_evaluate_weighted {m T : ℕ} (q : ℕ)
    (A : RealTensor m T) (y w : Potential m T) :
    evaluate A (rawAmplitudeTestGeneral q y w) =
      ∑ e, weightedTensor A y e *
        ∏ t, (1 + amplitudeTestStep q * w t (e t)) := by
  unfold evaluate rawAmplitudeTestGeneral amplitudeProfileGeneral weightedTensor
  apply Finset.sum_congr rfl
  intro e _
  rw [← Finset.prod_mul_distrib]
  ring

theorem amplitude_raw_dot_centered {m T : ℕ}
    (A : RealTensor m T) (y w : Potential m T)
    (hcenter : ∀ t, (∑ i, (y t i)^T * w t i) = 0) :
    amplitudeDotGeneral (margin (weightedTensor A y)) w =
      amplitudeDotGeneral
        (amplitudeResidualGeneral A y (evaluate A y)) w := by
  unfold amplitudeDotGeneral amplitudeResidualGeneral
  simp only [sub_mul, Finset.sum_sub_distrib, ← Finset.mul_sum]
  simp [hcenter]

/-- Exact gain of the unnormalized amplitude test. Only weighted centering is
needed; no Taylor formula or stationarity premise is used. -/
theorem amplitude_raw_gain_exact {m T : ℕ} (q : ℕ)
    (A : RealTensor m T) (y w : Potential m T)
    (hcenter : ∀ t, (∑ i, (y t i)^T * w t i) = 0) :
    evaluate A (rawAmplitudeTestGeneral q y w) - evaluate A y =
      amplitudeTestStep q *
        amplitudeDotGeneral (amplitudeResidualGeneral A y (evaluate A y)) w +
      (amplitudeTestStep q)^2 *
        amplitudePairGeneral (weightedTensor A y) w +
      amplitudeRawRemainderGeneral q A y w := by
  have hmode (e : Cell m T) :
      (∏ t, (1 + amplitudeTestStep q * w t (e t))) =
        1 + amplitudeTestStep q*(∑ t, w t (e t)) +
          (amplitudeTestStep q)^2 *
            amplitudeModePair (fun t => w t (e t)) +
          amplitudeProductRemainder
            (fun t => amplitudeTestStep q * w t (e t)) := by
    have h := amplitude_product_second_order_exact
      (fun t => amplitudeTestStep q * w t (e t))
    rw [amplitude_mode_pair_scale] at h
    simpa only [← Finset.mul_sum] using h
  have hweighted : evaluate A y = ∑ e, weightedTensor A y e := rfl
  rw [amplitude_raw_evaluate_weighted, hweighted]
  simp only [hmode, mul_add, Finset.sum_add_distrib, Finset.sum_sub_distrib,
    Finset.mul_sum, ← Finset.sum_mul]
  rw [← amplitude_margin_linear_test (weightedTensor A y) w]
  rw [amplitude_raw_dot_centered A y w hcenter]
  unfold amplitudeRawRemainderGeneral amplitudePairGeneral
  ring

end DegreeSix.GeneralTensor
