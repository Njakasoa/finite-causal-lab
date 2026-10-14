import DegreeSix.GeneralTensorLayerPoincare
import DegreeSix.GeneralTensorEventualNearMinimizers

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Uniform scalar-test format bound used in the graph curvature estimate. -/
def layerFormatBound (m T : ℕ) : ℝ := (m : ℝ) * (2 : ℝ) ^ T

/-- Deliberately coarse uniform graph factor, valid for all regular formats. -/
def layerGraphFactor (m T : ℕ) : ℝ := 16 * ((T * m : ℕ) : ℝ)

theorem layer_format_bound_pos {m T : ℕ} (hm : 0 < m) :
    0 < layerFormatBound m T := by
  unfold layerFormatBound
  positivity

theorem layer_graph_factor_pos {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) :
    0 < layerGraphFactor m T := by
  unfold layerGraphFactor
  have h : (0 : ℝ) < ((T * m : ℕ) : ℝ) := by
    exact_mod_cast Nat.mul_pos hT hm
  positivity

theorem scalar_denominator_le_layer_format {m T r : ℕ}
    (hrm : r ≤ m) (high : Fin m → Bool)
    (hh : highSize high = r) {z : ℝ}
    (hz : 1 < z) (hz2 : z ≤ 2) :
    scalarDenominator (T := T) high z ≤ layerFormatBound m T := by
  have hlow : lowSize high = m - r := by
    have hsum := low_high_sizes high
    rw [hh] at hsum
    omega
  rw [scalar_denominator_counts, hlow, hh]
  exact finite_gh_denominator_le_format hrm hz hz2

theorem scalar_potential_positive {m T : ℕ}
    (hm : 0 < m) (high : Fin m → Bool)
    {z : ℝ} (hz : 1 < z) (t : Fin T) (i : Fin m) :
    0 < scalarPotential high z t i := by
  unfold scalarPotential
  exact div_pos (by split_ifs <;> positivity)
    (scalar_root_pos hm high (lt_trans zero_lt_one hz))

/-- Every reference probability coordinate is at least `1/B`. -/
theorem scalar_probability_floor {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (high : Fin m → Bool)
    (hh : highSize high = r) {z : ℝ}
    (hz : 1 < z) (hz2 : z ≤ 2) (t : Fin T) (i : Fin m) :
    1 / layerFormatBound m T ≤ (scalarPotential high z t i) ^ T := by
  let B := layerFormatBound m T
  let D := scalarDenominator (T := T) high z
  have hB : 0 < B := layer_format_bound_pos hm
  have hD : 0 < D := scalar_denominator_pos hm high (lt_trans zero_lt_one hz)
  have hDB : D ≤ B := scalar_denominator_le_layer_format hrm high hh hz hz2
  have hnum : (1 : ℝ) ≤ if high i = true then z ^ T else 1 := by
    split_ifs
    · exact one_le_pow₀ hz.le
    · rfl
  rw [scalar_potential_pow hm hT high (lt_trans zero_lt_one hz)]
  apply (le_div_iff₀ hD).2
  have hBD : (1 / B) * D ≤ 1 := by
    have h := mul_le_mul_of_nonneg_left hDB (div_nonneg zero_le_one hB.le)
    have hcancel : (1 / B) * B = 1 := div_mul_cancel₀ 1 (ne_of_gt hB)
    linarith
  exact hBD.trans hnum

/-- All closed-domain tests have uniformly bounded power ratios. -/
theorem scalar_ratio_power_le_format {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (high : Fin m → Bool)
    (hh : highSize high = r) {z : ℝ}
    (hz : 1 < z) (hz2 : z ≤ 2)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) :
    (dividePotential x (scalarPotential high z) t i) ^ T ≤
      layerFormatBound m T := by
  let y : Potential m T := scalarPotential high z
  let B := layerFormatBound m T
  have hB : 0 < B := layer_format_bound_pos hm
  have hy : 0 < y t i := scalar_potential_positive hm high hz t i
  have hypow : 0 < (y t i) ^ T := pow_pos hy _
  have hfloor := scalar_probability_floor hm hT hrm high hh hz hz2 t i
  have hBfloor : 1 ≤ B * (y t i) ^ T := by
    have h := (div_le_iff₀ hB).mp hfloor
    nlinarith
  have hxpow : (x t i) ^ T ≤ 1 := by
    have h := unit_coordinate_bounds hT hx t i
    calc
      _ ≤ (1 : ℝ) ^ T := by gcongr <;> first | exact h.1 | exact h.2
      _ = 1 := by simp
  unfold dividePotential
  rw [div_pow]
  exact (div_le_iff₀ hypow).2 (hxpow.trans hBfloor)

/-- The scalar reference weighs every cell by at least `1/B`. -/
theorem scalar_product_floor {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (high : Fin m → Bool)
    (hh : highSize high = r) {z : ℝ}
    (hz : 1 < z) (hz2 : z ≤ 2) (e : Cell m T) :
    1 / layerFormatBound m T ≤
      ∏ t, scalarPotential high z t (e t) := by
  let B := layerFormatBound m T
  let D := scalarDenominator (T := T) high z
  have hB : 0 < B := layer_format_bound_pos hm
  have hD : 0 < D := scalar_denominator_pos hm high (lt_trans zero_lt_one hz)
  have hDB : D ≤ B := scalar_denominator_le_layer_format hrm high hh hz hz2
  have hpow : (1 : ℝ) ≤ z ^ (highCount high e) := one_le_pow₀ hz.le
  rw [scalar_product hm hT high (lt_trans zero_lt_one hz)]
  apply (le_div_iff₀ hD).2
  have hBD : (1 / B) * D ≤ 1 := by
    have h := mul_le_mul_of_nonneg_left hDB (div_nonneg zero_le_one hB.le)
    have hcancel : (1 / B) * B = 1 := div_mul_cancel₀ 1 (ne_of_gt hB)
    linarith
  exact hBD.trans hpow

end DegreeSix.GeneralTensor
