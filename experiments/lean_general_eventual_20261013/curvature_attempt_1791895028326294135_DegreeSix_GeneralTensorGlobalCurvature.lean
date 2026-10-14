import DegreeSix.GeneralTensorScalarReference

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The pointwise AM–GM deficit for a cell, with all `T` modes independent. -/
def amgmDefect {m T : ℕ} (z : Potential m T) (e : Cell m T) : ℝ :=
  (∑ t, (z t (e t)) ^ T) / (T : ℝ) - ∏ t, z t (e t)

/-- The weighted tangent in the actual amplitude coordinates. -/
def amgmTangent {m T : ℕ} (A : RealTensor m T)
    (y x : Potential m T) : ℝ :=
  (∑ e, weightedTensor A y e *
    (∑ t, (dividePotential x y t (e t)) ^ T)) / (T : ℝ)

theorem amgm_defect_nonnegative {m T : ℕ} (hT : 0 < T)
    {z : Potential m T} (hz : ∀ t i, 0 ≤ z t i) (e : Cell m T) :
    0 ≤ amgmDefect z e := by
  have h := product_le_average_powers hT (fun t => z t (e t))
    (fun t => hz t (e t))
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  unfold amgmDefect
  exact sub_nonneg.mpr ((le_div_iff₀ hTr).mpr (by simpa [mul_comm] using h))

theorem weighted_defect_identity {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (y x : Potential m T)
    (hy : ∀ t i, 0 < y t i) :
    (∑ e, weightedTensor A y e * amgmDefect (dividePotential x y) e) =
      amgmTangent A y x - evaluate A x := by
  unfold amgmDefect amgmTangent
  simp only [mul_sub, Finset.sum_sub_distrib, Finset.sum_div, mul_div_assoc]
  rw [← weighted_evaluate A y x hy]
  rfl

/-- The genuine multilinear objective lies below its weighted AM–GM tangent
for every nonnegative competitor, including points on the boundary. -/
theorem evaluate_le_amgm_tangent {m T : ℕ} (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hx : ∀ t i, 0 ≤ x t i) :
    evaluate A x ≤ amgmTangent A y x := by
  have hid := weighted_defect_identity hT A y x hy
  have hC := weighted_tensor_nonnegative hA (fun t i => (hy t i).le)
  have hz : ∀ t i, 0 ≤ dividePotential x y t i := by
    intro t i
    exact div_nonneg (hx t i) (hy t i).le
  have hsum : 0 ≤ ∑ e, weightedTensor A y e *
      amgmDefect (dividePotential x y) e :=
    Finset.sum_nonneg (fun e _ => mul_nonneg (hC e)
      (amgm_defect_nonnegative hT hz e))
  linarith

end DegreeSix.GeneralTensor
