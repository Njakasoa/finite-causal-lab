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
    linear_combination (z ^ k) * (z - 1) * hmargin'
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

end DegreeSix.GeneralTensor
