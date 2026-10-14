import DegreeSix.TensorAmplitudeTestLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem amplitude_square_scaled (y x : Potential) (s : ℝ) :
    amplitudeSquare y (s • x)=s^2*amplitudeSquare y x := by
  unfold amplitudeSquare
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro r _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp only [Pi.smul_apply,smul_eq_mul]
  ring

theorem amplitude_cube_scaled (y x : Potential) (s : ℝ) :
    amplitudeCube y (s • x)=s^3*amplitudeCube y x := by
  unfold amplitudeCube
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro r _
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  simp only [Pi.smul_apply,smul_eq_mul]
  ring

theorem weighted_third_scaled (β x : Labels → ℝ) (s : ℝ) :
    (∑ i, β i*(s*x i)^3)=s^3*weightedThird β x := by
  unfold weightedThird
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- Exact mean of an arbitrary normalized amplitude perturbation. The
    weighted mean is deduced from the cube constraint, not assumed zero. -/
theorem unit_scaled_amplitude_mean (y x : Potential) (hy : y ∈ unitDomain)
    {s : ℝ} (hs : s≠0) (hp : amplitudeProfile y (s • x) ∈ unitDomain) (r : Fin 3) :
    (∑ i, (y r i)^3*x r i)=-s*weightedSquare (fun i => (y r i)^3) (x r)-
      s^2*weightedThird (fun i => (y r i)^3) (x r)/3 := by
  have h := unit_amplitude_mean y (s • x) hy hp r
  simp only [Pi.smul_apply,smul_eq_mul] at h
  rw [weighted_square_scaled,weighted_third_scaled] at h
  have he : (∑ i, (y r i)^3*(s*x r i))=s*(∑ i, (y r i)^3*x r i) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro i _
    ring
  rw [he] at h
  apply (mul_left_cancel₀ hs)
  calc
    s*(∑ i, (y r i)^3*x r i) = _ := h
    _ = _ := by ring

/-- Exact rescaling of the true value on the normalized domain, for
    arbitrary amplitudes. The last summand is an explicit cubic remainder. -/
theorem scaled_unit_amplitude_value (q : ℕ) (hq : 0<q) (A : RealTensor) (y x : Potential)
    (hy : y ∈ unitDomain) (hp : amplitudeTest q y x ∈ unitDomain) :
    (q : ℝ)^3*(evaluate A (amplitudeTest q y x)-evaluate A y)=
      dot (fun r i => (q : ℝ)*amplitudeResidual A y (evaluate A y) r i) x+
      amplitudePair (fun e => weightedTensor A y e/(q : ℝ)) x-
      (evaluate A y/(q : ℝ))*amplitudeSquare y x+
      ((q : ℝ)⁻¹)^2*(evaluate (fun e => weightedTensor A y e/(q : ℝ)) x-
        (evaluate A y/(q : ℝ))/3*amplitudeCube y x) := by
  rw [amplitudeTest,unit_amplitude_value_identity A y _ hy hp,
    dot_smul_right,amplitude_pair_scaled,amplitude_square_scaled,
    amplitude_evaluate_scaled,amplitude_cube_scaled,
    amplitude_pair_tensor_div,amplitude_evaluate_tensor_div]
  have hd : dot (fun r i => (q : ℝ)*amplitudeResidual A y (evaluate A y) r i) x=
      (q : ℝ)*dot (amplitudeResidual A y (evaluate A y)) x := by
    simp only [dot,mul_assoc,← Finset.mul_sum]
  rw [hd]
  have hn : (q : ℝ)≠0 := by exact_mod_cast (ne_of_gt hq)
  field_simp
  ring

end DegreeSix.Tensor
