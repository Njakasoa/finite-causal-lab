import DegreeSix.PositiveMaximizerCompactness
import DegreeSix.AmplitudeEnergyPolynomial

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

/-- Exact value limit for varying, already unit-normalized amplitudes of a
    central balanced sequence. There is no weighted-centering assumption. -/
theorem central_unit_amplitude_value_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights)
    (hC : Feasible C) (δ w : Potential) (x : ι → Potential)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i)))
    (hp : ∀ᶠ n in l, amplitudeTest (q n) (normalizedReference (scalarParameter (q n))) (x n)∈unitDomain)
    (hx : ∀ r i, Tendsto (fun n => x n r i) l (𝓝 (w r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
      (amplitudeTest (q n) (normalizedReference (scalarParameter (q n))) (x n))-
      relaxedMinimum (q n))) l (𝓝 (-(scalarSlope/16)*dot δ w-quadratic C w/32)) := by
  let y : ι → Potential := fun n => normalizedReference (scalarParameter (q n))
  have hy : ∀ᶠ n in l, y n∈unitDomain := by
    filter_upwards [hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hqn
    exact normalized_reference_mem (scalar_parameter_small_bounds (q n) hqn).1
  have hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (1/16 : ℝ)) :=
    fun r i => (reference_cube_limit r i).comp hq
  have he : ∀ᶠ n in l, evaluate (mergedTensor (B n)) (y n)=relaxedMinimum (q n) := by
    filter_upwards [hs,hm,hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hsn hmn hqn
    exact central_reference_value (q n) hqn (B n) hsn hmn
  have hD : ∀ e, Tendsto (fun n => weightedTensor (mergedTensor (B n)) (y n) e/(q n : ℝ)) l
      (𝓝 (mergedTensor C e/16)) := fun e => reference_weighted_tensor_limit q hq _ _ hlim e
  have hg : ∀ r i, Tendsto (fun n => (q n : ℝ)*amplitudeResidual (mergedTensor (B n)) (y n)
      (evaluate (mergedTensor (B n)) (y n)) r i) l (𝓝 (-(scalarSlope/16)*δ r i)) := by
    intro r i
    have heq : (fun n => (q n : ℝ)*amplitudeResidual (mergedTensor (B n)) (y n)
        (evaluate (mergedTensor (B n)) (y n)) r i) =ᶠ[l]
        (fun n => (q n : ℝ)*amplitudeResidual (mergedTensor (B n)) (y n)
          (relaxedMinimum (q n)) r i) := by
      filter_upwards [he] with n hen
      rw [hen]
    exact (tendsto_congr' heq).mpr (reference_amplitude_residual_limit q hq B δ hs hm hδ r i)
  have hv : Tendsto (fun n => evaluate (mergedTensor (B n)) (y n)/(q n : ℝ)) l (𝓝 (1 : ℝ)) := by
    have heq : (fun n => evaluate (mergedTensor (B n)) (y n)/(q n : ℝ)) =ᶠ[l]
        (fun n => relaxedMinimum (q n)/(q n : ℝ)) := by
      filter_upwards [he] with n hen
      rw [hen]
    exact (tendsto_congr' heq).mpr (relaxed_minimum_first_order.comp hq)
  have ht := unit_amplitude_value_limit q hq (fun n => mergedTensor (B n)) y x
    (fun e => mergedTensor C e/16) (fun r i => -(scalarSlope/16)*δ r i)
    (fun _ _ => 1/16) w 1 hy hp hβ hD hg hv hx
  have hd : dot (fun r i => -(scalarSlope/16)*δ r i) w=-(scalarSlope/16)*dot δ w := by
    simp only [dot,mul_assoc,← Finset.mul_sum]
  have hpoly : dot (fun r i => -(scalarSlope/16)*δ r i) w+
      amplitudePair (fun e => mergedTensor C e/16) w-
      1*(∑ r, weightedSquare (fun _ => (1/16 : ℝ)) (w r))=
        -(scalarSlope/16)*dot δ w-quadratic C w/32 := by
    rw [hd,one_mul]
    have hh := amplitude_energy_quadratic C (total_margins hC) w
    linarith
  rw [hpoly] at ht
  have heq : (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
      (amplitudeTest (q n) (y n) (x n))-relaxedMinimum (q n))) =ᶠ[l]
      (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
        (amplitudeTest (q n) (y n) (x n))-evaluate (mergedTensor (B n)) (y n))) := by
    filter_upwards [he] with n hen
    rw [hen]
  exact (tendsto_congr' heq).mpr ht

theorem centered_amplitude_energy_bound (C : Weights) (δ w : Potential) (hw : centered w)
    {R : ℝ} (hR : EnergyBound C δ R) :
    -(scalarSlope/16)*dot δ w-quadratic C w/32≤gamma*R := by
  let p : Potential := (-1/scalarSlope) • w
  have hp : centered p := centered_smul _ hw
  have he : -scalarSlope • p=w := by
    dsimp only [p]
    rw [smul_smul]
    norm_num [scalarSlope]
  have h := amplitude_energy_rescaling C δ p
  rw [he] at h
  rw [h]
  exact mul_le_mul_of_nonneg_left (hR p hp) gamma_positive.le

/-- The true norm-gap value converges along any convergent sequence of
    actual maximizer amplitudes. Positivity is not needed for this identity;
    it is used separately to derive amplitude compactness. -/
theorem actual_maximizer_gap_amplitude_limit (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : Weights) (hC : Feasible C) (δ w : Potential) (p : ℕ → Potential)
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) atTop (𝓝 (mergedTensor C e)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i)))
    (hp : ∀ᶠ n in atTop, p n∈unitDomain ∧ evaluate (mergedTensor (B n)) (p n)=norm (mergedTensor (B n)))
    (hx : ∀ r i, Tendsto (fun n => scaledRelativeAmplitude (q n)
      (normalizedReference (scalarParameter (q n))) (p n) r i) atTop (𝓝 (w r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))) atTop
      (𝓝 (-(scalarSlope/16)*dot δ w-quadratic C w/32)) := by
  let x : ℕ → Potential := fun n => scaledRelativeAmplitude (q n) (normalizedReference (scalarParameter (q n))) (p n)
  have he : ∀ᶠ n in atTop, amplitudeTest (q n) (normalizedReference (scalarParameter (q n))) (x n)=p n := by
    filter_upwards [hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hqn
    exact scaled_relative_amplitude_reconstruct _ (by omega) _ _
      (normalized_reference_positive (scalar_parameter_small_bounds _ hqn).1)
  have hunit : ∀ᶠ n in atTop, amplitudeTest (q n) (normalizedReference (scalarParameter (q n))) (x n)∈unitDomain := by
    filter_upwards [he,hp] with n hen hpn
    rw [hen]
    exact hpn.1
  have hv := central_unit_amplitude_value_limit q hq B C hC δ w x hs hm hlim hδ hunit hx
  have heq : (fun n => (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))) =ᶠ[atTop]
      (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
        (amplitudeTest (q n) (normalizedReference (scalarParameter (q n))) (x n))-relaxedMinimum (q n))) := by
    filter_upwards [he,hp] with n hen hpn
    rw [hen,hpn.2]
  exact (tendsto_congr' heq).mpr hv

end DegreeSix.Tensor
