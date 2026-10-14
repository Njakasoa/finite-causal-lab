import DegreeSix.UniformResidualRepair
import DegreeSix.UniformReferenceRemainder

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.Balancing

def roundedLayers (q : ℕ) (D : IntegerPlan) : Weights := floorWeights q+planTensor D
def roundedTensor (q : ℕ) (D : IntegerPlan) : IntegerTensor := floorTensor q+integerTensorOfPlan D

theorem rounded_cast_tensor (q : ℕ) (D : IntegerPlan) :
    castTensor (roundedTensor q D)=mergedTensor (roundedLayers q D) := by
  funext e
  change ((floorTensor q e+integerTensorOfPlan D e : ℕ) : ℝ)=_
  rw [Nat.cast_add]
  have h0 := congrFun (floor_cast_tensor q) e
  have h1 := congrFun (cast_tensor_of_plan D) e
  change (floorTensor q e : ℝ)=_ at h0
  change (integerTensorOfPlan D e : ℝ)=_ at h1
  rw [h0,h1]
  simp only [roundedLayers,mergedTensor,Pi.add_apply,Finset.sum_add_distrib]

theorem rounded_layers_integral (q : ℕ) (D : IntegerPlan) (l : Fin 2) (i j k : Labels) :
    ∃ n : ℕ, roundedLayers q D l i j k=(n : ℝ) := by
  classical
  obtain ⟨n,hn⟩ := planTensor_integral D l i j k
  by_cases ha : allowed l i j k
  · refine ⟨floorCounts q l+n,?_⟩
    simp only [roundedLayers,Pi.add_apply,floorWeights,ha,ite_true,hn,Nat.cast_add]
  · refine ⟨n,?_⟩
    simp only [roundedLayers,Pi.add_apply,floorWeights,ha,ite_false,zero_add,hn]

theorem rounded_layers_nonnegative (q : ℕ) (D : IntegerPlan) :
    ∀ l i j k, 0≤roundedLayers q D l i j k := by
  intro l i j k
  exact add_nonneg (floor_weights_nonnegative q l i j k) (planTensor_nonneg D l i j k)

theorem rounded_layers_supported (q : ℕ) (D : IntegerPlan) (hc : centralPlan D)
    (l : Fin 2) (i j k : Labels) (ha : ¬allowed l i j k) : roundedLayers q D l i j k=0 := by
  change floorWeights q l i j k+planTensor D l i j k=0
  rw [floor_weights_supported q l i j k ha,planTensor_supported hc l i j k ha,zero_add]

theorem floor_deficit_total (q : ℕ) (hq : 5≤q) (t : Fin 3) (i : Labels) :
    (if physicalSide t i=0 then 120*roundFloorLow q+100*roundFloorHigh q
      else 36*roundFloorLow q+120*roundFloorHigh q)+residualDegree q t i=
        q+highIndicator t i := by
  have hb := rounding_degree_bounds q hq
  rcases side_cases (physicalSide t i) with hs | hs
  · have hi : highIndicator t i=0 := by rw [← physical_side_indicator,hs]; rfl
    simp only [residualDegree,hs,ite_true,hi,add_zero,roundDeficitLow]
    exact Nat.add_sub_of_le hb.1
  · have hi : highIndicator t i=1 := by rw [← physical_side_indicator,hs]; rfl
    simp only [residualDegree,hs,Fin.reduceEq,ite_false,hi,roundDeficitHigh]
    exact Nat.add_sub_of_le hb.2

theorem rounded_total_margin (q : ℕ) (hq : 5≤q) (D : IntegerPlan)
    (hd : ∀ t i, integerMargin D 0 t i+integerMargin D 1 t i=residualDegree q t i)
    (t : Fin 3) (i : Labels) :
    Coupling.margin (roundedLayers q D) 0 t i+Coupling.margin (roundedLayers q D) 1 t i=
      (q : ℝ)+highIndicator t i := by
  have hf := floor_total_margin q t i
  rw [floor_cast_tensor,merged_tensor_margin] at hf
  have hD : Coupling.margin (planTensor D) 0 t i+Coupling.margin (planTensor D) 1 t i=
      (residualDegree q t i : ℝ) := by
    rw [planTensor_margin,planTensor_margin,← Nat.cast_add,hd]
  have he : ((if physicalSide t i=0 then 120*roundFloorLow q+100*roundFloorHigh q
      else 36*roundFloorLow q+120*roundFloorHigh q : ℕ) : ℝ)+
      (residualDegree q t i : ℝ)=(q : ℝ)+highIndicator t i := by
    exact_mod_cast floor_deficit_total q hq t i
  change Coupling.margin (floorWeights q+planTensor D) 0 t i+
    Coupling.margin (floorWeights q+planTensor D) 1 t i=_
  rw [Coupling.margin_add,Coupling.margin_add]
  linarith

theorem rounded_mem_integer_domain (q : ℕ) (hq : 5≤q) (D : IntegerPlan)
    (hd : ∀ t i, integerMargin D 0 t i+integerMargin D 1 t i=residualDegree q t i) :
    roundedTensor q D∈integerDomain q := by
  have hm := merged_tensor_mass q (roundedLayers q D) (rounded_total_margin q hq D hd)
  rw [← rounded_cast_tensor,cast_tensor_mass] at hm
  change (∑ e, roundedTensor q D e)=16*q+10
  exact_mod_cast hm

theorem rounded_central_lower (q : ℕ) (hq : 7200≤q) (D : IntegerPlan)
    (l : Fin 2) (i j k : Labels) (ha : allowed l i j k) :
    (q : ℝ)/7200≤roundedLayers q D l i j k := by
  have h0 := floor_central_lower q hq l i j k ha
  have h1 := planTensor_nonneg D l i j k
  change _≤floorWeights q l i j k+planTensor D l i j k
  linarith

theorem rounded_cell_error (q : ℕ) (hq : 5≤q) (D : IntegerPlan)
    (hm : mass (mergedTensor (planTensor D))=((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ))
    (e : Cell) : |castTensor (roundedTensor q D) e-referenceTensor q e|<2880 := by
  have hD0 := merged_nonnegative (planTensor_nonneg D) e
  have hR0 := merged_nonnegative (reference_remainder_nonnegative q hq) e
  have hD1 : mergedTensor (planTensor D) e≤((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ) := by
    rw [← hm]
    exact Finset.single_le_sum (fun a _ => merged_nonnegative (planTensor_nonneg D) a)
      (Finset.mem_univ e)
  have hR1 : mergedTensor (referenceRemainder q) e≤
      ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ) := by
    rw [← reference_remainder_mass q hq]
    exact Finset.single_le_sum (fun a _ => merged_nonnegative
      (reference_remainder_nonnegative q hq) a) (Finset.mem_univ e)
  have he : castTensor (roundedTensor q D) e-referenceTensor q e=
      mergedTensor (planTensor D) e-mergedTensor (referenceRemainder q) e := by
    rw [rounded_cast_tensor]
    simp only [roundedLayers,referenceRemainder,referenceTensor,mergedTensor,Pi.add_apply,
      Pi.sub_apply,Finset.sum_add_distrib,Finset.sum_sub_distrib]
    ring
  have hb : |castTensor (roundedTensor q D) e-referenceTensor q e|≤
      ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ) := by
    rw [he,abs_le]
    constructor <;> linarith
  have hlt : ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ)<2880 := by
    exact_mod_cast (rounding_residue_bounds q).2.2
  exact hb.trans_lt hlt

theorem rounded_degree_error (q : ℕ) (hq : 5≤q) (D : IntegerPlan)
    (hm : mass (mergedTensor (planTensor D))=((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ))
    (t : Fin 3) (i : Labels) :
    |Coupling.margin (roundedLayers q D) 0 t i-relaxedDegree q t i|<2880 := by
  have hD0 := weights_margin_nonnegative (planTensor_nonneg D) 0 t i
  have hD1 := weights_margin_le_mass (planTensor_nonneg D) 0 t i
  rw [hm] at hD1
  have hR0 := weights_margin_nonnegative (reference_remainder_nonnegative q hq) 0 t i
  have hR1 := weights_margin_le_mass (reference_remainder_nonnegative q hq) 0 t i
  rw [reference_remainder_mass q hq] at hR1
  have hr : Coupling.margin (referenceRemainder q) 0 t i=
      Coupling.margin (referenceLayers q) 0 t i-Coupling.margin (floorWeights q) 0 t i := by
    fin_cases t <;> simp [referenceRemainder,Coupling.margin,Pi.sub_apply,Finset.sum_sub_distrib]
  rw [reference_first_margin] at hr
  have ha : Coupling.margin (roundedLayers q D) 0 t i=
      Coupling.margin (floorWeights q) 0 t i+Coupling.margin (planTensor D) 0 t i :=
    Coupling.margin_add _ _ _ _ _
  have hb : |Coupling.margin (roundedLayers q D) 0 t i-relaxedDegree q t i|≤
      ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ) := by
    rw [abs_le]
    constructor <;> linarith
  have hlt : ((roundResidueLow q+roundResidueHigh q : ℕ) : ℝ)<2880 := by
    exact_mod_cast (rounding_residue_bounds q).2.2
  exact hb.trans_lt hlt

/-- The actual universal rounded tensor, with exact integer mass and margins,
    central support, uniform positivity and both errors needed for curvature.
    This theorem does not yet assert the q^-3 norm bound. -/
theorem exists_uniform_rounded_tensor (q : ℕ) (hq : 7200≤q) :
    ∃ A : IntegerTensor, A∈integerDomain q ∧ ∃ B : Weights,
      castTensor A=mergedTensor B ∧
      (∀ l i j k, ∃ n : ℕ, B l i j k=(n : ℝ)) ∧
      (∀ l i j k, 0≤B l i j k) ∧
      (∀ l i j k, ¬allowed l i j k → B l i j k=0) ∧
      (∀ t i, Coupling.margin B 0 t i+Coupling.margin B 1 t i=(q : ℝ)+highIndicator t i) ∧
      (∀ l i j k, allowed l i j k → (q : ℝ)/7200≤B l i j k) ∧
      (∀ e, |castTensor A e-referenceTensor q e|<2880) ∧
      (∀ t i, |Coupling.margin B 0 t i-relaxedDegree q t i|<2880) := by
  have hq5 : 5≤q := by omega
  obtain ⟨D,hc,hd,hm,_⟩ := exists_uniform_residual_repair q hq5
  exact ⟨roundedTensor q D,rounded_mem_integer_domain q hq5 D hd,roundedLayers q D,
    rounded_cast_tensor q D,rounded_layers_integral q D,rounded_layers_nonnegative q D,
    rounded_layers_supported q D hc,
    rounded_total_margin q hq5 D hd,rounded_central_lower q hq D,
    rounded_cell_error q hq5 D hm,rounded_degree_error q hq5 D hm⟩

end DegreeSix.Tensor
