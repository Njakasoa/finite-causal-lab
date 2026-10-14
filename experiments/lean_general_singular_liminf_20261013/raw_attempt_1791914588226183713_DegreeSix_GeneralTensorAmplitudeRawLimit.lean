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
  simp only [Finset.prod_mul_distrib]
  ring

theorem amplitude_raw_dot_centered {m T : ℕ}
    (A : RealTensor m T) (y w : Potential m T)
    (hcenter : ∀ t, (∑ i, (y t i)^T * w t i) = 0) :
    amplitudeDotGeneral (margin (weightedTensor A y)) w =
      amplitudeDotGeneral
        (amplitudeResidualGeneral A y (evaluate A y)) w := by
  unfold amplitudeDotGeneral
  apply Finset.sum_congr rfl
  intro t _
  simp only [amplitudeResidualGeneral, sub_mul, Finset.sum_sub_distrib]
  have hz : (∑ i, evaluate A y * (y t i)^T * w t i) = 0 := by
    calc
      _ = evaluate A y * (∑ i, (y t i)^T * w t i) := by
        rw [Finset.mul_sum]
        apply Finset.sum_congr rfl
        intro i _
        ring
      _ = 0 := by rw [hcenter t]; ring
  rw [hz]
  ring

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
  have hlin : (∑ e, weightedTensor A y e *
      (amplitudeTestStep q * ∑ t, w t (e t))) =
      amplitudeTestStep q *
        (∑ e, weightedTensor A y e * (∑ t, w t (e t))) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro e _
    ring
  have hquad : (∑ e, weightedTensor A y e *
      ((amplitudeTestStep q)^2 * amplitudeModePair
        (fun t => w t (e t)))) =
      (amplitudeTestStep q)^2 * amplitudePairGeneral (weightedTensor A y) w := by
    unfold amplitudePairGeneral
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro e _
    ring
  calc
    evaluate A (rawAmplitudeTestGeneral q y w) - evaluate A y =
      ∑ e, weightedTensor A y e *
        ((∏ t, (1 + amplitudeTestStep q * w t (e t))) - 1) := by
          rw [amplitude_raw_evaluate_weighted, hweighted]
          rw [← Finset.sum_sub_distrib]
          apply Finset.sum_congr rfl
          intro e _
          ring
    _ = ∑ e, weightedTensor A y e *
        (amplitudeTestStep q * (∑ t, w t (e t)) +
          (amplitudeTestStep q)^2 * amplitudeModePair (fun t => w t (e t)) +
          amplitudeProductRemainder
            (fun t => amplitudeTestStep q * w t (e t))) := by
          apply Finset.sum_congr rfl
          intro e _
          rw [hmode e]
          ring
    _ = amplitudeTestStep q *
          amplitudeDotGeneral (margin (weightedTensor A y)) w +
        (amplitudeTestStep q)^2 *
          amplitudePairGeneral (weightedTensor A y) w +
        amplitudeRawRemainderGeneral q A y w := by
          simp only [mul_add, Finset.sum_add_distrib]
          rw [hlin, hquad, ← amplitude_margin_linear_test]
          rfl
    _ = _ := by rw [amplitude_raw_dot_centered A y w hcenter]

/-- The raw cubic tail is bounded by the reference value itself. -/
theorem amplitude_raw_remainder_bound {m T : ℕ} (q : ℕ)
    (A : RealTensor m T) (y w : Potential m T) (W : ℝ)
    (hA : ∀ e, 0 ≤ A e) (hy : y ∈ unitDomain m T)
    (hW0 : 0 ≤ W) (hW : ∀ t i, |w t i| ≤ W)
    (hsmall : amplitudeTestStep q * W ≤ 1) :
    |amplitudeRawRemainderGeneral q A y w| ≤
      evaluate A y * (((T : ℝ)+1)^2*(4 : ℝ)^T) *
        (amplitudeTestStep q*W)^3 := by
  let C := weightedTensor A y
  let η := amplitudeTestStep q*W
  let K := ((T : ℝ)+1)^2*(4 : ℝ)^T
  have hstep : 0 ≤ amplitudeTestStep q := by
    unfold amplitudeTestStep
    positivity
  have hη0 : 0 ≤ η := mul_nonneg hstep hW0
  have hC : ∀ e, 0 ≤ C e :=
    weighted_tensor_nonnegative hA hy.1
  have hcell (e : Cell m T) :
      |amplitudeProductRemainder
        (fun t => amplitudeTestStep q*w t (e t))| ≤ K*η^3 := by
    exact amplitude_product_cubic_bound
      (fun t => amplitudeTestStep q*w t (e t)) η hη0 hsmall
      (by
        intro t
        rw [abs_mul, abs_of_nonneg hstep]
        exact mul_le_mul_of_nonneg_left (hW t (e t)) hstep)
  have hsum : (∑ e, C e) = evaluate A y := rfl
  unfold amplitudeRawRemainderGeneral
  calc
    |∑ e, C e * amplitudeProductRemainder
      (fun t => amplitudeTestStep q*w t (e t))| ≤
        ∑ e, |C e * amplitudeProductRemainder
          (fun t => amplitudeTestStep q*w t (e t))| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ e, C e * (K*η^3) := by
      apply Finset.sum_le_sum
      intro e _
      rw [abs_mul, abs_of_nonneg (hC e)]
      exact mul_le_mul_of_nonneg_left (hcell e) (hC e)
    _ = evaluate A y * K*η^3 := by
      rw [← Finset.sum_mul, hsum]
      ring
    _ = _ := rfl

end DegreeSix.GeneralTensor
