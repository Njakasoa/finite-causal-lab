import DegreeSix.UniformRoundingArithmetic
import DegreeSix.TensorRelaxationScalar
import DegreeSix.CentralIntegerConstruction

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling DegreeSix.Balancing

def floorCounts (q : ℕ) (l : Fin 2) : ℕ :=
  if l=0 then roundFloorLow q else roundFloorHigh q

def floorWeights (q : ℕ) : Weights := fun l i j k =>
  if allowed l i j k then (floorCounts q l : ℝ) else 0

def floorTensor (q : ℕ) : IntegerTensor := fun e =>
  ∑ l : Fin 2, if allowed l e.1 e.2.1 e.2.2 then floorCounts q l else 0

theorem uniform_natural_degree_sum (L H : ℕ) (t : Fin 3) :
    (∑ i : Labels, if physicalSide t i=0 then L else H)=6*L+10*H := by
  have h := Partitions.sum_counts (physicalSide t) (fun b => if b=0 then (L : ℝ) else H)
  rw [Fin.sum_univ_two,(physical_side_counts t).1,(physical_side_counts t).2] at h
  norm_num only [Fin.zero_eta,Fin.isValue,ite_true,Fin.reduceEq,ite_false] at h
  exact_mod_cast h.symm

theorem uniform_natural_high_sum (L H : ℕ) (t : Fin 3) :
    (∑ i : Labels, if physicalSide t i=1 then
      (if physicalSide t i=0 then L else H) else 0)=10*H := by
  have he (i : Labels) :
      (if physicalSide t i=1 then (if physicalSide t i=0 then L else H) else 0)=
        H*(if physicalSide t i=1 then (1 : ℕ) else 0) := by
    by_cases h : physicalSide t i=1 <;> simp [h]
  simp only [he,← Finset.mul_sum,physical_high_natural_count]
  omega

theorem floor_cast_tensor (q : ℕ) : castTensor (floorTensor q)=mergedTensor (floorWeights q) := by
  funext e
  simp only [castTensor,floorTensor,mergedTensor,floorWeights,Nat.cast_sum,
    Nat.cast_ite,Nat.cast_zero]

theorem floor_weights_scalar (q : ℕ) : floorWeights q=
    fun l i j k => (if l=0 then 540*(roundFloorLow q : ℝ) else
      (900/7)*(roundFloorHigh q : ℝ))*uniformCoupling l i j k := by
  funext l i j k
  change (if allowed l i j k then (floorCounts q l : ℝ) else 0)=
    (if l=0 then 540*(roundFloorLow q : ℝ) else (900/7)*(roundFloorHigh q : ℝ))*
      (if allowed l i j k then (if l=0 then 1/540 else 7/900) else 0)
  by_cases ha : allowed l i j k
  · simp only [ha,ite_true]
    fin_cases l <;> norm_num [floorCounts] <;> ring
  · simp only [ha,ite_false,mul_zero]

theorem floor_layer_margin (q : ℕ) (l : Fin 2) (t : Fin 3) (i : Labels) :
    Coupling.margin (floorWeights q) l t i=
      if physicalSide t i=0 then
        (if l=0 then 120*(roundFloorLow q : ℝ) else 100*(roundFloorHigh q : ℝ))
      else (if l=0 then 36*(roundFloorLow q : ℝ) else 120*(roundFloorHigh q : ℝ)) := by
  rw [floor_weights_scalar,margin_layer_smul,uniform_margins]
  unfold target physicalSide
  generalize category t i=c
  fin_cases l <;> fin_cases c <;> norm_num [categorySide,categoryTarget] <;> ring

theorem floor_total_margin (q : ℕ) (t : Fin 3) (i : Labels) :
    margin (castTensor (floorTensor q)) t i=
      ((if physicalSide t i=0 then 120*roundFloorLow q+100*roundFloorHigh q
        else 36*roundFloorLow q+120*roundFloorHigh q : ℕ) : ℝ) := by
  rw [floor_cast_tensor,merged_tensor_margin,floor_layer_margin,floor_layer_margin]
  by_cases h : physicalSide t i=0 <;> simp [h,Nat.cast_add,Nat.cast_mul]

theorem floor_mass (q : ℕ) : mass (castTensor (floorTensor q))=
    ((1080*roundFloorLow q+1800*roundFloorHigh q : ℕ) : ℝ) := by
  rw [← sum_margins _ 0]
  simp only [floor_total_margin,← Nat.cast_sum]
  rw [uniform_natural_degree_sum]
  push_cast
  ring

theorem floor_weights_nonnegative (q : ℕ) (l : Fin 2) (i j k : Labels) :
    0≤floorWeights q l i j k := by
  unfold floorWeights
  split <;> positivity

theorem floor_weights_supported (q : ℕ) (l : Fin 2) (i j k : Labels)
    (ha : ¬allowed l i j k) : floorWeights q l i j k=0 := by
  simp only [floorWeights,ha,ite_false]

/-- Natural floors lie below the real reference, without requiring any
    individual reference degree to be integral. -/
theorem floor_below_reference (q : ℕ) (hq : 5≤q)
    (l : Fin 2) (i j k : Labels) : floorWeights q l i j k≤referenceLayers q l i j k := by
  have h0 : 1080*roundFloorLow q+10≤2*q := by unfold roundFloorLow; omega
  have h1 : 1800*roundFloorHigh q≤14*q+20 := by unfold roundFloorHigh; omega
  have h0r : 1080*(roundFloorLow q : ℝ)+10≤2*(q : ℝ) := by exact_mod_cast h0
  have h1r : 1800*(roundFloorHigh q : ℝ)≤14*(q : ℝ)+20 := by exact_mod_cast h1
  by_cases ha : allowed l i j k
  · have hu := uniform_integer_increment l i j k ha
    unfold floorWeights referenceLayers
    rw [ite_eq_left ha]
    fin_cases l
    · norm_num only [Fin.zero_eta,Fin.isValue,ite_true] at hu ⊢
      have he : uniformCoupling 0 i j k=1/540 := by linarith
      rw [he]
      norm_num only [floorCounts,ite_true]
      linarith
    · norm_num only [Fin.isValue,Fin.reduceEq,ite_false] at hu ⊢
      have he : uniformCoupling 1 i j k=7/900 := by linarith
      rw [he]
      norm_num only [floorCounts,Fin.reduceEq,ite_false]
      linarith
  · simp only [floor_weights_supported q l i j k ha,referenceLayers,
      uniform_supported l i j k ha,mul_zero,le_refl]

/-- Uniform positivity on every central cell, throughout q≥7200. -/
theorem floor_central_lower (q : ℕ) (hq : 7200≤q)
    (l : Fin 2) (i j k : Labels) (ha : allowed l i j k) :
    (q : ℝ)/7200≤floorWeights q l i j k := by
  have hp := rounding_floor_positive q hq
  unfold floorWeights
  rw [ite_eq_left ha,div_le_iff₀ (by norm_num : (0 : ℝ)<7200)]
  fin_cases l
  · norm_num only [floorCounts,ite_true]
    exact_mod_cast hp.1
  · norm_num only [floorCounts,Fin.reduceEq,ite_false]
    exact_mod_cast hp.2

end DegreeSix.Tensor
