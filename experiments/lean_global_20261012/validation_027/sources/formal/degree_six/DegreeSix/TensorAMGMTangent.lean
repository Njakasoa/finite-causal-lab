import DegreeSix.TensorCubicDisplacements

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def amgmDefect (z : Potential) (e : Cell) : ℝ :=
  ((z 0 e.1)^3+(z 1 e.2.1)^3+(z 2 e.2.2)^3)/3-z 0 e.1*z 1 e.2.1*z 2 e.2.2

def amgmTangent (A : RealTensor) (y p : Potential) : ℝ :=
  (∑ r, ∑ i, margin (weightedTensor A y) r i*(divideProfile p y r i)^3)/3

theorem amgm_defect_nonnegative {z : Potential} (hz : ∀ r i, 0 ≤ z r i)
    (e : Cell) : 0 ≤ amgmDefect z e := by
  have h := three_product_le_cubes (hz 0 e.1) (hz 1 e.2.1) (hz 2 e.2.2)
  unfold amgmDefect
  linarith

theorem amgm_defect_edge_bound {z : Potential} (hz : ∀ r i, 0 ≤ z r i)
    (hu : ∀ r i, z r i ≤ 4) (e : Cell) :
    edgeEnergy (fun r i => (z r i)^3-1) e/2304 ≤ amgmDefect z e := by
  have h := quantitative_three_product (hz 0 e.1) (hz 1 e.2.1) (hz 2 e.2.2)
    (hu 0 e.1) (hu 1 e.2.1) (hu 2 e.2.2)
  dsimp [edgeEnergy,amgmDefect]
  convert h using 1; ring

/-- Exact weighted AM-GM decomposition of the original multilinear
    objective. All three vectors remain independent. -/
theorem weighted_defect_identity (A : RealTensor) (y p : Potential)
    (hy : ∀ r i, 0 < y r i) :
    (∑ e, weightedTensor A y e*amgmDefect (divideProfile p y) e)=
      amgmTangent A y p-evaluate A p := by
  simp only [amgmDefect,mul_sub,← mul_div_assoc,Finset.sum_sub_distrib,← Finset.sum_div]
  change (∑ e, weightedTensor A y e*((divideProfile p y 0 e.1)^3+
      (divideProfile p y 1 e.2.1)^3+(divideProfile p y 2 e.2.2)^3))/3-
      evaluate (weightedTensor A y) (divideProfile p y)=_
  rw [weighted_evaluate A y p hy,← all_margin_test (weightedTensor A y)
    (fun r i => (divideProfile p y r i)^3)]
  rfl

theorem weighted_margin_total (A : RealTensor) (y : Potential) :
    (∑ r, ∑ i, margin (weightedTensor A y) r i)=3*evaluate A y := by
  have h := all_margin_test (weightedTensor A y) (fun _ _ => (1 : ℝ))
  simp only [mul_one] at h
  rw [h]
  unfold weightedTensor evaluate
  simp only [show (1 : ℝ)+1+1=3 by norm_num,← Finset.sum_mul]
  ring

theorem amgm_tangent_ratio_identity (A : RealTensor) (y p : Potential) :
    amgmTangent A y p=evaluate A y+
      (∑ r, ∑ i, margin (weightedTensor A y) r i*ratioCharge p y r i)/3 := by
  unfold amgmTangent ratioCharge
  simp only [mul_sub,mul_one,Finset.sum_sub_distrib,weighted_margin_total]
  ring

/-- The exact tangent coefficients in cubic coordinates. Positivity is
    imposed only on the reference profile, never on the competitor. -/
theorem amgm_tangent_displacement_identity (A : RealTensor) (y p : Potential)
    (hy : ∀ r i, 0 < y r i) :
    amgmTangent A y p=evaluate A y+
      ∑ r, ∑ i, margin (weightedTensor A y) r i/(3*(y r i)^3)*
        cubicDisplacement p y r i := by
  rw [amgm_tangent_ratio_identity]
  congr 1
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro r _
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i _
  unfold ratioCharge divideProfile cubicDisplacement
  have hn := ne_of_gt (hy r i)
  field_simp

end DegreeSix.Tensor
