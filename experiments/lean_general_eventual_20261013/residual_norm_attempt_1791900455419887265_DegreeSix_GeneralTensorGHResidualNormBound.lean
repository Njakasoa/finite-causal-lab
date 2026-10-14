import DegreeSix.GeneralTensorLayerConstantReference
import DegreeSix.GeneralTensorGlobalCurvature
import DegreeSix.GeneralTensorGHRootEstimates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Equal total margins cancel the leading two-layer term. Only the upper
layer's discrepancy survives, multiplied by `z-1`. -/
theorem scalar_residual_identity {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (high : Fin m → Bool) (k : ℕ)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    {z : ℝ} (hz : 0 < z)
    (hCmax : evaluate C (scalarPotential high z) = norm C)
    (t : Fin T) (i : Fin m) :
    residualGradient A (scalarPotential high z) (norm C) t i =
      z ^ k * (z - 1) *
        (layerMargin A high (k + 1) t i -
          layerMargin C high (k + 1) t i) /
        ((T : ℝ) * (if high i = true then z ^ T else 1)) := by
  let y : Potential m T := scalarPotential high z
  let D := scalarDenominator (T := T) high z
  let S : ℝ := if high i = true then z ^ T else 1
  have hD : D ≠ 0 := ne_of_gt (scalar_denominator_pos hm high hz)
  have hS : S ≠ 0 := by
    dsimp [S]
    split_ifs <;> positivity
  have hTr : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hy : ∀ t i, 0 < y t i := by
    intro s v
    exact div_pos (by split_ifs <;> positivity)
      (scalar_root_pos (T := T) hm high hz)
  have hstat := positive_maximizer_weighted_margins hm hT C hC y
    (scalar_potential_mem hm hT high hz) hy hCmax t i
  have hwmA := weighted_margin_two_layers hm hT A high k hsA hz t i
  have hwmC := weighted_margin_two_layers hm hT C high k hsC hz t i
  have hmargin' :
      layerMargin A high k t i + layerMargin A high (k + 1) t i =
        layerMargin C high k t i + layerMargin C high (k + 1) t i := by
    rw [← margin_eq_two_layer_margins A high k hsA t i,
      ← margin_eq_two_layer_margins C high k hsC t i]
    exact hmargin t i
  have hdiff : margin (weightedTensor A y) t i -
      margin (weightedTensor C y) t i =
      z ^ k * (z - 1) *
        (layerMargin A high (k + 1) t i -
          layerMargin C high (k + 1) t i) / D := by
    rw [hwmA, hwmC, pow_succ]
    dsimp only [D] at hD ⊢
    field_simp [hD]
    linear_combination hmargin'
  have hypow : (y t i) ^ T = S / D := by
    simpa only [y, S, D] using scalar_potential_pow hm hT high hz t i
  have hyne : (y t i) ^ T ≠ 0 := pow_ne_zero _ (ne_of_gt (hy t i))
  calc
    residualGradient A y (norm C) t i =
        (margin (weightedTensor A y) t i -
          margin (weightedTensor C y) t i) /
          ((T : ℝ) * (y t i) ^ T) := by
            unfold residualGradient tangentCoefficient
            rw [hstat]
            field_simp [hTr, hyne]
    _ = z ^ k * (z - 1) *
        (layerMargin A high (k + 1) t i -
          layerMargin C high (k + 1) t i) /
          ((T : ℝ) * S) := by
            rw [hdiff, hypow]
            field_simp [hD, hS, hTr]

/-- Cellwise approximation controls every one-index layer margin by the
total number of cells, with no tensor symmetry premise. -/
theorem layer_margin_error_le_card {m T : ℕ}
    (A C : RealTensor m T) (high : Fin m → Bool) (j : ℕ)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    (t : Fin T) (i : Fin m) :
    |layerMargin A high j t i - layerMargin C high j t i| ≤
      (Fintype.card (Cell m T) : ℝ) * K := by
  classical
  let s : Finset (Cell m T) := Finset.univ.filter
    (fun e => highCount high e = j)
  have hcard : s.card ≤ Fintype.card (Cell m T) := by
    simpa [s] using Finset.card_le_card (Finset.filter_subset
      (fun e : Cell m T => highCount high e = j) Finset.univ)
  have hterm (e : Cell m T) :
      |(if e t = i then A e else 0) -
        (if e t = i then C e else 0)| ≤ K := by
    by_cases he : e t = i
    · simpa [he] using hdist e
    · simpa [he] using hK
  change |(∑ e ∈ s, if e t = i then A e else 0) -
    (∑ e ∈ s, if e t = i then C e else 0)| ≤ _
  rw [← Finset.sum_sub_distrib]
  calc
    _ ≤ ∑ e ∈ s,
        |(if e t = i then A e else 0) -
          (if e t = i then C e else 0)| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _e ∈ s, K := by
      apply Finset.sum_le_sum
      intro e _
      exact hterm e
    _ = (s.card : ℝ) * K := by simp [nsmul_eq_mul]
    _ ≤ (Fintype.card (Cell m T) : ℝ) * K := by
      exact mul_le_mul_of_nonneg_right (by exact_mod_cast hcard) hK

/-- Every coordinate of the GH tangent residual is `O(1/q)`. The coarse
constant omits the optional factor `1/T`, which keeps the endpoint cases
uniform and is sufficient for the cubic norm defect. -/
theorem scalar_residual_abs_le_inv_q {m T q k : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hk : k ≤ T)
    (A C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (high : Fin m → Bool)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hCmax : evaluate C (scalarPotential high z) = norm C)
    (t : Fin T) (i : Fin m) :
    |residualGradient A (scalarPotential high z) (norm C) t i| ≤
      (2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K / (q : ℝ) := by
  let S : ℝ := if high i = true then z ^ T else 1
  let δ := layerMargin A high (k + 1) t i -
    layerMargin C high (k + 1) t i
  let B : ℝ := (2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (by omega : 0 < q)
  have hq1 : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hS : 1 ≤ S := by
    dsimp [S]
    split_ifs
    · exact one_le_pow₀ hz.le
    · exact le_refl _
  have hDen : 0 < (T : ℝ) * S := mul_pos hTr (lt_of_lt_of_le zero_lt_one hS)
  have hDen1 : 1 ≤ (T : ℝ) * S := by
    have hT1 : (1 : ℝ) ≤ (T : ℝ) := by exact_mod_cast hT
    nlinarith
  have hz2 : z ≤ 2 := by
    have hqinv : 1 / (q : ℝ) ≤ 1 :=
      (div_le_iff₀ hq0).2 (by nlinarith)
    linarith
  have hpow : z ^ k ≤ (2 : ℝ) ^ T :=
    (pow_le_pow_right₀ hz.le hk).trans
      (pow_le_pow_left₀ (by linarith : 0 ≤ z) hz2 T)
  have hgap : 0 ≤ z - 1 ∧ (q : ℝ) * (z - 1) ≤ 1 := by
    constructor
    · linarith
    · have h := mul_le_mul_of_nonneg_left hzupper hq0.le
      have hcancel : (q : ℝ) * (1 / (q : ℝ)) = 1 := by field_simp
      nlinarith
  have hδ : |δ| ≤ (Fintype.card (Cell m T) : ℝ) * K :=
    layer_margin_error_le_card A C high (k + 1) K hK hdist t i
  have hB : 0 ≤ B := by dsimp [B]; positivity
  have hnum : 0 ≤ z ^ k * (z - 1) * |δ| := by positivity
  have hpowδ : z ^ k * |δ| ≤ B := by
    dsimp [B]
    calc
      z ^ k * |δ| ≤ (2 : ℝ) ^ T * |δ| :=
        mul_le_mul_of_nonneg_right hpow (abs_nonneg _)
      _ ≤ (2 : ℝ) ^ T *
          ((Fintype.card (Cell m T) : ℝ) * K) :=
        mul_le_mul_of_nonneg_left hδ (pow_nonneg (by norm_num) T)
      _ = _ := by ring
  have hqnum : (q : ℝ) * (z ^ k * (z - 1) * |δ|) ≤ B := by
    have hh := mul_le_mul_of_nonneg_left hgap.2
      (mul_nonneg (pow_nonneg (by linarith : 0 ≤ z) k) (abs_nonneg δ))
    nlinarith [hh, hpowδ]
  have habs :
      |residualGradient A (scalarPotential high z) (norm C) t i| =
        (z ^ k * (z - 1) * |δ|) / ((T : ℝ) * S) := by
    rw [scalar_residual_identity hm hT A C hC high k hsA hsC
      hmargin (lt_trans zero_lt_one hz) hCmax t i]
    dsimp [S, δ]
    rw [abs_div, abs_mul, abs_mul,
      abs_of_nonneg (pow_nonneg (by linarith : 0 ≤ z) k),
      abs_of_nonneg hgap.1,
      abs_of_pos hDen]
  rw [habs]
  change z ^ k * (z - 1) * |δ| / ((T : ℝ) * S) ≤ B / (q : ℝ)
  have hdiv : z ^ k * (z - 1) * |δ| / ((T : ℝ) * S) ≤
      z ^ k * (z - 1) * |δ| := by
    apply (div_le_iff₀ hDen).2
    nlinarith [mul_nonneg hnum (sub_nonneg.mpr hDen1)]
  have hmul := mul_le_mul_of_nonneg_right hdiv hq0.le
  apply (le_div_iff₀ hq0).2
  nlinarith [hmul, hqnum]

/-- The full squared residual is `O(q⁻²)` with an explicit fixed-format
coefficient. No graph inequality is used here. -/
theorem scalar_residual_square_le_inv_q_sq {m T q k : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hk : k ≤ T)
    (A C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (high : Fin m → Bool)
    (hsA : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (hsC : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin A t i = margin C t i)
    (K : ℝ) (hK : 0 ≤ K) (hdist : ∀ e, |A e - C e| ≤ K)
    {z : ℝ} (hz : 1 < z) (hzupper : z ≤ 1 + 1 / (q : ℝ))
    (hCmax : evaluate C (scalarPotential high z) = norm C) :
    residualSquare A (scalarPotential high z) (norm C) ≤
      ((T * m : ℕ) : ℝ) *
        (((2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K) /
          (q : ℝ)) ^ 2 := by
  let B : ℝ := (2 : ℝ) ^ T * (Fintype.card (Cell m T) : ℝ) * K /
    (q : ℝ)
  have hB : 0 ≤ B := by
    dsimp [B]
    positivity
  have hsq (t : Fin T) (i : Fin m) :
      (residualGradient A (scalarPotential high z) (norm C) t i) ^ 2 ≤
        B ^ 2 := by
    have hh := scalar_residual_abs_le_inv_q hm hT hq hk A C hC high
      hsA hsC hmargin K hK hdist hz hzupper hCmax t i
    change |residualGradient A (scalarPotential high z) (norm C) t i| ≤ B at hh
    have habs := abs_nonneg (residualGradient A
      (scalarPotential high z) (norm C) t i)
    rw [← sq_abs (residualGradient A (scalarPotential high z) (norm C) t i)]
    nlinarith
  unfold residualSquare
  calc
    (∑ t, ∑ i,
      (residualGradient A (scalarPotential high z) (norm C) t i) ^ 2) ≤
        ∑ _t : Fin T, ∑ _i : Fin m, B ^ 2 := by
          apply Finset.sum_le_sum
          intro t _
          exact Finset.sum_le_sum (fun i _ => hsq t i)
    _ = ((T * m : ℕ) : ℝ) * B ^ 2 := by
      simp [nsmul_eq_mul]
      ring
    _ = _ := rfl

end DegreeSix.GeneralTensor
