import DegreeSix.TensorAMGMTangent

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling

theorem weighted_central_cell_lower {A : RealTensor} (hA : ∀ e, 0 ≤ A e)
    {a t : ℝ} (ha : 0 ≤ a) (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (hcentral : ∀ e, centralCell e → a ≤ A e) (e : Cell) (he : centralCell e) :
    a/32 ≤ weightedTensor A (normalizedReference t) e := by
  unfold weightedTensor
  calc
    a/32 = a*(1/32) := by ring
    _ ≤ _ := mul_le_mul (hcentral e he) (normalized_reference_product_lower ht hu e)
      (by norm_num) (hA e)

/-- Complete central support gives a quantitative AM-GM defect against
    every independent unit competitor, including all boundary profiles. -/
theorem weighted_global_defect_lower {A : RealTensor} (hA : ∀ e, 0 ≤ A e)
    {a t : ℝ} (ha : 0 ≤ a) (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (hcentral : ∀ e, centralCell e → a ≤ A e)
    {p : Potential} (hp : p ∈ unitDomain) :
    a/(32*2304)*centralGraphEnergy (ratioCharge p (normalizedReference t)) ≤
      amgmTangent A (normalizedReference t) p-evaluate A p := by
  let y := normalizedReference t
  let z := divideProfile p y
  have hy : ∀ r i, 0 < y r i := normalized_reference_positive ht
  have hz : ∀ r i, 0 ≤ z r i := fun r i => (reference_ratio_bounds ht hu hp r i).1
  have hzu : ∀ r i, z r i ≤ 4 := fun r i => (reference_ratio_bounds ht hu hp r i).2
  have hC : ∀ e, 0 ≤ weightedTensor A y e :=
    weighted_tensor_nonnegative hA (fun r i => (hy r i).le)
  rw [← weighted_defect_identity A y p hy]
  unfold centralGraphEnergy
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro e _
  by_cases he : centralCell e
  · simp only [he,ite_true]
    have hcell := weighted_central_cell_lower hA ha ht hu hcentral e he
    have hd := amgm_defect_edge_bound hz hzu e
    change edgeEnergy (ratioCharge p y) e/2304 ≤ amgmDefect z e at hd
    calc
      _ = (a/32)*(edgeEnergy (ratioCharge p y) e/2304) := by ring
      _ ≤ _ := mul_le_mul hcell hd
        (div_nonneg (edge_energy_nonnegative _ _) (by norm_num)) (hC e)
  · simp only [he,ite_false,mul_zero]
    exact mul_nonneg (hC e) (amgm_defect_nonnegative hz e)

/-- Global curvature in cubic coordinates, on the entire closed product
    of the three l3 unit spheres. The only lower-support hypothesis is the
    explicitly stated lower bound on every central cell. -/
theorem global_curvature_closed_domain {A : RealTensor} (hA : ∀ e, 0 ≤ A e)
    {a t : ℝ} (ha : 0 ≤ a) (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (hcentral : ∀ e, centralCell e → a ≤ A e)
    {p : Potential} (hp : p ∈ unitDomain) :
    evaluate A p+a/14155776*squaredDisplacement p (normalizedReference t) ≤
      amgmTangent A (normalizedReference t) p := by
  have hd := weighted_global_defect_lower hA ha ht hu hcentral hp
  have hg := mul_le_mul_of_nonneg_left (reference_displacement_graph_bound ht hp)
    (show 0 ≤ a/14155776 by positivity)
  nlinarith only [hd,hg]

/-- Weakened to exactly the manuscript's curvature denominator, retaining
    the same domain and all boundary cases. -/
theorem global_curvature_manuscript_constant {A : RealTensor} (hA : ∀ e, 0 ≤ A e)
    {a t : ℝ} (ha : 0 ≤ a) (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (hcentral : ∀ e, centralCell e → a ≤ A e)
    {p : Potential} (hp : p ∈ unitDomain) :
    evaluate A p+a/83165184*squaredDisplacement p (normalizedReference t) ≤
      amgmTangent A (normalizedReference t) p := by
  have h := global_curvature_closed_domain hA ha ht hu hcentral hp
  have hd := squared_displacement_nonnegative p (normalizedReference t)
  have hc : a/83165184 ≤ a/14155776 := by nlinarith
  have hm := mul_le_mul_of_nonneg_right hc hd
  linarith

end DegreeSix.Tensor
