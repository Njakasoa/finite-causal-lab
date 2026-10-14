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

theorem scalar_weighted_cell_floor {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (high : Fin m → Bool)
    (hh : highSize high = r) {z : ℝ}
    (hz : 1 < z) (hz2 : z ≤ 2)
    (A : RealTensor m T) (u : ℝ) (hu : 0 ≤ u)
    (e : Cell m T) (hactive : u ≤ A e) :
    u / layerFormatBound m T ≤
      weightedTensor A (scalarPotential high z) e := by
  let P : ℝ := ∏ t, scalarPotential high z t (e t)
  have hB : 0 < layerFormatBound m T := layer_format_bound_pos hm
  have hP : 1 / layerFormatBound m T ≤ P :=
    scalar_product_floor hm hT hrm high hh hz hz2 e
  have hP0 : 0 ≤ P :=
    le_trans (div_nonneg zero_le_one hB.le) hP
  calc
    u / layerFormatBound m T = u * (1 / layerFormatBound m T) := by ring
    _ ≤ u * P := mul_le_mul_of_nonneg_left hP hu
    _ ≤ A e * P := mul_le_mul_of_nonneg_right hactive hP0
    _ = weightedTensor A (scalarPotential high z) e := rfl

/-- Separate lower/upper activity premises imply activity on the exact
dominant support chosen by Euclidean remainder. -/
theorem dominant_cells_active {m T r : ℕ}
    (high : Fin m → Bool) (A : RealTensor m T) (u : ℝ)
    (hlower : ∀ e, highCount high e =
      DegreeSix.GeneralPopulation.IG.layerIndex m T r → u ≤ A e)
    (hupper : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r →
      ∀ e, highCount high e =
        DegreeSix.GeneralPopulation.IG.layerIndex m T r + 1 → u ≤ A e) :
    ∀ e ∈ dominantLayerCells high r, u ≤ A e := by
  intro e he
  by_cases hrem : DegreeSix.GeneralPopulation.IG.layerRemainder m T r = 0
  · have hk : highCount high e =
        DegreeSix.GeneralPopulation.IG.layerIndex m T r := by
      simpa [dominantLayerCells, hrem, exactLayerCells] using he
    exact hlower e hk
  · have hrempos : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r := by omega
    have hk : highCount high e =
        DegreeSix.GeneralPopulation.IG.layerIndex m T r ∨
        highCount high e =
          DegreeSix.GeneralPopulation.IG.layerIndex m T r + 1 := by
      simpa [dominantLayerCells, hrem, adjacentLayerCells] using he
    rcases hk with hk | hk
    · exact hlower e hk
    · exact hupper hrempos e hk

theorem support_power_pair_energy_nonnegative {m T : ℕ}
    (E : Finset (Cell m T)) (z : Potential m T) :
    0 ≤ supportPowerPairEnergy E z := by
  unfold supportPowerPairEnergy
  exact Finset.sum_nonneg (fun e _ => cell_power_pair_energy_nonnegative z e)

theorem dominant_layer_poincare_uniform {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin m → Bool) (hh : highSize high = r)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T) :
    squaredDisplacement x y ≤
      layerGraphFactor m T *
        supportPowerPairEnergy (dominantLayerCells high r)
          (dividePotential x y) := by
  let E : ℝ := supportPowerPairEnergy
    (dominantLayerCells high r) (dividePotential x y)
  have hE : 0 ≤ E := support_power_pair_energy_nonnegative _ _
  have hNm : (0 : ℝ) ≤ ((T * m : ℕ) : ℝ) := Nat.cast_nonneg _
  have hP := dominant_layer_poincare hm hT hr hrm hregular high hh
    x y hy hxunit hyunit
  have hcoeff : (if T = 2 then 16 else 9 : ℝ) ≤ 16 := by
    split_ifs <;> norm_num
  have hprod : 0 ≤ ((T * m : ℕ) : ℝ) * E := mul_nonneg hNm hE
  have hmul := mul_le_mul_of_nonneg_right hcoeff hprod
  change squaredDisplacement x y ≤
    (if T = 2 then 16 else 9 : ℝ) * ((T * m : ℕ) : ℝ) * E at hP
  change squaredDisplacement x y ≤ layerGraphFactor m T * E
  unfold layerGraphFactor
  nlinarith

/-- The curvature coefficient selected to cancel the support transfer. -/
def layerGraphGamma (m T : ℕ) (u : ℝ) : ℝ :=
  u / (8 * (layerFormatBound m T) ^ 2 * (T : ℝ) ^ 2 *
    layerGraphFactor m T)

theorem layer_graph_gamma_pos {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) {u : ℝ} (hu : 0 < u) :
    0 < layerGraphGamma m T u := by
  unfold layerGraphGamma
  have hB := layer_format_bound_pos (T := T) hm
  have hK := layer_graph_factor_pos hm hT
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  positivity

theorem layer_graph_gamma_coefficient {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (u : ℝ) :
    (8 * layerFormatBound m T * (T : ℝ) ^ 2) *
      layerGraphGamma m T u =
        (u / layerFormatBound m T) / layerGraphFactor m T := by
  have hB := layer_format_bound_pos (T := T) hm
  have hK := layer_graph_factor_pos hm hT
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  unfold layerGraphGamma
  field_simp [ne_of_gt hB, ne_of_gt hK, ne_of_gt hTr]

/-- The complete weighted graph inequality for an active dominant GH
support. Every unit test, including a boundary test, is covered. -/
theorem weighted_dominant_layer_hgraph {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin m → Bool) (hh : highSize high = r)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (u : ℝ) (hu : 0 < u)
    (hlower : ∀ e, highCount high e =
      DegreeSix.GeneralPopulation.IG.layerIndex m T r → u ≤ A e)
    (hupper : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r →
      ∀ e, highCount high e =
        DegreeSix.GeneralPopulation.IG.layerIndex m T r + 1 → u ≤ A e)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2)
    (x : Potential m T) (hxunit : x ∈ unitDomain m T) :
    (∀ t i, (dividePotential x (scalarPotential high z) t i) ^ T ≤
      layerFormatBound m T) ∧
    (8 * layerFormatBound m T * (T : ℝ) ^ 2) *
      layerGraphGamma m T u *
        squaredDisplacement x (scalarPotential high z) ≤
      weightedPowerPairEnergy A (scalarPotential high z) x := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  let y : Potential m T := scalarPotential high z
  let B := layerFormatBound m T
  let K := layerGraphFactor m T
  have hB : 0 < B := layer_format_bound_pos hm0
  have hK : 0 < K := layer_graph_factor_pos hm0 hT0
  have hy : ∀ t i, 0 < y t i := scalar_potential_positive hm0 high hz
  have hyunit : y ∈ unitDomain m T :=
    scalar_potential_mem hm0 hT0 high (lt_trans zero_lt_one hz)
  constructor
  · intro t i
    exact scalar_ratio_power_le_format hm0 hT0 hrm.le high hh
      hz hz2 x hxunit t i
  · have hactive : ∀ e ∈ dominantLayerCells high r, u ≤ A e :=
      dominant_cells_active high A u hlower hupper
    have hfull : ∀ e ∈ dominantLayerCells high r,
        u / B ≤ weightedTensor A y e := by
      intro e he
      exact scalar_weighted_cell_floor hm0 hT0 hrm.le high hh hz hz2
        A u hu.le e (hactive e he)
    have hP : squaredDisplacement x y ≤
        K * supportPowerPairEnergy (dominantLayerCells high r)
          (dividePotential x y) :=
      dominant_layer_poincare_uniform hm hT hr hrm hregular
        high hh x y hy hxunit hyunit
    have hW : (u / B) * squaredDisplacement x y ≤
        K * weightedPowerPairEnergy A y x :=
      support_poincare_to_weighted A hA x y
        (fun t i => (hy t i).le) (dominantLayerCells high r)
        K (u / B) hK.le (div_nonneg hu.le hB.le) hfull hP
    have hc := layer_graph_gamma_coefficient hm0 hT0 u
    change (8 * B * (T : ℝ) ^ 2) * layerGraphGamma m T u *
      squaredDisplacement x y ≤ weightedPowerPairEnergy A y x
    rw [hc]
    calc
      (u / B / K) * squaredDisplacement x y =
          ((u / B) * squaredDisplacement x y) / K := by ring
      _ ≤ weightedPowerPairEnergy A y x := by
        apply (div_le_iff₀ hK).2
        nlinarith [hW]

/-- The fixed-format denominator for activity `q/(4·#cells)`. -/
def layerGraphDenominator (m T : ℕ) : ℝ :=
  32 * (Fintype.card (Cell m T) : ℝ) *
    (layerFormatBound m T) ^ 2 * (T : ℝ) ^ 2 *
    layerGraphFactor m T

theorem layer_cell_count_pos {m T : ℕ} (hm : 0 < m) :
    (0 : ℝ) < (Fintype.card (Cell m T) : ℝ) := by
  haveI : Nonempty (Cell m T) := ⟨fun _ => ⟨0, hm⟩⟩
  exact_mod_cast (Fintype.card_pos : 0 < Fintype.card (Cell m T))

theorem layer_graph_denominator_pos {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) :
    0 < layerGraphDenominator m T := by
  have hN := layer_cell_count_pos (T := T) hm
  have hB := layer_format_bound_pos (T := T) hm
  have hK := layer_graph_factor_pos hm hT
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  unfold layerGraphDenominator
  positivity

theorem layer_gamma_eq_q_over_denominator {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (q : ℕ) :
    layerGraphGamma m T
      ((q : ℝ) / (4 * (Fintype.card (Cell m T) : ℝ))) =
    (q : ℝ) / layerGraphDenominator m T := by
  have hN := layer_cell_count_pos (T := T) hm
  have hB := layer_format_bound_pos (T := T) hm
  have hK := layer_graph_factor_pos hm hT
  have hTr : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  unfold layerGraphGamma layerGraphDenominator
  field_simp [ne_of_gt hN, ne_of_gt hB, ne_of_gt hK, ne_of_gt hTr]
  ring

/-- Ready-to-use activity and graph certificate for the integer GH
construction. The same `q/G` is the gamma used by the norm upper bound. -/
theorem finite_gh_weighted_hgraph {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (hq : 0 < q)
    (high : Fin m → Bool) (hh : highSize high = r)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (hlower : ∀ e, highCount high e =
      DegreeSix.GeneralPopulation.IG.layerIndex m T r →
      (q : ℝ) / (4 * (Fintype.card (Cell m T) : ℝ)) ≤ A e)
    (hupper : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r →
      ∀ e, highCount high e =
        DegreeSix.GeneralPopulation.IG.layerIndex m T r + 1 →
        (q : ℝ) / (4 * (Fintype.card (Cell m T) : ℝ)) ≤ A e)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2) :
    0 < layerFormatBound m T ∧
    0 < layerGraphDenominator m T ∧
    0 < (q : ℝ) / layerGraphDenominator m T ∧
    ∀ x : Potential m T, x ∈ unitDomain m T →
      (∀ t i, (dividePotential x (scalarPotential high z) t i) ^ T ≤
        layerFormatBound m T) ∧
      (8 * layerFormatBound m T * (T : ℝ) ^ 2) *
        ((q : ℝ) / layerGraphDenominator m T) *
          squaredDisplacement x (scalarPotential high z) ≤
        weightedPowerPairEnergy A (scalarPotential high z) x := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hB := layer_format_bound_pos (T := T) hm0
  have hG := layer_graph_denominator_pos hm0 hT0
  have hqreal : (0 : ℝ) < (q : ℝ) := by exact_mod_cast hq
  have hN := layer_cell_count_pos (T := T) hm0
  have hu : 0 < (q : ℝ) / (4 * (Fintype.card (Cell m T) : ℝ)) := by
    positivity
  refine ⟨hB, hG, div_pos hqreal hG, ?_⟩
  intro x hx
  have hhgraph := weighted_dominant_layer_hgraph hm hT hr hrm hregular
    high hh A hA _ hu hlower hupper hz hz2 x hx
  rw [layer_gamma_eq_q_over_denominator hm0 hT0 q] at hhgraph
  exact hhgraph

end DegreeSix.GeneralTensor
