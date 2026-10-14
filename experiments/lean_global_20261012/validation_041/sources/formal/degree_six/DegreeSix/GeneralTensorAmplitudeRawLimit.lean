import DegreeSix.GeneralTensorFiniteProductExpansion
import DegreeSix.GeneralTensorAmplitudeCentering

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

theorem amplitude_raw_gain_scaled_exact {m T q : ℕ}
    (A : RealTensor m T) (y w : Potential m T)
    (hq : 0 < q)
    (hcenter : ∀ t, (∑ i, (y t i)^T * w t i) = 0) :
    (q : ℝ)^3 *
      (evaluate A (rawAmplitudeTestGeneral q y w) - evaluate A y) =
        (q : ℝ) * amplitudeDotGeneral
          (amplitudeResidualGeneral A y (evaluate A y)) w +
        amplitudePairGeneral (weightedTensor A y) w / (q : ℝ) +
        (q : ℝ)^3*amplitudeRawRemainderGeneral q A y w := by
  rw [amplitude_raw_gain_exact q A y w hcenter]
  unfold amplitudeTestStep
  have hqne : (q : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hq
  field_simp [hqne]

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

/-- Pointwise convergence on the finite amplitude array supplies one
eventual bound for every mode and label. -/
theorem amplitude_eventually_bounded_of_pointwise {ι : Type*} {l : Filter ι}
    {m T : ℕ} (w : ι → Potential m T) (u : Potential m T)
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i))) :
    ∃ W : ℝ, 0 ≤ W ∧ ∀ᶠ n in l, ∀ t i, |w n t i| ≤ W := by
  let W : ℝ := ∑ t : Fin T, ∑ i : Fin m, (|u t i| + 1)
  have hW0 : 0 ≤ W := by
    dsimp [W]
    apply Finset.sum_nonneg
    intro t _
    apply Finset.sum_nonneg
    intro i _
    positivity
  have hcoord (t : Fin T) (i : Fin m) :
      ∀ᶠ n in l, |w n t i| ≤ W := by
    have hopen : u t i ∈ Set.Ioo (u t i - 1) (u t i + 1) := by
      constructor <;> linarith
    have hevent := (hw t i).eventually (isOpen_Ioo.mem_nhds hopen)
    have hsingle_i : |u t i| + 1 ≤ ∑ j : Fin m, (|u t j| + 1) :=
      Finset.single_le_sum (f := fun j : Fin m => |u t j| + 1)
        (fun j _ => by positivity) (Finset.mem_univ i)
    have hsingle_t : (∑ j : Fin m, (|u t j| + 1)) ≤ W := by
      dsimp [W]
      exact Finset.single_le_sum
        (f := fun s : Fin T => ∑ j : Fin m, (|u s j| + 1))
        (fun s _ => Finset.sum_nonneg (fun j _ => by positivity))
        (Finset.mem_univ t)
    filter_upwards [hevent] with n hn
    have hdiff : |w n t i - u t i| ≤ 1 := by
      apply abs_le.mpr
      constructor <;> linarith [hn.1, hn.2]
    calc
      |w n t i| = |(w n t i-u t i)+u t i| := by congr 1; ring
      _ ≤ |w n t i-u t i| + |u t i| := abs_add_le _ _
      _ ≤ |u t i| + 1 := by linarith
      _ ≤ W := hsingle_i.trans hsingle_t
  refine ⟨W, hW0, ?_⟩
  exact (Filter.eventually_all).2 (fun t =>
    (Filter.eventually_all).2 (fun i => hcoord t i))

/-- The explicit cubic tail vanishes after multiplication by q cubed. -/
theorem amplitude_raw_scaled_remainder_tends_zero {ι : Type*} {l : Filter ι}
    {m T : ℕ} (q : ι → ℕ) (A : ι → RealTensor m T)
    (y w : ι → Potential m T) (W value : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hW0 : 0 ≤ W) (hW : ∀ᶠ n in l, ∀ t i, |w n t i| ≤ W)
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 value)) :
    Tendsto (fun n => (q n : ℝ)^3 *
      amplitudeRawRemainderGeneral (q n) (A n) (y n) (w n))
      l (𝓝 (0 : ℝ)) := by
  let K : ℝ := ((T : ℝ)+1)^2*(4 : ℝ)^T
  have hqreal : Tendsto (fun n => (q n : ℝ)) l atTop :=
    tendsto_natCast_atTop_atTop.comp hq
  have hinv : Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
    simpa only [Function.comp_def] using
      (tendsto_inv_atTop_zero.comp hqreal :
        Tendsto ((fun x : ℝ => x⁻¹) ∘ fun n => (q n : ℝ))
          l (𝓝 (0 : ℝ)))
  have hstepW : Tendsto (fun n => amplitudeTestStep (q n)*W)
      l (𝓝 (0 : ℝ)) := by
    simpa [amplitudeTestStep] using (hinv.pow 2).mul_const W
  have hsmall : ∀ᶠ n in l, amplitudeTestStep (q n)*W ≤ 1 := by
    have hh := hstepW.eventually
      (isOpen_Iio.mem_nhds (show (0 : ℝ) < 1 by norm_num))
    filter_upwards [hh] with n hn
    exact hn.le
  have hinv2 : Tendsto (fun n => ((q n : ℝ)⁻¹)^2)
      l (𝓝 (0 : ℝ)) := by
    simpa using hinv.pow 2
  have hmajor : Tendsto
      (fun n => K*W^3*(evaluate (A n) (y n)/(q n : ℝ))*
        ((q n : ℝ)⁻¹)^2) l (𝓝 (0 : ℝ)) := by
    simpa only [mul_zero] using
      ((tendsto_const_nhds.mul hvalue).mul hinv2 :
        Tendsto (fun n => (K*W^3)*
          (evaluate (A n) (y n)/(q n : ℝ))*((q n : ℝ)⁻¹)^2)
          l (𝓝 ((K*W^3)*value*(0 : ℝ))))
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero' (Eventually.of_forall (fun _ => norm_nonneg _)) ?_ hmajor
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)),
    hA, hy, hW, hsmall] with n hqn hAn hyn hWn hsmalln
  have hqpos : (0 : ℝ) < (q n : ℝ) := by
    exact_mod_cast (show 0 < q n by omega)
  have hrem := amplitude_raw_remainder_bound (q n) (A n) (y n) (w n)
    W hAn hyn hW0 hWn hsmalln
  rw [Real.norm_eq_abs, abs_mul, abs_of_pos (pow_pos hqpos 3)]
  calc
    (q n : ℝ)^3 * |amplitudeRawRemainderGeneral (q n) (A n) (y n) (w n)| ≤
      (q n : ℝ)^3 *
        (evaluate (A n) (y n)*K*(amplitudeTestStep (q n)*W)^3) :=
          mul_le_mul_of_nonneg_left hrem (pow_nonneg hqpos.le 3)
    _ = K*W^3*(evaluate (A n) (y n)/(q n : ℝ))*
        ((q n : ℝ)⁻¹)^2 := by
          dsimp [amplitudeTestStep]
          field_simp [ne_of_gt hqpos]

/-- The actual raw-test limit at reciprocal-square amplitude step. All
convergences are hypotheses on the data; the cubic tail is proved above. -/
theorem amplitude_raw_scaled_limit {ι : Type*} {l : Filter ι}
    {m T : ℕ} (q : ι → ℕ) (A : ι → RealTensor m T)
    (y w : ι → Potential m T) (D : RealTensor m T)
    (g u : Potential m T) (value : ℝ)
    (hq : Tendsto q l atTop)
    (hA : ∀ᶠ n in l, ∀ e, 0 ≤ A n e)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain m T)
    (hcenter : ∀ᶠ n in l, ∀ t,
      (∑ i, (y n t i)^T * w n t i) = 0)
    (hweighted : ∀ e, Tendsto
      (fun n => weightedTensor (A n) (y n) e/(q n : ℝ)) l (𝓝 (D e)))
    (hres : ∀ t i, Tendsto
      (fun n => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      l (𝓝 (g t i)))
    (hw : ∀ t i, Tendsto (fun n => w n t i) l (𝓝 (u t i)))
    (hvalue : Tendsto
      (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 value)) :
    Tendsto (fun n => (q n : ℝ)^3 *
      (evaluate (A n) (rawAmplitudeTestGeneral (q n) (y n) (w n)) -
        evaluate (A n) (y n))) l
      (𝓝 (amplitudeDotGeneral g u + amplitudePairGeneral D u)) := by
  obtain ⟨W, hW0, hW⟩ := amplitude_eventually_bounded_of_pointwise w u hw
  have hrem := amplitude_raw_scaled_remainder_tends_zero q A y w W value
    hq hA hy hW0 hW hvalue
  have hlin_eq (n : ι) :
      (q n : ℝ) * amplitudeDotGeneral
        (amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n))) (w n) =
      amplitudeDotGeneral
        (fun t i => (q n : ℝ) *
          amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
        (w n) := by
    unfold amplitudeDotGeneral
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro t _
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  have hlin : Tendsto (fun n => (q n : ℝ) * amplitudeDotGeneral
      (amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)))
      (w n)) l (𝓝 (amplitudeDotGeneral g u)) := by
    convert amplitude_dot_general_limit
      (fun n t i => (q n : ℝ) *
        amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n)) t i)
      w g u hres hw using 1
    funext n
    exact hlin_eq n
  have hquad_eq (n : ι) :
      amplitudePairGeneral (weightedTensor (A n) (y n)) (w n)/(q n : ℝ) =
      amplitudePairGeneral
        (fun e => weightedTensor (A n) (y n) e/(q n : ℝ)) (w n) := by
    unfold amplitudePairGeneral
    rw [Finset.sum_div]
    apply Finset.sum_congr rfl
    intro e _
    ring
  have hquad : Tendsto (fun n =>
      amplitudePairGeneral (weightedTensor (A n) (y n)) (w n)/(q n : ℝ))
      l (𝓝 (amplitudePairGeneral D u)) := by
    convert amplitude_pair_general_limit
      (fun n e => weightedTensor (A n) (y n) e/(q n : ℝ))
      w D u hweighted hw using 1
    funext n
    exact hquad_eq n
  have hsum := (hlin.add hquad).add hrem
  have hsum' : Tendsto (fun n =>
      (q n : ℝ) * amplitudeDotGeneral
        (amplitudeResidualGeneral (A n) (y n) (evaluate (A n) (y n))) (w n) +
      amplitudePairGeneral (weightedTensor (A n) (y n)) (w n)/(q n : ℝ) +
      (q n : ℝ)^3 * amplitudeRawRemainderGeneral (q n) (A n) (y n) (w n))
      l (𝓝 (amplitudeDotGeneral g u + amplitudePairGeneral D u)) := by
    simpa only [add_zero] using hsum
  apply hsum'.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hcenter]
    with n hqn hcn
  exact (amplitude_raw_gain_scaled_exact (A n) (y n) (w n)
    (show 0 < q n by omega) hcn).symm

end DegreeSix.GeneralTensor
