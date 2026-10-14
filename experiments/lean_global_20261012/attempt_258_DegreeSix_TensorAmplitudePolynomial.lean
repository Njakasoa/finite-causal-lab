import DegreeSix.WeightedPerturbationAlgebra
import DegreeSix.TensorAMGMTangent

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def amplitudeProfile (y h : Potential) : Potential := fun r i => y r i*(1+h r i)

def amplitudePair (C : RealTensor) (h : Potential) : ℝ :=
  ∑ e, C e*(h 0 e.1*h 1 e.2.1+h 0 e.1*h 2 e.2.2+h 1 e.2.1*h 2 e.2.2)

def amplitudeSquare (y h : Potential) : ℝ := ∑ r, ∑ i, (y r i)^3*(h r i)^2

def amplitudeCube (y h : Potential) : ℝ := ∑ r, ∑ i, (y r i)^3*(h r i)^3

def amplitudeResidual (A : RealTensor) (y : Potential) (value : ℝ) : Potential :=
  fun r i => margin (weightedTensor A y) r i-value*(y r i)^3

def tensorGraphQuadratic (C : RealTensor) (h : Potential) : ℝ :=
  ∑ e, C e*((h 0 e.1-h 1 e.2.1)^2+(h 0 e.1-h 2 e.2.2)^2+
    (h 1 e.2.1-h 2 e.2.2)^2)

/-- Exact expansion in three independent amplitudes; no positivity,
    normalization or interior assumption is needed. -/
theorem evaluate_amplitude_polynomial (A : RealTensor) (y h : Potential) :
    evaluate A (amplitudeProfile y h)=evaluate A y+
      dot (margin (weightedTensor A y)) h+amplitudePair (weightedTensor A y) h+
      evaluate (weightedTensor A y) h := by
  rw [dot,all_margin_test]
  unfold evaluate amplitudePair amplitudeProfile weightedTensor
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  ring

theorem amplitude_pair_scaled (C : RealTensor) (h : Potential) (s : ℝ) :
    amplitudePair C (s • h)=s^2*amplitudePair C h := by
  unfold amplitudePair
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  simp only [Pi.smul_apply,smul_eq_mul]
  ring

theorem amplitude_evaluate_scaled (C : RealTensor) (h : Potential) (s : ℝ) :
    evaluate C (s • h)=s^3*evaluate C h := by
  unfold evaluate
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  simp only [Pi.smul_apply,smul_eq_mul]
  ring

theorem evaluate_scaled_amplitude (A : RealTensor) (y h : Potential) (s : ℝ) :
    evaluate A (amplitudeProfile y (s • h))=evaluate A y+
      s*dot (margin (weightedTensor A y)) h+s^2*amplitudePair (weightedTensor A y) h+
      s^3*evaluate (weightedTensor A y) h := by
  rw [evaluate_amplitude_polynomial,amplitude_pair_scaled,amplitude_evaluate_scaled,
    dot_smul_right]

theorem amplitude_mode_cube_expansion (y h : Potential) (r : Fin 3) :
    (∑ i, (amplitudeProfile y h r i)^3)=(∑ i, (y r i)^3)+
      3*(∑ i, (y r i)^3*h r i)+3*(∑ i, (y r i)^3*(h r i)^2)+
      (∑ i, (y r i)^3*(h r i)^3) := by
  simp only [← Finset.mul_sum,← Finset.sum_add_distrib,amplitudeProfile]
  apply Finset.sum_congr rfl
  intro i _
  ring

/-- The exact normalization constraint, including zero coordinates. -/
theorem unit_amplitude_mean (y h : Potential) (hy : y ∈ unitDomain)
    (hp : amplitudeProfile y h ∈ unitDomain) (r : Fin 3) :
    (∑ i, (y r i)^3*h r i)=-(∑ i, (y r i)^3*(h r i)^2)-
      (∑ i, (y r i)^3*(h r i)^3)/3 := by
  have he := amplitude_mode_cube_expansion y h r
  rw [hy.2 r,hp.2 r] at he
  linarith

/-- Exact second-order formula with explicit cubic remainder, on the
    entire normalized domain. This is an identity, not a Taylor hypothesis. -/
theorem unit_amplitude_value_identity (A : RealTensor) (y h : Potential)
    (hy : y ∈ unitDomain) (hp : amplitudeProfile y h ∈ unitDomain) :
    evaluate A (amplitudeProfile y h)-evaluate A y=
      dot (amplitudeResidual A y (evaluate A y)) h+
      amplitudePair (weightedTensor A y) h-evaluate A y*amplitudeSquare y h+
      evaluate (weightedTensor A y) h-(evaluate A y/3)*amplitudeCube y h := by
  have hm : (∑ r, ∑ i, (y r i)^3*h r i)=
      -amplitudeSquare y h-amplitudeCube y h/3 := by
    simp only [unit_amplitude_mean y h hy hp,Finset.sum_sub_distrib,
      Finset.sum_neg_distrib,Finset.sum_div,amplitudeSquare,amplitudeCube]
  have hr : dot (amplitudeResidual A y (evaluate A y)) h=
      dot (margin (weightedTensor A y)) h-evaluate A y*(∑ r, ∑ i, (y r i)^3*h r i) := by
    simp only [dot,amplitudeResidual,sub_mul,Finset.sum_sub_distrib,
      mul_assoc,← Finset.mul_sum]
  rw [hm] at hr
  rw [evaluate_amplitude_polynomial]
  linarith

theorem tensor_graph_quadratic_identity (C : RealTensor) (h : Potential) :
    tensorGraphQuadratic C h=2*((∑ r, ∑ i, margin C r i*(h r i)^2)-amplitudePair C h) := by
  rw [all_margin_test C (fun r i => (h r i)^2)]
  unfold tensorGraphQuadratic amplitudePair
  simp only [Finset.sum_sub_distrib,Finset.mul_sum,← Finset.sum_sub_distrib]
  apply Finset.sum_congr rfl
  intro e _
  ring

theorem amplitude_scaled_cube_mass (y h : Potential) (hy : y ∈ unitDomain)
    (s : ℝ) (r : Fin 3) (hc : (∑ i, (y r i)^3*h r i)=0) :
    vectorCubeMass (amplitudeProfile y (s • h) r)=1+
      3*s^2*weightedSquare (fun i => (y r i)^3) (h r)+
      s^3*weightedThird (fun i => (y r i)^3) (h r) := by
  simp only [vectorCubeMass,amplitudeProfile,mul_pow,Pi.smul_apply,smul_eq_mul]
  exact weighted_cube_expansion _ _ _ (hy.2 r) hc

end DegreeSix.Tensor
