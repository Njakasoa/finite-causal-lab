import DegreeSix.GeneralTensorAMGMDefect
import DegreeSix.GeneralTensorWeightedLayerPoincare
import DegreeSix.GeneralTensorIGCanonicalOrientation
import DegreeSix.GeneralTensorIGCanonicalIncrement
import DegreeSix.GeneralTensorGHAmplitudeBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- A positive tangent-gap curvature localizes every genuine maximizing
amplitude.  The maximum is attained on the closed domain, so the statement
also covers boundary maximizers. No convergence of maximizers is assumed. -/
theorem maximizer_displacement_of_curvature {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (y x : Potential m T)
    (hy : ∀ t i, 0 < y t i)
    (hyunit : y ∈ unitDomain m T) (hxunit : x ∈ unitDomain m T)
    (hmax : evaluate A x = norm A)
    (R gamma : ℝ) (hgamma : 0 < gamma)
    (hcurv : gamma * squaredDisplacement x y ≤
      amgmTangent A y x - evaluate A x) :
    squaredDisplacement x y ≤ residualSquare A y R / gamma^2 := by
  have hbase : evaluate A y ≤ evaluate A x := by
    rw [hmax]
    exact evaluate_le_norm hm hT A hyunit
  have htan := amgm_tangent_residual_form hT A y x hy hyunit hxunit R
  rw [htan] at hcurv
  have hdot : gamma * squaredDisplacement x y ≤
      ∑ t, ∑ i, residualGradient A y R t i *
        powerDisplacement x y t i := by
    linarith
  have hhalf : 0 < gamma / 2 := by positivity
  have hcomp := residual_quadratic_completion hhalf
    (residualGradient A y R) (powerDisplacement x y)
  change (∑ t, ∑ i, residualGradient A y R t i *
      powerDisplacement x y t i) -
      (gamma / 2) * squaredDisplacement x y ≤
      residualSquare A y R / (4 * (gamma / 2)) at hcomp
  have hden : 4 * (gamma / 2) = 2 * gamma := by ring
  rw [hden] at hcomp
  have hstep : (gamma / 2) * squaredDisplacement x y ≤
      residualSquare A y R / (2 * gamma) := by
    linarith
  have hscale := mul_le_mul_of_nonneg_left hstep
    (show 0 ≤ 2 * gamma by positivity)
  have hcancel : (2 * gamma) *
      (residualSquare A y R / (2 * gamma)) =
        residualSquare A y R := by
    field_simp [ne_of_gt hgamma]
  have hpow : 0 < gamma^2 := pow_pos hgamma _
  apply (le_div_iff₀ hpow).2
  rw [← hcancel]
  nlinarith [hscale]

/-- The G033 weighted pair certificate supplies the curvature premise in
the previous lemma. The ratio cap is explicit and valid at the boundary. -/
theorem maximizer_displacement_of_weighted_pair {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hyunit : y ∈ unitDomain m T) (hxunit : x ∈ unitDomain m T)
    (hmax : evaluate A x = norm A) (R B gamma : ℝ)
    (hB : 0 < B) (hgamma : 0 < gamma)
    (hratio : ∀ t i, (dividePotential x y t i)^T ≤ B)
    (hgraph : (8 * B * (T : ℝ)^2) * gamma *
      squaredDisplacement x y ≤ weightedPowerPairEnergy A y x) :
    squaredDisplacement x y ≤ residualSquare A y R / gamma^2 := by
  have hpair := weighted_pair_le_tangent_defect hT hA y x hy hxunit.1 hratio
  have hfactor : 0 < 8 * B * (T : ℝ)^2 := by
    have ht : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
    positivity
  have hcurv : gamma * squaredDisplacement x y ≤
      amgmTangent A y x - evaluate A x := by
    have hcombined := hgraph.trans hpair
    nlinarith
  exact maximizer_displacement_of_curvature hm hT A y x hy hyunit
    hxunit hmax R gamma hgamma hcurv

/-- A support-level localization interface independent of how the support
graph is certified. In particular it applies to mode-dependent high sets
once their row-support Poincaré inequality has been transported. The only
positivity premise is a lower bound on the selected cell weights. -/
theorem support_maximizer_displacement {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hyunit : y ∈ unitDomain m T) (hxunit : x ∈ unitDomain m T)
    (hmax : evaluate A x = norm A) (R : ℝ)
    (E : Finset (Cell m T)) (K c B : ℝ)
    (hK : 0 < K) (hc : 0 < c) (hB : 0 < B)
    (hfull : ∀ e ∈ E, c ≤ weightedTensor A y e)
    (hP : squaredDisplacement x y ≤
      K * supportPowerPairEnergy E (dividePotential x y))
    (hratio : ∀ t i, (dividePotential x y t i)^T ≤ B) :
    squaredDisplacement x y ≤
      residualSquare A y R /
        (c / (K * (8 * B * (T : ℝ)^2)))^2 := by
  have ht : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hden : 0 < K * (8 * B * (T : ℝ)^2) := by positivity
  have hgamma : 0 < c / (K * (8 * B * (T : ℝ)^2)) :=
    div_pos hc hden
  have hweighted : c * squaredDisplacement x y ≤
      K * weightedPowerPairEnergy A y x :=
    support_poincare_to_weighted A hA x y
      (fun t i => (hy t i).le) E K c hK.le hc.le hfull hP
  have hpair := weighted_pair_le_tangent_defect hT hA y x hy hxunit.1 hratio
  have hcombined : c * squaredDisplacement x y ≤
      (K * (8 * B * (T : ℝ)^2)) *
        (amgmTangent A y x - evaluate A x) := by
    have hscaled := mul_le_mul_of_nonneg_left hpair hK.le
    nlinarith [hweighted, hscaled]
  have hcurv : (c / (K * (8 * B * (T : ℝ)^2))) *
      squaredDisplacement x y ≤
        amgmTangent A y x - evaluate A x := by
    calc
      _ = (c * squaredDisplacement x y) /
          (K * (8 * B * (T : ℝ)^2)) := by ring
      _ ≤ amgmTangent A y x - evaluate A x :=
        (div_le_iff₀ hden).mpr (by nlinarith [hcombined])
  exact maximizer_displacement_of_curvature hm hT A y x hy hyunit
    hxunit hmax R _ hgamma hcurv

/-- The dominant support with an independent high set in every mode. -/
def rowDominantLayerCells {m T : ℕ}
    (high : Fin T → Fin m → Bool) (r : ℕ) : Finset (Cell m T) :=
  if DegreeSix.GeneralPopulation.IG.layerRemainder m T r = 0 then
    Finset.univ.filter (fun e =>
      rowHighCount high e = DegreeSix.GeneralPopulation.IG.layerIndex m T r)
  else
    Finset.univ.filter (fun e =>
      rowHighCount high e = DegreeSix.GeneralPopulation.IG.layerIndex m T r ∨
      rowHighCount high e = DegreeSix.GeneralPopulation.IG.layerIndex m T r + 1)

theorem row_dominant_cells_constant {m T : ℕ}
    (high : Fin m → Bool) (r : ℕ) :
    rowDominantLayerCells (fun _ => high : Fin T → Fin m → Bool) r =
      dominantLayerCells high r := by
  by_cases hrem : DegreeSix.GeneralPopulation.IG.layerRemainder m T r = 0
  · ext e
    simp [rowDominantLayerCells, dominantLayerCells, hrem,
      exactLayerCells, ig_row_high_count_constant]
  · ext e
    simp [rowDominantLayerCells, dominantLayerCells, hrem,
      adjacentLayerCells, ig_row_high_count_constant]

theorem squared_displacement_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (x y : Potential m T) :
    squaredDisplacement (relabelPotential σ x) (relabelPotential σ y) =
      squaredDisplacement x y := by
  unfold squaredDisplacement powerDisplacement relabelPotential
  apply Finset.sum_congr rfl
  intro t _
  exact Equiv.sum_comp (σ t)
    (fun i => ((x t i)^T - (y t i)^T)^2)

theorem support_power_pair_relabel_filter {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m)) (p : Cell m T → Prop)
    [DecidablePred p] (x y : Potential m T) :
    supportPowerPairEnergy
      (Finset.univ.filter (fun e => p (cellRelabel σ e)))
      (dividePotential (relabelPotential σ x) (relabelPotential σ y)) =
      supportPowerPairEnergy (Finset.univ.filter p) (dividePotential x y) := by
  unfold supportPowerPairEnergy
  simp only [Finset.sum_filter]
  have hterm (e : Cell m T) :
      cellPowerPairEnergy
        (dividePotential (relabelPotential σ x) (relabelPotential σ y)) e =
      cellPowerPairEnergy (dividePotential x y) (cellRelabel σ e) := rfl
  simp_rw [hterm]
  exact Equiv.sum_comp (cellRelabel σ)
    (fun e => if p e then cellPowerPairEnergy (dividePotential x y) e else 0)

theorem row_dominant_support_power_pair_relabel {m T : ℕ}
    (σ : Fin T → Equiv.Perm (Fin m))
    (high : Fin T → Fin m → Bool) (r : ℕ)
    (x y : Potential m T) :
    supportPowerPairEnergy (rowDominantLayerCells (relabelHigh σ high) r)
      (dividePotential (relabelPotential σ x) (relabelPotential σ y)) =
    supportPowerPairEnergy (rowDominantLayerCells high r)
      (dividePotential x y) := by
  classical
  have hE : rowDominantLayerCells (relabelHigh σ high) r =
      Finset.univ.filter (fun e =>
        cellRelabel σ e ∈ rowDominantLayerCells high r) := by
    ext e
    by_cases hrem : DegreeSix.GeneralPopulation.IG.layerRemainder m T r = 0
    · simp only [rowDominantLayerCells, hrem, ↓reduceIte,
        Finset.mem_filter, Finset.mem_univ, true_and]
      rw [row_high_count_relabel]
    · simp only [rowDominantLayerCells, hrem, ↓reduceIte,
        Finset.mem_filter, Finset.mem_univ, true_and]
      rw [row_high_count_relabel]
  have hU : Finset.univ.filter (fun e =>
      e ∈ rowDominantLayerCells high r) = rowDominantLayerCells high r := by
    ext e
    simp
  rw [hE]
  have h := support_power_pair_relabel_filter σ
    (fun e => e ∈ rowDominantLayerCells high r) x y
  rw [hU] at h
  exact h

/-- The existing complete-layer Poincaré certificate transported through
constructed modewise label permutations. No common high set or connectivity
hypothesis is supplied by the caller. The exceptional `T=2` remainder-zero
format is excluded exactly as in G033. -/
theorem row_dominant_layer_poincare_uniform {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (x y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hxunit : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T) :
    squaredDisplacement x y ≤ layerGraphFactor m T *
      supportPowerPairEnergy (rowDominantLayerCells high r)
        (dividePotential x y) := by
  let t₀ : Fin T := ⟨0, by omega⟩
  let hcanon : Fin m → Bool := high t₀
  have hc : highSize hcanon = r := hh t₀
  let heq : ∀ t, highSize (high t) = highSize hcanon :=
    fun t => (hh t).trans hc.symm
  let σ := canonicalOrientationPermutation high hcanon heq
  have hσ : relabelHigh σ high = fun _ => hcanon :=
    relabel_high_canonical high hcanon heq
  have hP := dominant_layer_poincare_uniform hm hT hr hrm hregular
    hcanon hc (relabelPotential σ x) (relabelPotential σ y)
    (fun t i => hy t (σ t i))
    (unit_domain_relabel σ hxunit) (unit_domain_relabel σ hyunit)
  rw [← row_dominant_cells_constant (T := T) hcanon r] at hP
  rw [← hσ] at hP
  rw [squared_displacement_relabel,
    row_dominant_support_power_pair_relabel] at hP
  exact hP

theorem row_scalar_ratio_power_le_format {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) :
    (dividePotential x (rowScalarPotential high z) t i)^T ≤
      layerFormatBound m T := by
  simpa [dividePotential, rowScalarPotential] using
    scalar_ratio_power_le_format hm hT hrm (high t) (hh t)
      hz hz2 x hx t i

/-- Uniform product floor for a mode-dependent GH reference. -/
theorem row_scalar_product_floor {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2)
    (e : Cell m T) :
    1 / layerFormatBound m T ≤
      ∏ t, rowScalarPotential high z t (e t) := by
  let D : ℝ := ((m-r : ℕ) : ℝ) + (r : ℝ) * z^T
  let B := layerFormatBound m T
  have hB : 0 < B := layer_format_bound_pos hm
  have hD : 0 < D := by
    let t₀ : Fin T := ⟨0, hT⟩
    rw [show D = scalarDenominator (T := T) (high t₀) z from
      (row_scalar_denominator hrm high hh z t₀).symm]
    exact scalar_denominator_pos hm _ (lt_trans zero_lt_one hz)
  have hDB : D ≤ B :=
    finite_gh_denominator_le_format hrm hz hz2
  have hpow : (1 : ℝ) ≤ z^(rowHighCount high e) := one_le_pow₀ hz.le
  rw [row_scalar_product hm hT hrm high hh (lt_trans zero_lt_one hz)]
  apply (le_div_iff₀ hD).2
  have hBD : (1 / B) * D ≤ 1 := by
    have h := mul_le_mul_of_nonneg_left hDB
      (div_nonneg zero_le_one hB.le)
    have hcancel : (1 / B) * B = 1 := div_mul_cancel₀ 1 (ne_of_gt hB)
    linarith
  exact hBD.trans hpow

theorem row_scalar_weighted_cell_floor {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2)
    (A : RealTensor m T) (u : ℝ) (hu : 0 ≤ u)
    (e : Cell m T) (hactive : u ≤ A e) :
    u / layerFormatBound m T ≤
      weightedTensor A (rowScalarPotential high z) e := by
  let P : ℝ := ∏ t, rowScalarPotential high z t (e t)
  have hB : 0 < layerFormatBound m T := layer_format_bound_pos hm
  have hP : 1 / layerFormatBound m T ≤ P :=
    row_scalar_product_floor hm hT hrm high hh hz hz2 e
  have hP0 : 0 ≤ P :=
    le_trans (div_nonneg zero_le_one hB.le) hP
  calc
    u / layerFormatBound m T =
        u * (1 / layerFormatBound m T) := by ring
    _ ≤ u * P := mul_le_mul_of_nonneg_left hP hu
    _ ≤ A e * P := mul_le_mul_of_nonneg_right hactive hP0
    _ = weightedTensor A (rowScalarPotential high z) e := rfl

/-- Localize genuine maximizers for independent high sets in all modes.
The activity hypothesis concerns only the dominant central cells. -/
theorem row_dominant_gh_maximizer_displacement {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (u : ℝ) (hu : 0 < u)
    (hactive : ∀ e ∈ rowDominantLayerCells high r, u ≤ A e)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2)
    (R : ℝ) (x : Potential m T) (hx : x ∈ unitDomain m T)
    (hmax : evaluate A x = norm A) :
    squaredDisplacement x (rowScalarPotential high z) ≤
      residualSquare A (rowScalarPotential high z) R /
        (layerGraphGamma m T u)^2 := by
  let y : Potential m T := rowScalarPotential high z
  let B := layerFormatBound m T
  let K := layerGraphFactor m T
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hB : 0 < B := layer_format_bound_pos hm0
  have hK : 0 < K := layer_graph_factor_pos hm0 hT0
  have hy : ∀ t i, 0 < y t i :=
    row_scalar_potential_pos hm0 high (lt_trans zero_lt_one hz)
  have hyunit : y ∈ unitDomain m T :=
    row_scalar_mem hm0 hT0 high (lt_trans zero_lt_one hz)
  have hratio : ∀ t i, (dividePotential x y t i)^T ≤ B := by
    intro t i
    exact row_scalar_ratio_power_le_format hm0 hT0 hrm.le high hh
      hz hz2 x hx t i
  have hfull : ∀ e ∈ rowDominantLayerCells high r,
      u / B ≤ weightedTensor A y e := by
    intro e he
    exact row_scalar_weighted_cell_floor hm0 hT0 hrm.le high hh
      hz hz2 A u hu.le e (hactive e he)
  have hP : squaredDisplacement x y ≤ K *
      supportPowerPairEnergy (rowDominantLayerCells high r)
        (dividePotential x y) :=
    row_dominant_layer_poincare_uniform hm hT hr hrm hregular
      high hh x y hy hx hyunit
  have hW : (u / B) * squaredDisplacement x y ≤
      K * weightedPowerPairEnergy A y x :=
    support_poincare_to_weighted A hA x y
      (fun t i => (hy t i).le) (rowDominantLayerCells high r)
      K (u / B) hK.le (div_nonneg hu.le hB.le) hfull hP
  have hgraph : (8 * B * (T : ℝ)^2) *
      layerGraphGamma m T u * squaredDisplacement x y ≤
      weightedPowerPairEnergy A y x := by
    rw [layer_graph_gamma_coefficient hm0 hT0 u]
    calc
      (u / B / K) * squaredDisplacement x y =
          ((u / B) * squaredDisplacement x y) / K := by ring
      _ ≤ weightedPowerPairEnergy A y x := by
        apply (div_le_iff₀ hK).2
        nlinarith [hW]
  exact maximizer_displacement_of_weighted_pair hm0 hT0 A hA
    y x hy hyunit hx hmax R B (layerGraphGamma m T u)
    hB (layer_graph_gamma_pos hm0 hT0 hu) hratio hgraph

/-- Convert the amplitude residual used in the singular IG expansion to
the gradient of the global AM–GM tangent. -/
theorem residual_gradient_eq_amplitude_residual {m T : ℕ}
    (hT : 0 < T) (A : RealTensor m T)
    (y : Potential m T) (hy : ∀ t i, 0 < y t i)
    (value : ℝ) (t : Fin T) (i : Fin m) :
    residualGradient A y value t i =
      amplitudeResidualGeneral A y value t i /
        ((T : ℝ) * (y t i)^T) := by
  have ht : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hT)
  have hyp : (y t i)^T ≠ 0 := pow_ne_zero _ (ne_of_gt (hy t i))
  unfold residualGradient tangentCoefficient amplitudeResidualGeneral
  field_simp [ht, hyp]

/-- Exact GH tangent residual for independent high sets and the constructed
positive root. The denominator is at least one in every coordinate. -/
theorem gh_row_residual_gradient_exact {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)
    (t : Fin T) (i : Fin m) :
    residualGradient (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) t i =
    -(ghAmplitudeRoot hm hT hr hrm q)^(finiteGHK m T r q) *
      (ghAmplitudeRoot hm hT hr hrm q - 1) *
        centeredLayerDeviation r q A high t i /
        ((T : ℝ) * (if high t i = true then
          (ghAmplitudeRoot hm hT hr hrm q)^T else 1)) := by
  let z := ghAmplitudeRoot hm hT hr hrm q
  let y := ghAmplitudePotential hm hT hr hrm high q
  let D : ℝ := ((m-r : ℕ) : ℝ) + (r : ℝ)*z^T
  let S : ℝ := if high t i = true then z^T else 1
  have hz : 0 < z := lt_trans zero_lt_one
    (finite_gh_positive_root_spec hm hT hr hrm hq).1
  have hD : 0 < D := by
    dsimp [D]
    have hl : (0 : ℝ) < ((m-r : ℕ) : ℝ) := by
      exact_mod_cast (Nat.sub_pos_of_lt hrm)
    positivity
  have hS : 0 < S := by
    dsimp [S]
    split_ifs <;> positivity
  have ht : (T : ℝ) ≠ 0 := by exact_mod_cast
    (Nat.ne_of_gt (show 0 < T by omega))
  have hy : ∀ t i, 0 < y t i :=
    row_scalar_potential_pos (by omega : 0 < m) high hz
  have hp : (y t i)^T = S / D := by
    simpa only [y, ghAmplitudePotential, z, S, D] using
      row_scalar_potential_pow (by omega : 0 < m)
        (by omega : 0 < T) hrm.le high hh hz t i
  have hres := gh_amplitude_residual_exact hm hT hr hrm hq A hA
    high hh hmargin hsupport t i
  have hres' : amplitudeResidualGeneral (integerToReal A) y
      (evaluate (integerToReal A) y) t i =
      -(z^(finiteGHK m T r q)) * (z-1) *
        centeredLayerDeviation r q A high t i / D := by
    exact hres
  rw [residual_gradient_eq_amplitude_residual
    (show 0 < T by omega) (integerToReal A) y hy
    (evaluate (integerToReal A) y) t i]
  change amplitudeResidualGeneral (integerToReal A) y
      (evaluate (integerToReal A) y) t i / ((T : ℝ) * (y t i)^T) = _
  rw [hres', hp]
  change (-(z^(finiteGHK m T r q)) * (z-1) *
      centeredLayerDeviation r q A high t i / D) /
      ((T : ℝ) * (S / D)) =
    -(z^(finiteGHK m T r q)) * (z-1) *
      centeredLayerDeviation r q A high t i /
        ((T : ℝ) * S)
  field_simp [ne_of_gt hD, ne_of_gt hS, ht]

/-- A bounded centered profile yields a coordinatewise `1/q` GH tangent
residual. The bound follows from the exact identity and constructed root. -/
theorem gh_row_residual_gradient_le_inv_q {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)
    (D : ℝ) (_hD : 0 ≤ D)
    (hprofile : ∀ t i, |centeredLayerDeviation r q A high t i| ≤ D)
    (t : Fin T) (i : Fin m) :
    |residualGradient (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) t i| ≤
      (2 : ℝ)^T * D / (q : ℝ) := by
  let z := ghAmplitudeRoot hm hT hr hrm q
  let k := finiteGHK m T r q
  let S : ℝ := if high t i = true then z^T else 1
  let δ := centeredLayerDeviation r q A high t i
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast
    (show 0 < q by omega)
  have hq1 : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hs := finite_gh_positive_root_spec hm hT hr hrm hq
  have hz : 1 < z := hs.1
  have hzupper := finite_gh_root_lt_one_add_inv hm hT hq hr hrm
    z hz hs.2.1 hs.2.2
  have hz2 : z ≤ 2 := by
    have hqinv : 1 / (q : ℝ) ≤ 1 :=
      (div_le_iff₀ hq0).2 (by linarith)
    linarith
  have hzd : 0 ≤ z - 1 ∧ z - 1 ≤ 1 / (q : ℝ) := by
    constructor <;> linarith
  have hk : k < T := finite_gh_k_lt (by omega : 0 < T)
    (by omega : 0 < m) hrm (by omega : 0 < q)
  have hzk : z^k ≤ (2 : ℝ)^T :=
    (pow_le_pow_left₀ (by linarith : 0 ≤ z) hz2 k).trans
      (pow_le_pow_right₀ (by norm_num) hk.le)
  have hS : 1 ≤ S := by
    dsimp [S]
    split_ifs
    · exact one_le_pow₀ hz.le
    · rfl
  have ht : (1 : ℝ) ≤ (T : ℝ) := by exact_mod_cast
    (show 1 ≤ T by omega)
  have hden : 1 ≤ (T : ℝ) * S := by nlinarith
  have hden0 : 0 < (T : ℝ) * S := by linarith
  have hδ : |δ| ≤ D := hprofile t i
  have hnum0 : 0 ≤ z^k * (z-1) * |δ| := by positivity
  have hnum : z^k * (z-1) * |δ| ≤ (2 : ℝ)^T * D / (q : ℝ) := by
    have hsmall : (z-1) * |δ| ≤ (1 / (q : ℝ)) * D := by
      calc
        (z-1) * |δ| ≤ (1 / (q : ℝ)) * |δ| :=
          mul_le_mul_of_nonneg_right hzd.2 (abs_nonneg δ)
        _ ≤ (1 / (q : ℝ)) * D :=
          mul_le_mul_of_nonneg_left hδ (by positivity)
    calc
      z^k * (z-1) * |δ| = z^k * ((z-1) * |δ|) := by ring
      _ ≤ (2 : ℝ)^T * ((z-1) * |δ|) :=
        mul_le_mul_of_nonneg_right hzk
          (mul_nonneg hzd.1 (abs_nonneg δ))
      _ ≤ (2 : ℝ)^T * ((1 / (q : ℝ)) * D) :=
        mul_le_mul_of_nonneg_left hsmall (by positivity)
      _ = (2 : ℝ)^T * D / (q : ℝ) := by ring
  have hexact := gh_row_residual_gradient_exact hm hT hr hrm hq
    A hA high hh hmargin hsupport t i
  have habs : |residualGradient (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) t i| =
      z^k * (z-1) * |δ| / ((T : ℝ) * S) := by
    rw [hexact]
    dsimp only [z, k, S, δ]
    rw [abs_div, abs_mul, abs_mul, abs_neg,
      abs_of_pos (pow_pos (by linarith : 0 < z) _),
      abs_of_nonneg hzd.1, abs_of_pos hden0]
  rw [habs]
  calc
    z^k * (z-1) * |δ| / ((T : ℝ) * S) ≤
        z^k * (z-1) * |δ| := by
      apply (div_le_iff₀ hden0).2
      nlinarith [mul_nonneg hnum0 (sub_nonneg.mpr hden)]
    _ ≤ (2 : ℝ)^T * D / (q : ℝ) := hnum

/-- Full residual-square control from the exact centered GH profile. -/
theorem gh_row_residual_square_le_inv_q_sq {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)
    (D : ℝ) (hD : 0 ≤ D)
    (hprofile : ∀ t i, |centeredLayerDeviation r q A high t i| ≤ D) :
    residualSquare (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) ≤
      ((T*m : ℕ) : ℝ) * (((2 : ℝ)^T * D) / (q : ℝ))^2 := by
  let M : ℝ := ((2 : ℝ)^T * D) / (q : ℝ)
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast
    (show 0 < q by omega)
  have hM : 0 ≤ M := by dsimp [M]; positivity
  have hcoord (t : Fin T) (i : Fin m) :
      (residualGradient (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)
        (evaluate (integerToReal A)
          (ghAmplitudePotential hm hT hr hrm high q)) t i)^2 ≤ M^2 := by
    have hc : |residualGradient (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)
        (evaluate (integerToReal A)
          (ghAmplitudePotential hm hT hr hrm high q)) t i| ≤ M :=
      gh_row_residual_gradient_le_inv_q hm hT hr hrm hq A hA
        high hh hmargin hsupport D hD hprofile t i
    have hpos := abs_nonneg (residualGradient (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) t i)
    rw [← sq_abs]
    nlinarith
  unfold residualSquare
  calc
    (∑ t, ∑ i, (residualGradient (integerToReal A)
      (ghAmplitudePotential hm hT hr hrm high q)
      (evaluate (integerToReal A)
        (ghAmplitudePotential hm hT hr hrm high q)) t i)^2) ≤
        ∑ _t : Fin T, ∑ _i : Fin m, M^2 :=
      Finset.sum_le_sum (fun t _ => Finset.sum_le_sum (fun i _ => hcoord t i))
    _ = ((T*m : ℕ) : ℝ) * M^2 := by
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul]
      push_cast
      ring

theorem layer_graph_gamma_scale {m T : ℕ} (q : ℕ) (a : ℝ) :
    layerGraphGamma m T ((q : ℝ) * a) =
      (q : ℝ) * layerGraphGamma m T a := by
  unfold layerGraphGamma
  ring

theorem gh_amplitude_root_le_two {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) :
    ghAmplitudeRoot hm hT hr hrm q ≤ 2 := by
  let z := ghAmplitudeRoot hm hT hr hrm q
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast
    (show 0 < q by omega)
  have hq1 : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hs := finite_gh_positive_root_spec hm hT hr hrm hq
  have hzupper := finite_gh_root_lt_one_add_inv hm hT hq hr hrm
    z hs.1 hs.2.1 hs.2.2
  have hqinv : 1 / (q : ℝ) ≤ 1 :=
    (div_le_iff₀ hq0).2 (by linarith)
  linarith

/-- For a true integer GH tensor with a bounded centered profile and
activity proportional to q on every dominant central cell, all genuine
norm maximizers localize at scale q⁻² in probability coordinates. -/
theorem gh_row_maximizer_q4_displacement {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)
    (D a : ℝ) (hD : 0 ≤ D) (ha : 0 < a)
    (hprofile : ∀ t i, |centeredLayerDeviation r q A high t i| ≤ D)
    (hactive : ∀ e ∈ rowDominantLayerCells high r,
      (q : ℝ) * a ≤ integerToReal A e)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (hmax : evaluate (integerToReal A) x = norm (integerToReal A)) :
    (q : ℝ)^4 * squaredDisplacement x
      (ghAmplitudePotential hm hT hr hrm high q) ≤
      ((T*m : ℕ) : ℝ) * ((2 : ℝ)^T * D)^2 /
        (layerGraphGamma m T a)^2 := by
  let Q : ℝ := q
  let y := ghAmplitudePotential hm hT hr hrm high q
  let G := layerGraphGamma m T a
  let S := residualSquare (integerToReal A) y
    (evaluate (integerToReal A) y)
  let C := ((T*m : ℕ) : ℝ) * ((2 : ℝ)^T * D)^2
  have hq0 : 0 < Q := by dsimp [Q]; exact_mod_cast
    (show 0 < q by omega)
  have hG : 0 < G := layer_graph_gamma_pos
    (by omega : 0 < m) (by omega : 0 < T) ha
  have hz := (finite_gh_positive_root_spec hm hT hr hrm hq).1
  have hz2 := gh_amplitude_root_le_two hm hT hr hrm hq
  have hloc := row_dominant_gh_maximizer_displacement hm hT hr hrm
    hregular high hh (integerToReal A) (fun _ => Nat.cast_nonneg _)
    (Q*a) (mul_pos hq0 ha) hactive hz hz2
    (evaluate (integerToReal A) y) x hx hmax
  change squaredDisplacement x y ≤ S /
    (layerGraphGamma m T (Q*a))^2 at hloc
  rw [layer_graph_gamma_scale] at hloc
  have hres := gh_row_residual_square_le_inv_q_sq hm hT hr hrm
    hq A hA high hh hmargin hsupport D hD hprofile
  change S ≤ ((T*m : ℕ) : ℝ) * (((2 : ℝ)^T*D)/Q)^2 at hres
  have hresScaled : Q^2 * S ≤ C := by
    have hmul := mul_le_mul_of_nonneg_left hres (sq_nonneg Q)
    have hcancel : Q^2 *
        (((T*m : ℕ) : ℝ) * (((2 : ℝ)^T*D)/Q)^2) = C := by
      dsimp [C]
      field_simp [ne_of_gt hq0]
    rwa [hcancel] at hmul
  have hden : 0 < (Q*G)^2 := pow_pos (mul_pos hq0 hG) _
  have hlocCross : (Q*G)^2 * squaredDisplacement x y ≤ S := by
    have h := (le_div_iff₀ hden).mp hloc
    nlinarith
  have hcombine : G^2 * (Q^4 * squaredDisplacement x y) ≤ C := by
    have hmul := mul_le_mul_of_nonneg_left hlocCross (sq_nonneg Q)
    nlinarith [hresScaled, hmul]
  have hG2 : 0 < G^2 := pow_pos hG _
  apply (le_div_iff₀ hG2).2
  nlinarith [hcombine]

/-- A positive limiting cell tensor and a uniform finite cell offset imply
the central activity hypothesis at an explicit finite q threshold. -/
theorem positive_limit_cell_activity {m T r q : ℕ}
    (high : Fin T → Fin m → Bool)
    (A : IntegerTensor m T) (B : RealTensor m T)
    (b K : ℝ) (_hb : 0 < b) (_hK : 0 ≤ K)
    (hB : ∀ e ∈ rowDominantLayerCells high r, b ≤ B e)
    (hoffset : ∀ e, |integerToReal A e - (q : ℝ) * B e| ≤ K)
    (hqK : 2*K ≤ (q : ℝ)*b) :
    ∀ e ∈ rowDominantLayerCells high r,
      (q : ℝ)*(b/2) ≤ integerToReal A e := by
  intro e he
  have hcell := (abs_le.mp (hoffset e)).1
  have hposq : (0 : ℝ) ≤ (q : ℝ) := Nat.cast_nonneg _
  have hBscaled := mul_le_mul_of_nonneg_left (hB e he) hposq
  nlinarith

/-- A fixed positive limiting tensor and a fixed cellwise recovery offset
give the q⁴ localization estimate for every true norm maximizer of the
recovered natural tensor. No maximizer convergence is an input. -/
theorem gh_row_maximizer_q4_of_positive_limit {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (hq : 1 ≤ q) (A : IntegerTensor m T)
    (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i, naturalMargin A t i =
      if high t i = true then q+1 else q)
    (hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → A e = 0)
    (D : ℝ) (hD : 0 ≤ D)
    (hprofile : ∀ t i, |centeredLayerDeviation r q A high t i| ≤ D)
    (B : RealTensor m T) (b K : ℝ) (hb : 0 < b) (hK : 0 ≤ K)
    (hB : ∀ e ∈ rowDominantLayerCells high r, b ≤ B e)
    (hoffset : ∀ e, |integerToReal A e - (q : ℝ) * B e| ≤ K)
    (hqK : 2*K ≤ (q : ℝ)*b)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (hmax : evaluate (integerToReal A) x = norm (integerToReal A)) :
    (q : ℝ)^4 * squaredDisplacement x
      (ghAmplitudePotential hm hT hr hrm high q) ≤
      ((T*m : ℕ) : ℝ) * ((2 : ℝ)^T * D)^2 /
        (layerGraphGamma m T (b/2))^2 := by
  have hactive := positive_limit_cell_activity high A B b K hb hK
    hB hoffset hqK
  exact gh_row_maximizer_q4_displacement hm hT hr hrm hregular
    hq A hA high hh hmargin hsupport D (b/2) hD
    (by positivity) hprofile hactive x hx hmax

/-- Membership in the finite G034 profile family supplies precisely the
coordinate bound consumed by the q⁴ localization theorem. -/
theorem centered_profile_family_coordinate_bound {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (δ : Fin T → Fin m → ℝ)
    (hδ : δ ∈ centeredLayerProfileFamily m T r D) :
    ∀ t i, |δ t i| ≤ D := by
  rcases hδ with ⟨z, hz, rfl⟩
  have hscaleNat : 0 < centeredLayerScale m T r := by
    unfold centeredLayerScale
    exact Nat.mul_pos (Nat.mul_pos hT hr) (Nat.sub_pos_of_lt hrm)
  have hscale : (0 : ℝ) < (centeredLayerScale m T r : ℝ) := by
    exact_mod_cast hscaleNat
  intro t i
  have hb : |(z t i : ℝ)| ≤ (centeredLayerScale m T r : ℝ) * D :=
    hz t i
  rw [abs_div, abs_of_pos hscale]
  exact (div_le_iff₀ hscale).2 (by nlinarith)

/-- On a strictly active dominant GH support, the actual norm maximizer
lies in an explicit probability-coordinate ball around the positive scalar
reference. The regularity condition records the sparse `T=2` exception. -/
theorem dominant_gh_maximizer_displacement {m T r : ℕ}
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
    (R : ℝ) (x : Potential m T) (hx : x ∈ unitDomain m T)
    (hmax : evaluate A x = norm A) :
    squaredDisplacement x (scalarPotential high z) ≤
      residualSquare A (scalarPotential high z) R /
        (layerGraphGamma m T u)^2 := by
  have hcert := weighted_dominant_layer_hgraph hm hT hr hrm hregular
    high hh A hA u hu hlower hupper hz hz2 x hx
  have hy : ∀ (t : Fin T) (i : Fin m),
      0 < scalarPotential (T := T) high z t i :=
    scalar_potential_positive (T := T) (by omega : 0 < m) high hz
  have hyunit : scalarPotential high z ∈ unitDomain m T :=
    scalar_potential_mem (by omega : 0 < m) (by omega : 0 < T)
      high (lt_trans zero_lt_one hz)
  exact maximizer_displacement_of_weighted_pair
    (by omega : 0 < m) (by omega : 0 < T) A hA
    (scalarPotential high z) x hy hyunit hx hmax R
    (layerFormatBound m T) (layerGraphGamma m T u)
    (layer_format_bound_pos (by omega : 0 < m))
    (layer_graph_gamma_pos (by omega : 0 < m)
      (by omega : 0 < T) hu) hcert.1 hcert.2

/-- Attain a genuine norm maximizer together with its localization bound;
the maximizing amplitude is constructed, not given as a limiting oracle. -/
theorem dominant_gh_localized_maximizer_exists {m T r : ℕ}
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
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2) (R : ℝ) :
    ∃ x : Potential m T, x ∈ unitDomain m T ∧
      evaluate A x = norm A ∧
      squaredDisplacement x (scalarPotential high z) ≤
        residualSquare A (scalarPotential high z) R /
          (layerGraphGamma m T u)^2 := by
  obtain ⟨x, hx, _, hmax⟩ := norm_maximizer
    (by omega : 0 < m) (by omega : 0 < T) A
  exact ⟨x, hx, hmax.symm,
    dominant_gh_maximizer_displacement hm hT hr hrm hregular high hh
      A hA u hu hlower hupper hz hz2 R x hx hmax.symm⟩

end DegreeSix.GeneralTensor
