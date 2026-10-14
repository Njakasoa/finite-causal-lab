import DegreeSix.TensorCentralWeighted
import DegreeSix.TensorAMGMTangent

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def centralResidual (q t : ℝ) (B : Weights) : Potential := fun r i =>
  (t-t^2)*(Coupling.margin B 0 r i-relaxedDegree q r i)/
    (3*(referenceProfile t r i)^3)

theorem stationary_central_coefficient (q : ℝ) (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 1 ≤ t) (hS : scalarStationarity q t=0) (r : Fin 3) (i : Labels) :
    margin (weightedTensor (mergedTensor B) (normalizedReference t)) r i/
      (3*(normalizedReference t r i)^3)=scalarQuotient q t/3+centralResidual q t B r i := by
  have ht0 : 0 ≤ t := by linarith
  rw [stationary_central_margin q B hB htotal ht0 hS,normalized_reference_cube ht0]
  unfold centralResidual
  have hd := ne_of_gt (scalar_denominator_positive ht0)
  have hv := ne_of_gt (reference_profile_positive (by linarith : 0<t) r i)
  field_simp

/-- The first-layer degree error is the only residual coefficient of the
    exact AM-GM tangent on the closed unit domain. -/
theorem central_tangent_exact (q : ℝ) (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 1 ≤ t) (hS : scalarStationarity q t=0)
    {p : Potential} (hp : p ∈ unitDomain) :
    amgmTangent (mergedTensor B) (normalizedReference t) p=scalarQuotient q t+
      ∑ r, ∑ i, centralResidual q t B r i*cubicDisplacement p (normalizedReference t) r i := by
  rw [amgm_tangent_displacement_identity _ _ _ (normalized_reference_positive ht),
    evaluate_central_reference q B hB htotal (by linarith : 0≤t)]
  simp_rw [stationary_central_coefficient q B hB htotal ht hS]
  have hz : (∑ r, ∑ i, cubicDisplacement p (normalizedReference t) r i)=0 := by
    simp only [cubicDisplacement,Finset.sum_sub_distrib,unit_cube_sum hp,
      unit_cube_sum (normalized_reference_mem ht),sub_self]
  simp only [add_mul,Finset.sum_add_distrib,← Finset.mul_sum,hz,mul_zero,zero_add]

/-- Uniform residual bound, with every sign, parameter and degree-error
    assumption explicit. No stationarity is needed for this estimate. -/
theorem central_residual_bound {q t R : ℝ} (hq : 0 < q) (ht : 1 ≤ t) (htu : t ≤ 2)
    (hdiff : t-1 ≤ 1/q) (hR : 0 ≤ R) (B : Weights)
    (hdegree : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i| ≤ R)
    (r : Fin 3) (i : Labels) : |centralResidual q t B r i| ≤ 2*R/(3*q) := by
  have ht0 : 0 ≤ t := by linarith
  have hdiff0 : 0 ≤ t-1 := by linarith
  have hab : |t-t^2| ≤ 2/q := by
    rw [abs_of_nonpos (by nlinarith : t-t^2 ≤ 0)]
    have hm := mul_le_mul_of_nonneg_left hdiff ht0
    rw [mul_one_div] at hm
    have htuq := div_le_div_of_nonneg_right htu hq.le
    nlinarith only [hm,htuq]
  have hv : 1 ≤ referenceProfile t r i := one_le_pow₀ ht
  have hv3 : 1 ≤ (referenceProfile t r i)^3 := one_le_pow₀ hv
  have hden : 0 < 3*(referenceProfile t r i)^3 := by positivity
  unfold centralResidual
  rw [abs_div,abs_mul,abs_of_pos hden]
  calc
    _ ≤ (2/q)*R/(3*(referenceProfile t r i)^3) :=
      div_le_div_of_nonneg_right (mul_le_mul hab (hdegree r i) (abs_nonneg _) (by positivity)) hden.le
    _ ≤ (2/q)*R/3 :=
      div_le_div_of_nonneg_left (by positivity) (by norm_num) (by linarith)
    _ = 2*R/(3*q) := by ring

end DegreeSix.Tensor
