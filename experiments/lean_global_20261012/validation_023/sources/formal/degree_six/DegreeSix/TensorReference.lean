import DegreeSix.TensorBounds
import DegreeSix.ProfileRegularization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- The real central reference tensor, retaining total margins q and q+1.
    Its first layer has mass2q-10 and its second layer mass14q+20. -/
def referenceLayers (q : ℝ) : Weights := fun l i j k =>
  (if l=0 then q-5 else q+10/7)*uniformCoupling l i j k

def referenceTensor (q : ℝ) : RealTensor := mergedTensor (referenceLayers q)

theorem reference_layer_margin (q : ℝ) (l : Fin 2) (t : Fin 3) (i : Labels) :
    Coupling.margin (referenceLayers q) l t i=
      (if l=0 then q-5 else q+10/7)*target l t i := by
  have h : Coupling.margin (referenceLayers q) l t i=
      (if l=0 then q-5 else q+10/7)*Coupling.margin uniformCoupling l t i := by
    fin_cases t <;> simp [Coupling.margin,referenceLayers,Finset.mul_sum]
  rw [h,uniform_margins]

theorem reference_total_margin (q : ℝ) (t : Fin 3) (i : Labels) :
    Coupling.margin (referenceLayers q) 0 t i+Coupling.margin (referenceLayers q) 1 t i=
      q+highIndicator t i := by
  rw [reference_layer_margin,reference_layer_margin]
  unfold target highIndicator
  generalize category t i=c
  fin_cases c <;> norm_num [categoryTarget] <;> ring

theorem reference_first_margin (q : ℝ) (t : Fin 3) (i : Labels) :
    Coupling.margin (referenceLayers q) 0 t i=relaxedDegree q t i := by
  rw [reference_layer_margin]
  unfold target relaxedDegree
  generalize category t i=c
  fin_cases c <;> norm_num [categoryTarget] <;> ring

theorem reference_layer_mass (q : ℝ) (l : Fin 2) :
    DegreeSix.Balancing.layerMass (referenceLayers q) l=
      if l=0 then 2*q-10 else 14*q+20 := by
  have ht : (∑ i, target l 0 i)=if l=0 then (2 : ℝ) else 14 := by
    unfold target
    rw [← DegreeSix.Partitions.sum_counts (category 0) (categoryTarget l)]
    simp only [DegreeSix.Partitions.d6_population_count]
    fin_cases l <;> norm_num [Fin.sum_univ_succ,population,categoryTarget]
  rw [← DegreeSix.Balancing.layer_mode_mass (referenceLayers q) l 0]
  simp only [reference_layer_margin,← Finset.mul_sum,ht]
  fin_cases l <;> norm_num <;> ring

theorem reference_tensor_nonnegative {q : ℝ} (hq : 6≤q) :
    ∀ e, 0≤referenceTensor q e := by
  intro e
  unfold referenceTensor mergedTensor referenceLayers
  apply Finset.sum_nonneg
  intro l _
  apply mul_nonneg _ (uniform_nonneg l _ _ _)
  split <;> linarith

theorem reference_tensor_mass (q : ℝ) : mass (referenceTensor q)=16*q+10 :=
  merged_tensor_mass q (referenceLayers q) (reference_total_margin q)

theorem reference_tensor_mem_relaxed (q : ℕ) (hq : 6≤q) :
    referenceTensor q∈relaxedDomain q := by
  apply (relaxed_iff_integer_margins q _).mpr
  refine ⟨reference_tensor_nonnegative (by exact_mod_cast hq),?_,?_⟩
  · simpa only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat] using reference_tensor_mass q
  · intro t i
    refine ⟨q+highIndicator t i,?_⟩
    rw [referenceTensor,merged_tensor_margin,reference_total_margin,Nat.cast_add]

theorem reference_tensor_norm_bound {q : ℝ} (hq : 6≤q) : norm (referenceTensor q)≤q+1 := by
  apply norm_le_margin_bound (reference_tensor_nonnegative hq) (q+1)
  intro t i
  rw [referenceTensor,merged_tensor_margin,reference_total_margin]
  have h : (highIndicator t i : ℝ)≤1 := by
    unfold highIndicator
    split <;> norm_num
  linarith

/-- An upper bound for the actual relaxation minimum. The stronger identity
    with scalarReference is still a separate obligation. -/
theorem relaxed_minimum_upper (q : ℕ) (hq : 6≤q) : relaxedMinimum q≤(q : ℝ)+1 :=
  (relaxed_minimum_le q (reference_tensor_mem_relaxed q hq)).trans
    (reference_tensor_norm_bound (by exact_mod_cast hq))

end DegreeSix.Tensor
