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

theorem weighted_defect_identity {m T : ℕ} (_hT : 0 < T)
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

/-- Difference of the `T`-th-power probability coordinates. -/
def powerDisplacement {m T : ℕ} (x y : Potential m T) : Potential m T :=
  fun t i => (x t i)^T - (y t i)^T

def squaredDisplacement {m T : ℕ} (x y : Potential m T) : ℝ :=
  ∑ t, ∑ i, (powerDisplacement x y t i)^2

def tangentCoefficient {m T : ℕ} (A : RealTensor m T)
    (y : Potential m T) (t : Fin T) (i : Fin m) : ℝ :=
  margin (weightedTensor A y) t i / ((T : ℝ) * (y t i)^T)

def residualGradient {m T : ℕ} (A : RealTensor m T)
    (y : Potential m T) (R : ℝ) : Potential m T :=
  fun t i => tangentCoefficient A y t i - R / (T : ℝ)

def residualSquare {m T : ℕ} (A : RealTensor m T)
    (y : Potential m T) (R : ℝ) : ℝ :=
  ∑ t, ∑ i, (residualGradient A y R t i)^2

theorem amgm_tangent_margin_form {m T : ℕ} (_hT : 0 < T)
    (A : RealTensor m T) (y x : Potential m T) :
    amgmTangent A y x =
      (∑ t, ∑ i, margin (weightedTensor A y) t i *
        (dividePotential x y t i)^T) / (T : ℝ) := by
  unfold amgmTangent
  rw [margin_power_test]

theorem amgm_tangent_coefficient_form {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (y x : Potential m T)
    (hy : ∀ t i, 0 < y t i) :
    amgmTangent A y x =
      ∑ t, ∑ i, tangentCoefficient A y t i * (x t i)^T := by
  rw [amgm_tangent_margin_form hT]
  unfold tangentCoefficient dividePotential
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro t _
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i _
  rw [div_pow]
  have hTreal : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hT)
  have hy0 : (y t i)^T ≠ 0 := pow_ne_zero _ (ne_of_gt (hy t i))
  field_simp

theorem tangent_coefficient_reference {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (y : Potential m T)
    (hy : ∀ t i, 0 < y t i) :
    (∑ t, ∑ i, tangentCoefficient A y t i * (y t i)^T) =
      evaluate A y := by
  rw [← amgm_tangent_coefficient_form hT A y y hy]
  unfold amgmTangent dividePotential weightedTensor evaluate
  have hTreal : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hT)
  have hratio (e : Cell m T) (t : Fin T) : y t (e t) / y t (e t) = 1 :=
    div_self (ne_of_gt (hy t (e t)))
  simp_rw [hratio, one_pow]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
    nsmul_eq_mul, mul_one]
  rw [Finset.sum_div]
  apply Finset.sum_congr rfl
  intro e _
  field_simp

theorem amgm_tangent_residual_form {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (y x : Potential m T)
    (hy : ∀ t i, 0 < y t i)
    (hyunit : y ∈ unitDomain m T) (hxunit : x ∈ unitDomain m T)
    (R : ℝ) :
    amgmTangent A y x = evaluate A y +
      ∑ t, ∑ i, residualGradient A y R t i *
        powerDisplacement x y t i := by
  rw [amgm_tangent_coefficient_form hT A y x hy]
  have href := tangent_coefficient_reference hT A y hy
  have hzero : (∑ t, ∑ i, powerDisplacement x y t i) = 0 := by
    simp only [powerDisplacement, Finset.sum_sub_distrib,
      hxunit.2, hyunit.2, sub_self]
    simp
  calc
    _ = evaluate A y +
        ∑ t, ∑ i, tangentCoefficient A y t i * powerDisplacement x y t i := by
      rw [← href]
      simp only [powerDisplacement, mul_sub, Finset.sum_sub_distrib]
      ring
    _ = evaluate A y +
        ∑ t, ∑ i, residualGradient A y R t i * powerDisplacement x y t i := by
      unfold residualGradient
      simp only [sub_mul, Finset.sum_sub_distrib, ← Finset.mul_sum, hzero,
        mul_zero, sub_zero]

/-- Young's inequality in the normalization needed after strong concavity. -/
theorem scalar_quadratic_completion {g d c : ℝ} (hc : 0 < c) :
    g*d-c*d^2 ≤ g^2/(4*c) := by
  apply (le_div_iff₀ (by positivity : 0 < 4*c)).2
  nlinarith [sq_nonneg (g-2*c*d)]

theorem residual_quadratic_completion {m T : ℕ} {c : ℝ} (hc : 0 < c)
    (g d : Potential m T) :
    (∑ t, ∑ i, g t i * d t i) -
      c * (∑ t, ∑ i, (d t i)^2) ≤
      (∑ t, ∑ i, (g t i)^2) / (4*c) := by
  simp only [Finset.sum_div, Finset.mul_sum, ← Finset.sum_sub_distrib]
  apply Finset.sum_le_sum
  intro t _
  apply Finset.sum_le_sum
  intro i _
  exact scalar_quadratic_completion hc

end DegreeSix.GeneralTensor
