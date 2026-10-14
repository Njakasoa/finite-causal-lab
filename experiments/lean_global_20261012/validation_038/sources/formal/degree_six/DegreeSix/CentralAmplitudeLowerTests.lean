import DegreeSix.TensorAmplitudeTestLimit
import DegreeSix.ReferenceAmplitudeLimits
import DegreeSix.AmplitudeEnergyPolynomial

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

def referenceAmplitudeTest (q : ℕ) (x : Potential) : Potential :=
  normalizedAmplitudeTest q (normalizedReference (scalarParameter q))
    (weightedCenteredAmplitude (normalizedReference (scalarParameter q)) x)

theorem central_reference_value (q : ℕ) (hq : 6 ≤ q) (B : Weights)
    (hs : ∀ a i j k, ¬allowed a i j k → B a i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i) :
    evaluate (mergedTensor B) (normalizedReference (scalarParameter q))=relaxedMinimum q := by
  rw [evaluate_central_reference q B hs hm
    (by linarith [(scalar_parameter_spec q hq).1] : 0 ≤ scalarParameter q),
    relaxed_minimum_eq_scalar q hq]
  rfl

theorem reference_amplitude_test_admissible {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (x : Potential) (hx : centered x) :
    ∀ᶠ n in l, referenceAmplitudeTest (q n) x ∈ unitDomain := by
  let y : ι → Potential := fun n => normalizedReference (scalarParameter (q n))
  let w : ι → Potential := fun n => weightedCenteredAmplitude (y n) x
  have hy : ∀ᶠ n in l, y n ∈ unitDomain := by
    filter_upwards [hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hqn
    exact normalized_reference_mem (scalar_parameter_small_bounds (q n) hqn).1
  have hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0 := by
    filter_upwards [hy] with n hyn
    exact weighted_centered_amplitude_mean (y n) x hyn
  have hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (1/16 : ℝ)) :=
    fun r i => (reference_cube_limit r i).comp hq
  have hw := weighted_centered_amplitude_limit y x hx hβ
  exact normalized_amplitude_test_mem q hq y w (fun _ _ => 1/16) x hy hc hβ hw

/-- The real norm tests are constructed. Their asymptotic values follow
    from central balance and cell/profile convergence, without Taylor-test
    limits or norm domination being assumed. Zero limiting cells allowed. -/
theorem central_amplitude_test_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights)
    (hC : Feasible C) (δ x : Potential) (hx : centered x)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n)) (referenceAmplitudeTest (q n) x)-
      relaxedMinimum (q n))) l (𝓝 (-(scalarSlope/16)*dot δ x-quadratic C x/32)) := by
  let y : ι → Potential := fun n => normalizedReference (scalarParameter (q n))
  let w : ι → Potential := fun n => weightedCenteredAmplitude (y n) x
  have hy : ∀ᶠ n in l, y n ∈ unitDomain := by
    filter_upwards [hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hqn
    exact normalized_reference_mem (scalar_parameter_small_bounds (q n) hqn).1
  have hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0 := by
    filter_upwards [hy] with n hyn
    exact weighted_centered_amplitude_mean (y n) x hyn
  have hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (1/16 : ℝ)) :=
    fun r i => (reference_cube_limit r i).comp hq
  have hw := weighted_centered_amplitude_limit y x hx hβ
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
  have ht := normalized_amplitude_test_limit q hq (fun n => mergedTensor (B n)) y w
    (fun e => mergedTensor C e/16) (fun r i => -(scalarSlope/16)*δ r i)
    (fun _ _ => 1/16) x 1 hy hc hβ hD hg hv hw
  have hd : dot (fun r i => -(scalarSlope/16)*δ r i) x=-(scalarSlope/16)*dot δ x := by
    simp only [dot,mul_assoc,← Finset.mul_sum]
  have hpoly : dot (fun r i => -(scalarSlope/16)*δ r i) x+
      amplitudePair (fun e => mergedTensor C e/16) x-
      1*(∑ r, weightedSquare (fun _ => (1/16 : ℝ)) (x r))=
        -(scalarSlope/16)*dot δ x-quadratic C x/32 := by
    rw [hd,one_mul]
    have hquad := amplitude_energy_quadratic C (total_margins hC) x
    linarith
  rw [hpoly] at ht
  have heq : (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n)) (referenceAmplitudeTest (q n) x)-
      relaxedMinimum (q n))) =ᶠ[l] (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
        (normalizedAmplitudeTest (q n) (y n) (w n))-evaluate (mergedTensor (B n)) (y n))) := by
    filter_upwards [he] with n hen
    rw [hen]
    rfl
  exact (tendsto_congr' heq).mpr ht

theorem central_variational_test_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights)
    (hC : Feasible C) (δ p : Potential) (hp : centered p)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
      (referenceAmplitudeTest (q n) (-scalarSlope • p))-relaxedMinimum (q n))) l
      (𝓝 (gamma*objective C δ p)) := by
  rw [← amplitude_energy_rescaling C δ p]
  exact central_amplitude_test_limit q hq B C hC δ (-scalarSlope • p)
    (centered_smul _ hp) hs hm hlim hδ

/-- Any finite cluster of the actual scaled tensor norm gap bounds the full
    EReal energy. No inverse or positive-cell hypothesis on the limit. -/
theorem central_sequence_cluster_energy_bound {ι : Type*} {l : Filter ι} [NeBot l]
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights)
    (hC : Feasible C) (δ : Potential)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) {L : ℝ}
    (hgap : Tendsto (fun n => (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))) l (𝓝 L)) :
    Coupling.energy C δ≤((L/gamma : ℝ) : EReal) := by
  apply cluster_energy_bound hgap C δ
    (fun p n => (q n : ℝ)^3*(evaluate (mergedTensor (B n))
      (referenceAmplitudeTest (q n) (-scalarSlope • p))-relaxedMinimum (q n)))
  · intro p hp
    exact central_variational_test_limit q hq B C hC δ p hp hs hm hlim hδ
  · intro p hp
    filter_upwards [reference_amplitude_test_admissible q hq (-scalarSlope • p) (centered_smul _ hp)] with n hn
    exact mul_le_mul_of_nonneg_left (sub_le_sub_right (evaluate_le_norm _ hn) _)
      (pow_nonneg (Nat.cast_nonneg _) 3)

end DegreeSix.Tensor
