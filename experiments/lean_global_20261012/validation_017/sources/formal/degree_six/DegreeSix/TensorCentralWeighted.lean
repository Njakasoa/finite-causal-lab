import DegreeSix.TensorReferenceCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.Balancing

theorem weighted_central_layers (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    {t : ℝ} (ht : 0 ≤ t) :
    weightedTensor (mergedTensor B) (normalizedReference t)=
      mergedTensor (fun l i j k => t^(l.val+1)/scalarDenominator t*B l i j k) := by
  funext e
  unfold weightedTensor mergedTensor
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro l _
  by_cases hc : allowed l e.1 e.2.1 e.2.2
  · rw [normalized_reference_product ht, (allowed_high_iff l e).mp hc]
    ring
  · simp only [hB l _ _ _ hc,mul_zero,zero_mul]

theorem weighted_central_margin (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    {t : ℝ} (ht : 0 ≤ t) (r : Fin 3) (i : Labels) :
    margin (weightedTensor (mergedTensor B) (normalizedReference t)) r i=
      (t*Coupling.margin B 0 r i+t^2*Coupling.margin B 1 r i)/scalarDenominator t := by
  rw [weighted_central_layers B hB ht,merged_tensor_margin,margin_layer_smul,margin_layer_smul]
  norm_num
  ring

theorem central_second_layer_mass (q : ℝ) (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i) :
    layerMass B 1=14*q+20 := by
  have hm : layerMass B 0+layerMass B 1=16*q+10 := by
    rw [← layer_mode_mass B 0 0,← layer_mode_mass B 1 0,← Finset.sum_add_distrib]
    simp only [htotal,Finset.sum_add_distrib,high_indicator_real_sum,
      Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,Nat.cast_ofNat]
  linarith [central_first_layer_mass q B hB htotal]

/-- The reference test has the exact scalar value for every central
    balanced tensor, regardless of symmetry or its first-layer degrees. -/
theorem evaluate_central_reference (q : ℝ) (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 0 ≤ t) :
    evaluate (mergedTensor B) (normalizedReference t)=scalarQuotient q t := by
  calc
    _ = mass (weightedTensor (mergedTensor B) (normalizedReference t)) := rfl
    _ = ∑ i, margin (weightedTensor (mergedTensor B) (normalizedReference t)) 0 i :=
      (sum_margins _ 0).symm
    _ = (t*layerMass B 0+t^2*layerMass B 1)/scalarDenominator t := by
      simp only [weighted_central_margin B hB ht,← Finset.sum_div,
        Finset.sum_add_distrib,← Finset.mul_sum,layer_mode_mass]
    _ = scalarQuotient q t := by
      rw [central_first_layer_mass q B hB htotal,central_second_layer_mass q B hB htotal]
      unfold scalarQuotient scalarNumerator
      ring

theorem normalized_reference_cube {t : ℝ} (ht : 0 ≤ t) (r : Fin 3) (i : Labels) :
    (normalizedReference t r i)^3=(referenceProfile t r i)^3/scalarDenominator t := by
  simp only [normalizedReference,twoLevelProfile,referenceProfile,mul_pow,cube_normalizer_cube ht]
  ring

theorem stationary_central_margin (q : ℝ) (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=q+highIndicator r i)
    {t : ℝ} (ht : 0 ≤ t) (hS : scalarStationarity q t=0) (r : Fin 3) (i : Labels) :
    margin (weightedTensor (mergedTensor B) (normalizedReference t)) r i=
      scalarQuotient q t*(normalizedReference t r i)^3+
      (t-t^2)*(Coupling.margin B 0 r i-relaxedDegree q r i)/scalarDenominator t := by
  rw [weighted_central_margin B hB ht,normalized_reference_cube ht]
  have h := stationary_reference_margin ht hS r i
  rw [weighted_reference_margin] at h
  have hd := htotal r i
  field_simp [ne_of_gt (scalar_denominator_positive ht)]
  have hm := congrArg (fun x : ℝ => t^2*x) hd
  nlinarith only [h,hm]

end DegreeSix.Tensor
