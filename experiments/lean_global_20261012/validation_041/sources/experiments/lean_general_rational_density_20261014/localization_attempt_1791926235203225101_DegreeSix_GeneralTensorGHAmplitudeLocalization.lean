import DegreeSix.GeneralTensorAMGMDefect
import DegreeSix.GeneralTensorWeightedLayerPoincare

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
