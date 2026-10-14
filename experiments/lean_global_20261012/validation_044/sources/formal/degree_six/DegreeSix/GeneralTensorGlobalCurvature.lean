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

/-- Ordered-pair variance, twice the usual sum over unordered pairs. -/
def orderedPairEnergy {T : ℕ} (v : Fin T → ℝ) : ℝ :=
  ∑ i, ∑ j, (v i-v j)^2

theorem ordered_pair_variance_identity {T : ℕ} (v : Fin T → ℝ) :
    orderedPairEnergy v =
      2*((T : ℝ)*(∑ i, (v i)^2)-(∑ i, v i)^2) := by
  unfold orderedPairEnergy
  calc
    (∑ i, ∑ j, (v i-v j)^2) =
        ∑ i, ∑ j, ((v i)^2+(v j)^2-2*v i*v j) := by
      apply Finset.sum_congr rfl
      intro i _
      apply Finset.sum_congr rfl
      intro j _
      ring
    _ = 2*((T : ℝ)*(∑ i, (v i)^2)-(∑ i, v i)^2) := by
      simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
        ← Finset.mul_sum, ← Finset.sum_mul, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      ring

/-- Bounded square roots turn their pairwise difference into a bound for
the difference of the original nonnegative coordinates, including zero. -/
theorem pair_square_le_sqrt_square {a b B : ℝ}
    (ha : 0 ≤ a) (hb : 0 ≤ b) (haB : a ≤ B) (hbB : b ≤ B) :
    (a-b)^2 ≤ 4*B*(Real.sqrt a-Real.sqrt b)^2 := by
  have hsa := Real.sqrt_nonneg a
  have hsb := Real.sqrt_nonneg b
  have hsa2 := Real.sq_sqrt ha
  have hsb2 := Real.sq_sqrt hb
  have hsum : (Real.sqrt a+Real.sqrt b)^2 ≤ 4*B := by
    nlinarith [sq_nonneg (Real.sqrt a-Real.sqrt b)]
  have hmul := mul_le_mul_of_nonneg_right hsum
    (sq_nonneg (Real.sqrt a-Real.sqrt b))
  nlinarith [hmul]

theorem ordered_pair_energy_sqrt_bound {T : ℕ} (v : Fin T → ℝ)
    {B : ℝ} (hv : ∀ i, 0 ≤ v i ∧ v i ≤ B) :
    orderedPairEnergy v ≤
      4*B*orderedPairEnergy (fun i => Real.sqrt (v i)) := by
  unfold orderedPairEnergy
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro i _
  rw [Finset.mul_sum]
  exact Finset.sum_le_sum (fun j _ =>
    pair_square_le_sqrt_square (hv i).1 (hv j).1 (hv i).2 (hv j).2)

/-- AM–GM on the square roots, with zero coordinates included. -/
theorem product_le_sqrt_average_square {T : ℕ} (hT : 0 < T)
    (v : Fin T → ℝ) (hv : ∀ i, 0 ≤ v i) :
    (∏ i, v i) ≤ ((∑ i, Real.sqrt ((v i)^T)) / (T : ℝ))^2 := by
  let u : Fin T → ℝ := fun i => Real.sqrt ((v i)^T)
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hTne : (T : ℝ) ≠ 0 := ne_of_gt hTr
  have hweight : (∑ _i : Fin T, (T : ℝ)⁻¹) = 1 := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    exact mul_inv_cancel₀ hTne
  have hgm := Real.geom_mean_le_arith_mean_weighted
    (Finset.univ : Finset (Fin T)) (fun _ => (T : ℝ)⁻¹) u
    (fun _ _ => inv_nonneg.mpr hTr.le) (by simpa using hweight)
    (fun i _ => Real.sqrt_nonneg _)
  have hleft : (∏ i, (u i)^((T : ℝ)⁻¹))^2 = ∏ i, v i := by
    rw [← Finset.prod_pow]
    apply Finset.prod_congr rfl
    intro i _
    dsimp [u]
    rw [Real.sqrt_eq_rpow, ← Real.rpow_mul (pow_nonneg (hv i) T),
      ← Real.rpow_natCast, ← Real.rpow_mul (pow_nonneg (hv i) T)]
    have hexp : (1 / (2 : ℝ)) * (T : ℝ)⁻¹ * (2 : ℝ) = (T : ℝ)⁻¹ := by ring
    norm_num only [Nat.cast_ofNat]
    rw [hexp]
    exact root_power hT (hv i)
  have hrhs : (∑ i, (T : ℝ)⁻¹ * u i) =
      (∑ i, Real.sqrt ((v i)^T)) / (T : ℝ) := by
    simp [u, ← Finset.mul_sum, div_eq_mul_inv, mul_comm]
  rw [hrhs] at hgm
  rw [← hleft]
  exact pow_le_pow_left₀ (Finset.prod_nonneg (fun i _ =>
    Real.rpow_nonneg (Real.sqrt_nonneg _) _)) hgm 2

/-- Exact pairwise-variance identity for the square-root mean. -/
theorem sqrt_average_variance_identity {T : ℕ} (hT : 0 < T)
    (v : Fin T → ℝ) (hv : ∀ i, 0 ≤ v i) :
    (∑ i, (v i)^T) / (T : ℝ) -
      ((∑ i, Real.sqrt ((v i)^T)) / (T : ℝ))^2 =
      orderedPairEnergy (fun i => Real.sqrt ((v i)^T)) /
        (2 * (T : ℝ)^2) := by
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hs : (∑ i, (Real.sqrt ((v i)^T))^2) = ∑ i, (v i)^T := by
    apply Finset.sum_congr rfl
    intro i _
    exact Real.sq_sqrt (pow_nonneg (hv i) T)
  have hvar := ordered_pair_variance_identity
    (fun i : Fin T => Real.sqrt ((v i)^T))
  rw [hs] at hvar
  rw [hvar]
  field_simp

/-- Quantitative EC.14 for arbitrary `T`, including all boundary points.
The ordered-pair energy is twice the unordered sum in the manuscript. -/
theorem amgm_defect_quantitative {T : ℕ} (hT : 0 < T)
    (v : Fin T → ℝ) {B : ℝ}
    (hv : ∀ i, 0 ≤ v i)
    (hB : ∀ i, (v i)^T ≤ B) :
    orderedPairEnergy (fun i => (v i)^T) ≤
      8 * B * (T : ℝ)^2 *
        ((∑ i, (v i)^T) / (T : ℝ) - ∏ i, v i) := by
  have hs := ordered_pair_energy_sqrt_bound
    (fun i : Fin T => (v i)^T)
    (fun i => ⟨pow_nonneg (hv i) T, hB i⟩)
  have ha := product_le_sqrt_average_square hT v hv
  have hi := sqrt_average_variance_identity hT v hv
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hBn : 0 ≤ B := (pow_nonneg (hv ⟨0, hT⟩) T).trans (hB ⟨0, hT⟩)
  rw [eq_div_iff (ne_of_gt (by positivity : 0 < 2 * (T : ℝ)^2))] at hi
  have hmul := mul_le_mul_of_nonneg_left ha
    (show 0 ≤ 8 * B * (T : ℝ)^2 by positivity)
  nlinarith

/-- Pair energy of the actual probability-coordinate ratios in one cell. -/
def cellPowerPairEnergy {m T : ℕ} (z : Potential m T)
    (e : Cell m T) : ℝ :=
  orderedPairEnergy (fun t => (z t (e t))^T)

/-- Cell-weighted pair energy for the genuine tensor monomials. -/
def weightedPowerPairEnergy {m T : ℕ} (A : RealTensor m T)
    (y x : Potential m T) : ℝ :=
  ∑ e, weightedTensor A y e *
    cellPowerPairEnergy (dividePotential x y) e

theorem cell_power_pair_energy_nonnegative {m T : ℕ}
    (z : Potential m T) (e : Cell m T) :
    0 ≤ cellPowerPairEnergy z e := by
  unfold cellPowerPairEnergy orderedPairEnergy
  exact Finset.sum_nonneg (fun i _ =>
    Finset.sum_nonneg (fun j _ => sq_nonneg _))

/-- The exact tensor tangent gap controls all weighted pair differences. -/
theorem weighted_pair_le_tangent_defect {m T : ℕ} (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hx : ∀ t i, 0 ≤ x t i) {B : ℝ}
    (hB : ∀ t i, (dividePotential x y t i)^T ≤ B) :
    weightedPowerPairEnergy A y x ≤
      8 * B * (T : ℝ)^2 * (amgmTangent A y x - evaluate A x) := by
  have hC := weighted_tensor_nonnegative hA (fun t i => (hy t i).le)
  have hz : ∀ t i, 0 ≤ dividePotential x y t i := by
    intro t i
    exact div_nonneg (hx t i) (hy t i).le
  have hlocal (e : Cell m T) :
      cellPowerPairEnergy (dividePotential x y) e ≤
        8 * B * (T : ℝ)^2 * amgmDefect (dividePotential x y) e := by
    exact amgm_defect_quantitative hT
      (fun t => dividePotential x y t (e t))
      (fun t => hz t (e t)) (fun t => hB t (e t))
  have hsum : weightedPowerPairEnergy A y x ≤
      8 * B * (T : ℝ)^2 *
        (∑ e, weightedTensor A y e *
          amgmDefect (dividePotential x y) e) := by
    unfold weightedPowerPairEnergy
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    have h := mul_le_mul_of_nonneg_left (hlocal e) (hC e)
    convert h using 1; ring
  rwa [weighted_defect_identity hT A y x hy] at hsum

/-- A support set may be used to certify the weighted pair energy. -/
def supportPowerPairEnergy {m T : ℕ} (E : Finset (Cell m T))
    (z : Potential m T) : ℝ :=
  ∑ e ∈ E, cellPowerPairEnergy z e

theorem support_pair_le_weighted_pair {m T : ℕ}
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 ≤ y t i)
    (E : Finset (Cell m T)) {c : ℝ} (_hc : 0 ≤ c)
    (hfull : ∀ e ∈ E, c ≤ weightedTensor A y e) :
    c * supportPowerPairEnergy E (dividePotential x y) ≤
      weightedPowerPairEnergy A y x := by
  have hC := weighted_tensor_nonnegative hA hy
  unfold supportPowerPairEnergy weightedPowerPairEnergy
  rw [Finset.mul_sum]
  have hfirst : (∑ e ∈ E, c * cellPowerPairEnergy (dividePotential x y) e) ≤
      ∑ e ∈ E, weightedTensor A y e *
        cellPowerPairEnergy (dividePotential x y) e := by
    apply Finset.sum_le_sum
    intro e he
    exact mul_le_mul_of_nonneg_right (hfull e he)
      (cell_power_pair_energy_nonnegative _ _)
  have hsecond : (∑ e ∈ E, weightedTensor A y e *
      cellPowerPairEnergy (dividePotential x y) e) ≤
      ∑ e, weightedTensor A y e *
        cellPowerPairEnergy (dividePotential x y) e := by
    exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ E)
      (fun e _ _ => mul_nonneg (hC e)
        (cell_power_pair_energy_nonnegative _ _))
  exact hfirst.trans hsecond

/-- Conditional global strong curvature. The graph Poincaré inequality is
stated independently, so no connectedness or spectral gap is smuggled in. -/
theorem evaluate_le_reference_add_residual_square {m T : ℕ} (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hyunit : y ∈ unitDomain m T) (hxunit : x ∈ unitDomain m T)
    (R : ℝ) {B gamma : ℝ} (hBpos : 0 < B) (hgamma : 0 < gamma)
    (hB : ∀ t i, (dividePotential x y t i)^T ≤ B)
    (hgraph : (8 * B * (T : ℝ)^2) * gamma *
      squaredDisplacement x y ≤ weightedPowerPairEnergy A y x) :
    evaluate A x ≤ evaluate A y + residualSquare A y R / (4 * gamma) := by
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hfactor : 0 < 8 * B * (T : ℝ)^2 := by positivity
  have hpair := weighted_pair_le_tangent_defect hT hA y x hy hxunit.1 hB
  have hcurv : gamma * squaredDisplacement x y ≤
      amgmTangent A y x - evaluate A x := by
    have hh := hgraph.trans hpair
    nlinarith
  have htan := amgm_tangent_residual_form hT A y x hy hyunit hxunit R
  have hcomp := residual_quadratic_completion hgamma
    (residualGradient A y R) (powerDisplacement x y)
  change (∑ t, ∑ i, residualGradient A y R t i * powerDisplacement x y t i) -
    gamma * squaredDisplacement x y ≤ residualSquare A y R / (4 * gamma) at hcomp
  rw [htan] at hcurv
  linarith

/-- The conclusion concerns the true maximum over all independent unit
amplitudes, including boundary maximizers. -/
theorem norm_le_reference_add_residual_square {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hyunit : y ∈ unitDomain m T) (R : ℝ)
    {B gamma : ℝ} (hBpos : 0 < B) (hgamma : 0 < gamma)
    (hB : ∀ x ∈ unitDomain m T, ∀ t i,
      (dividePotential x y t i)^T ≤ B)
    (hgraph : ∀ x ∈ unitDomain m T,
      (8 * B * (T : ℝ)^2) * gamma *
        squaredDisplacement x y ≤ weightedPowerPairEnergy A y x) :
    norm A ≤ evaluate A y + residualSquare A y R / (4 * gamma) := by
  obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT A
  rw [he]
  exact evaluate_le_reference_add_residual_square hT hA y x hy hyunit hx
    R hBpos hgamma (hB x hx) (hgraph x hx)

end DegreeSix.GeneralTensor
