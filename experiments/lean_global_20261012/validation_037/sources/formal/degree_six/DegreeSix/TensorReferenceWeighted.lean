import DegreeSix.TensorWeightedNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def referenceProfile (t : ℝ) : Potential := fun r i => t^(highIndicator r i)

theorem reference_profile_positive {t : ℝ} (ht : 0<t) :
    ∀ r i, 0<referenceProfile t r i := fun r i => pow_pos ht (highIndicator r i)

theorem reference_layer_supported (q : ℝ) (l : Fin 2) (i j k : Labels)
    (h : ¬allowed l i j k) : referenceLayers q l i j k=0 := by
  unfold referenceLayers
  rw [uniform_supported l i j k h]
  ring

theorem reference_product_on_support (t : ℝ) (l : Fin 2) (i j k : Labels)
    (h : allowed l i j k) :
    referenceProfile t 0 i*referenceProfile t 1 j*referenceProfile t 2 k=t^(l.val+1) := by
  have hn : highIndicator 0 i+highIndicator 1 j+highIndicator 2 k=l.val+1 := by
    change (category 0 i).val/2+(category 1 j).val/2+(category 2 k).val/2=l.val+1 at h
    change (DegreeSix.Balancing.physicalSide 0 i).val+
      (DegreeSix.Balancing.physicalSide 1 j).val+
      (DegreeSix.Balancing.physicalSide 2 k).val=l.val+1 at h
    simpa only [← DegreeSix.Balancing.physical_side_indicator] using h
  simp only [referenceProfile,← pow_add,hn]

theorem weighted_reference_eq (q t : ℝ) :
    weightedTensor (referenceTensor q) (referenceProfile t)=
      mergedTensor (fun l i j k => t^(l.val+1)*referenceLayers q l i j k) := by
  funext e
  unfold weightedTensor referenceTensor mergedTensor
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro l _
  by_cases h : allowed l e.1 e.2.1 e.2.2
  · rw [reference_product_on_support t l _ _ _ h]
    ring
  · simp only [reference_layer_supported q l _ _ _ h,mul_zero,zero_mul]

theorem margin_layer_smul (B : Weights) (s : Fin 2 → ℝ)
    (l : Fin 2) (r : Fin 3) (i : Labels) :
    Coupling.margin (fun l i j k => s l*B l i j k) l r i=s l*Coupling.margin B l r i := by
  fin_cases r <;> simp [Coupling.margin,Finset.mul_sum]

theorem reference_second_margin (q : ℝ) (r : Fin 3) (i : Labels) :
    Coupling.margin (referenceLayers q) 1 r i=q+highIndicator r i-relaxedDegree q r i := by
  have h := reference_total_margin q r i
  rw [reference_first_margin] at h
  linarith

theorem weighted_reference_margin (q t : ℝ) (r : Fin 3) (i : Labels) :
    margin (weightedTensor (referenceTensor q) (referenceProfile t)) r i=
      t*relaxedDegree q r i+t^2*(q+highIndicator r i-relaxedDegree q r i) := by
  rw [weighted_reference_eq,merged_tensor_margin,margin_layer_smul,margin_layer_smul,
    reference_first_margin,reference_second_margin]
  norm_num

theorem stationary_low_margin {q t : ℝ} (ht : 0≤t) (hS : scalarStationarity q t=0) :
    t*((2*q-10)/9)+t^2*(q-(2*q-10)/9)=scalarQuotient q t := by
  unfold scalarQuotient
  apply (eq_div_iff (ne_of_gt (scalar_denominator_positive ht))).mpr
  calc
    _ = scalarNumerator q t-t*scalarStationarity q t/18 := by
      unfold scalarDenominator scalarNumerator scalarStationarity
      ring
    _ = _ := by rw [hS]; ring

theorem stationary_high_margin {q t : ℝ} (ht : 0≤t) (hS : scalarStationarity q t=0) :
    t*((q-5)/15)+t^2*(q+1-(q-5)/15)=scalarQuotient q t*t^3 := by
  rw [scalarQuotient,div_mul_eq_mul_div]
  apply (eq_div_iff (ne_of_gt (scalar_denominator_positive ht))).mpr
  calc
    _ = scalarNumerator q t*t^3+t*scalarStationarity q t/30 := by
      unfold scalarDenominator scalarNumerator scalarStationarity
      ring
    _ = _ := by rw [hS]; ring

theorem stationary_reference_margin {q t : ℝ} (ht : 0≤t) (hS : scalarStationarity q t=0)
    (r : Fin 3) (i : Labels) :
    margin (weightedTensor (referenceTensor q) (referenceProfile t)) r i=
      scalarQuotient q t*(referenceProfile t r i)^3 := by
  rw [weighted_reference_margin]
  by_cases hc : (category r i).val<2
  · simp only [relaxedDegree,highIndicator,referenceProfile,hc,ite_true,
      Nat.cast_zero,add_zero,pow_zero,one_pow,mul_one]
    exact stationary_low_margin ht hS
  · simp only [relaxedDegree,highIndicator,referenceProfile,hc,ite_false,
      Nat.cast_one,pow_one]
    exact stationary_high_margin ht hS

/-- The actual reference norm is at most the scalar value at its proved
    stationary parameter. All competitors in unitDomain remain independent. -/
theorem reference_norm_le_scalar {q t : ℝ} (hq : 6≤q) (ht : 0<t)
    (hS : scalarStationarity q t=0) : norm (referenceTensor q)≤scalarQuotient q t := by
  apply weighted_norm_le (reference_tensor_nonnegative hq) (referenceProfile t)
    (reference_profile_positive ht) (scalarQuotient q t)
  intro r i
  exact (stationary_reference_margin ht.le hS r i).le

end DegreeSix.Tensor
