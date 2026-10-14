import DegreeSix.TensorProbabilityCoordinates
import DegreeSix.TensorCentralResidual
import DegreeSix.ReferenceHessianLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.Balancing

/-- The exponent is an integer, including -2 at high vertices. -/
theorem central_residual_zpow (q : ℝ) {t : ℝ} (ht : 0<t) (B : Weights)
    (r : Fin 3) (i : Labels) :
    centralResidual q t B r i=(1-t)*t^(1-3*(highIndicator r i : ℤ))*
      (Coupling.margin B 0 r i-relaxedDegree q r i)/3 := by
  have hs : highIndicator r i=0 ∨ highIndicator r i=1 := by
    have h := high_indicator_binary r i
    omega
  rcases hs with hs | hs
  · norm_num [centralResidual,referenceProfile,hs]
    ring_nf
    simp
  · norm_num [centralResidual,referenceProfile,hs,zpow_neg]
    field_simp [ne_of_gt ht]

theorem central_reference_coordinate (q : ℝ) (B : Weights)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 1≤t) (hS : scalarStationarity q t=0) (r : Fin 3) (i : Labels) :
    fderiv ℝ (probabilityObjective (mergedTensor B))
      (cubeCoordinates (normalizedReference t)) (coordinateBasis r i)=
      scalarQuotient q t/3+centralResidual q t B r i := by
  rw [probability_coordinate_on_cubes _ (normalized_reference_positive ht)]
  exact stationary_central_coefficient q B hs hm ht hS r i

theorem central_reference_gradient (q : ℝ) (B : Weights)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 1≤t) (hS : scalarStationarity q t=0) (z : Potential) :
    fderiv ℝ (probabilityObjective (mergedTensor B))
      (cubeCoordinates (normalizedReference t)) z=
      scalarQuotient q t/3*(∑ r, ∑ i, z r i)+dot (centralResidual q t B) z := by
  rw [probability_first_on_cubes _ (normalized_reference_positive ht)]
  simp_rw [stationary_central_coefficient q B hs hm ht hS]
  simp only [dot,add_mul,Finset.sum_add_distrib,← Finset.mul_sum]

theorem central_reference_centered_gradient (q : ℝ) (B : Weights)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 1≤t) (hS : scalarStationarity q t=0)
    (z : Potential) (hz : centered z) :
    fderiv ℝ (probabilityObjective (mergedTensor B))
      (cubeCoordinates (normalizedReference t)) z=dot (centralResidual q t B) z := by
  rw [central_reference_gradient q B hs hm ht hS]
  have hzero : (∑ r, ∑ i, z r i)=0 := Finset.sum_eq_zero (fun r _ => hz r)
  rw [hzero,mul_zero,zero_add]

theorem central_reference_residual_coordinate (q : ℝ) (B : Weights)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 1≤t) (hS : scalarStationarity q t=0) (r : Fin 3) (i : Labels) :
    fderiv ℝ (probabilityObjective (mergedTensor B))
      (cubeCoordinates (normalizedReference t)) (coordinateBasis r i)-scalarQuotient q t/3=
      (1-t)*t^(1-3*(highIndicator r i : ℤ))*
        (Coupling.margin B 0 r i-relaxedDegree q r i)/3 := by
  rw [central_reference_coordinate q B hs hm ht hS]
  have he : scalarQuotient q t/3+centralResidual q t B r i-scalarQuotient q t/3=
      centralResidual q t B r i := by ring
  rw [he]
  exact central_residual_zpow q (by linarith) B r i

theorem reference_probability_coordinate (q : ℕ) (hq : 6≤q) (B : Weights)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    (r : Fin 3) (i : Labels) :
    fderiv ℝ (probabilityObjective (mergedTensor B)) (referenceProbability q) (coordinateBasis r i)=
      relaxedMinimum q/3+centralResidual q (scalarParameter q) B r i := by
  rw [referenceProbability,central_reference_coordinate q B hs hm
    (scalar_parameter_small_bounds q hq).1 (scalar_parameter_spec q hq).2.2]
  rw [relaxed_minimum_eq_scalar q hq]
  rfl

end DegreeSix.Tensor
