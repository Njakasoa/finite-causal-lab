import DegreeSix.TensorAmplitudeTestNormalization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem amplitude_pair_tensor_div (C : RealTensor) (w : Potential) (q : ℝ) :
    amplitudePair (fun e => C e/q) w=amplitudePair C w/q := by
  simp only [amplitudePair,div_mul_eq_mul_div,Finset.sum_div]

theorem amplitude_evaluate_tensor_div (C : RealTensor) (w : Potential) (q : ℝ) :
    evaluate (fun e => C e/q) w=evaluate C w/q := by
  simp only [evaluate,div_mul_eq_mul_div,Finset.sum_div]

theorem centered_amplitude_residual_dot (A : RealTensor) (y w : Potential)
    (hc : ∀ r, (∑ i, (y r i)^3*w r i)=0) :
    dot (amplitudeResidual A y (evaluate A y)) w=dot (margin (weightedTensor A y)) w := by
  simp only [dot,amplitudeResidual,sub_mul,Finset.sum_sub_distrib,mul_assoc,
    ← Finset.mul_sum,hc,mul_zero,sub_zero]

/-- Exact rescaled value of the unnormalized test. The last term is the
    explicit cubic remainder, with a factor q^-2 after scaling. -/
theorem scaled_amplitude_test_value (q : ℕ) (hq : 0 < q) (A : RealTensor) (y w : Potential)
    (hc : ∀ r, (∑ i, (y r i)^3*w r i)=0) :
    (q : ℝ)^3*(evaluate A (amplitudeTest q y w)-evaluate A y)=
      dot (fun r i => (q : ℝ)*amplitudeResidual A y (evaluate A y) r i) w+
      amplitudePair (fun e => weightedTensor A y e/(q : ℝ)) w+
      ((q : ℝ)⁻¹)^2*evaluate (fun e => weightedTensor A y e/(q : ℝ)) w := by
  rw [amplitudeTest,evaluate_scaled_amplitude,← centered_amplitude_residual_dot A y w hc,
    amplitude_pair_tensor_div,amplitude_evaluate_tensor_div]
  have hd : dot (fun r i => (q : ℝ)*amplitudeResidual A y (evaluate A y) r i) w=
      (q : ℝ)*dot (amplitudeResidual A y (evaluate A y)) w := by
    simp only [dot,mul_assoc,← Finset.mul_sum]
  rw [hd]
  have hn : (q : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hq)
  field_simp
  <;> ring

theorem scaled_amplitude_test_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (y w : ι → Potential)
    (D : RealTensor) (g x : Potential)
    (hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0)
    (hD : ∀ e, Tendsto (fun n => weightedTensor (A n) (y n) e/(q n : ℝ)) l (𝓝 (D e)))
    (hg : ∀ r i, Tendsto (fun n => (q n : ℝ)*amplitudeResidual (A n) (y n)
      (evaluate (A n) (y n)) r i) l (𝓝 (g r i)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(evaluate (A n) (amplitudeTest (q n) (y n) (w n))-
      evaluate (A n) (y n))) l (𝓝 (dot g x+amplitudePair D x)) := by
  have he : (fun n => (q n : ℝ)^3*(evaluate (A n) (amplitudeTest (q n) (y n) (w n))-
      evaluate (A n) (y n))) =ᶠ[l]
      (fun n => dot (fun r i => (q n : ℝ)*amplitudeResidual (A n) (y n)
        (evaluate (A n) (y n)) r i) (w n)+
        amplitudePair (fun e => weightedTensor (A n) (y n) e/(q n : ℝ)) (w n)+
        ((q n : ℝ)⁻¹)^2*evaluate (fun e => weightedTensor (A n) (y n) e/(q n : ℝ)) (w n)) := by
    filter_upwards [hc,hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hcn hqn
    exact scaled_amplitude_test_value (q n) (by omega) (A n) (y n) (w n) hcn
  have hL := potential_dot_limit _ w g x hg hw
  have hP := amplitude_pair_limit _ w D x hD hw
  have hT := amplitude_cubic_evaluation_limit _ w D x hD hw
  have hi := inverse_natural_sequence_limit q hq
  apply (tendsto_congr' he).mpr
  simpa only [zero_pow (by decide : (2 : ℕ) ≠ 0),zero_mul,add_zero] using
    (hL.add hP).add ((hi.pow 2).mul hT)

theorem normalized_amplitude_test_value (q : ℕ) (hq : 0 < q)
    (A : RealTensor) (y w : Potential) :
    (q : ℝ)^3*(evaluate A (normalizedAmplitudeTest q y w)-evaluate A y)=
      amplitudeTestNormalizer q y w*((q : ℝ)^3*(evaluate A (amplitudeTest q y w)-evaluate A y))+
      ((q : ℝ)^4*(amplitudeTestNormalizer q y w-1))*(evaluate A y/(q : ℝ)) := by
  rw [normalizedAmplitudeTest,evaluate_normalize_profile]
  change (q : ℝ)^3*(amplitudeTestNormalizer q y w*evaluate A (amplitudeTest q y w)-evaluate A y)=_
  have hn : (q : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hq)
  field_simp
  <;> ring

/-- Limit of the actual normalized tensor test. All analytic assumptions
    concern cells, reference cubes and residuals; its value limit, admissibility
    and domination by the tensor norm are derived. Singular cell limits allowed. -/
theorem normalized_amplitude_test_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (y w : ι → Potential)
    (D : RealTensor) (g β x : Potential) (value : ℝ)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain)
    (hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hD : ∀ e, Tendsto (fun n => weightedTensor (A n) (y n) e/(q n : ℝ)) l (𝓝 (D e)))
    (hg : ∀ r i, Tendsto (fun n => (q n : ℝ)*amplitudeResidual (A n) (y n)
      (evaluate (A n) (y n)) r i) l (𝓝 (g r i)))
    (hv : Tendsto (fun n => evaluate (A n) (y n)/(q n : ℝ)) l (𝓝 value))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(evaluate (A n) (normalizedAmplitudeTest (q n) (y n) (w n))-
      evaluate (A n) (y n))) l
      (𝓝 (dot g x+amplitudePair D x-value*(∑ r, weightedSquare (β r) (x r)))) := by
  have hN := amplitude_test_normalizer_limits q hq y w β x hy hc hβ hw
  have hV := scaled_amplitude_test_limit q hq A y w D g x hc hD hg hw
  have he : (fun n => (q n : ℝ)^3*(evaluate (A n) (normalizedAmplitudeTest (q n) (y n) (w n))-
      evaluate (A n) (y n))) =ᶠ[l]
      (fun n => amplitudeTestNormalizer (q n) (y n) (w n)*
        ((q n : ℝ)^3*(evaluate (A n) (amplitudeTest (q n) (y n) (w n))-evaluate (A n) (y n)))+
        ((q n : ℝ)^4*(amplitudeTestNormalizer (q n) (y n) (w n)-1))*
          (evaluate (A n) (y n)/(q n : ℝ))) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hqn
    exact normalized_amplitude_test_value (q n) (by omega) (A n) (y n) (w n)
  apply (tendsto_congr' he).mpr
  convert (hN.1.mul hV).add (hN.2.mul hv) using 1
  ring

theorem normalized_amplitude_test_dominated {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (y w : ι → Potential)
    (β x : Potential) (hy : ∀ᶠ n in l, y n ∈ unitDomain)
    (hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    ∀ᶠ n in l, (q n : ℝ)^3*(evaluate (A n) (normalizedAmplitudeTest (q n) (y n) (w n))-
      evaluate (A n) (y n)) ≤ (q n : ℝ)^3*(norm (A n)-evaluate (A n) (y n)) := by
  filter_upwards [normalized_amplitude_test_mem q hq y w β x hy hc hβ hw] with n hn
  exact mul_le_mul_of_nonneg_left (sub_le_sub_right (evaluate_le_norm (A n) hn) _)
    (pow_nonneg (Nat.cast_nonneg _) 3)

end DegreeSix.Tensor
