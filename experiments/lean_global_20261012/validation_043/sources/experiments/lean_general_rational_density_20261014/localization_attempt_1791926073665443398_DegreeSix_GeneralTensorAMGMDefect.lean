import DegreeSix.GeneralTensorGlobalCurvature

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The AM–GM defect directly controls pairwise square-root probability
coordinates.  No upper bound on the coordinates is needed, and zeros are
allowed. The ordered-pair convention counts each unordered pair twice. -/
theorem sqrt_power_pair_le_amgm_defect {T : ℕ} (hT : 0 < T)
    (v : Fin T → ℝ) (hv : ∀ t, 0 ≤ v t) :
    orderedPairEnergy (fun t => Real.sqrt ((v t)^T)) ≤
      2 * (T : ℝ)^2 *
        ((∑ t, (v t)^T) / (T : ℝ) - ∏ t, v t) := by
  have hgeom := product_le_sqrt_average_square hT v hv
  have hvar := sqrt_average_variance_identity hT v hv
  have hden : 0 < 2 * (T : ℝ)^2 := by
    have ht : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
    positivity
  have hdiv : orderedPairEnergy (fun t => Real.sqrt ((v t)^T)) /
      (2 * (T : ℝ)^2) ≤
      (∑ t, (v t)^T) / (T : ℝ) - ∏ t, v t := by
    rw [← hvar]
    linarith
  have h := (div_le_iff₀ hden).mp hdiv
  nlinarith

/-- Weighted square-root pair defect in the genuine multilinear test. -/
def weightedSqrtPowerPairEnergy {m T : ℕ} (A : RealTensor m T)
    (y x : Potential m T) : ℝ :=
  ∑ e, weightedTensor A y e *
    orderedPairEnergy (fun t =>
      Real.sqrt ((dividePotential x y t (e t))^T))

/-- The global weighted square-root energy is bounded by the exact tangent
gap, including boundary competitors. -/
theorem weighted_sqrt_pair_le_tangent_defect {m T : ℕ} (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hx : ∀ t i, 0 ≤ x t i) :
    weightedSqrtPowerPairEnergy A y x ≤
      2 * (T : ℝ)^2 * (amgmTangent A y x - evaluate A x) := by
  have hC := weighted_tensor_nonnegative hA (fun t i => (hy t i).le)
  have hz : ∀ t i, 0 ≤ dividePotential x y t i := by
    intro t i
    exact div_nonneg (hx t i) (hy t i).le
  have hsum : weightedSqrtPowerPairEnergy A y x ≤
      2 * (T : ℝ)^2 *
        (∑ e, weightedTensor A y e *
          amgmDefect (dividePotential x y) e) := by
    unfold weightedSqrtPowerPairEnergy
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    have hlocal := sqrt_power_pair_le_amgm_defect hT
      (fun t => dividePotential x y t (e t)) (fun t => hz t (e t))
    have hweight := mul_le_mul_of_nonneg_left hlocal (hC e)
    convert hweight using 1 <;> simp [amgmDefect, div_eq_mul_inv] <;> ring
  rwa [weighted_defect_identity hT A y x hy] at hsum

/-- The same square-root pair energy restricted to selected cells. -/
def supportSqrtPowerPairEnergy {m T : ℕ} (E : Finset (Cell m T))
    (z : Potential m T) : ℝ :=
  ∑ e ∈ E, orderedPairEnergy (fun t => Real.sqrt ((z t (e t))^T))

theorem sqrt_power_pair_energy_nonnegative {m T : ℕ}
    (z : Potential m T) (e : Cell m T) :
    0 ≤ orderedPairEnergy (fun t => Real.sqrt ((z t (e t))^T)) := by
  unfold orderedPairEnergy
  exact Finset.sum_nonneg (fun _ _ => Finset.sum_nonneg (fun _ _ => sq_nonneg _))

/-- Strictly positive weights on a support transfer its square-root pair
energy to the global AM–GM defect. This assumes no graph connectivity. -/
theorem support_sqrt_pair_le_weighted {m T : ℕ}
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 ≤ y t i)
    (E : Finset (Cell m T)) {c : ℝ} (_hc : 0 ≤ c)
    (hfull : ∀ e ∈ E, c ≤ weightedTensor A y e) :
    c * supportSqrtPowerPairEnergy E (dividePotential x y) ≤
      weightedSqrtPowerPairEnergy A y x := by
  have hC := weighted_tensor_nonnegative hA hy
  unfold supportSqrtPowerPairEnergy weightedSqrtPowerPairEnergy
  rw [Finset.mul_sum]
  have hfirst : (∑ e ∈ E, c *
      orderedPairEnergy (fun t => Real.sqrt ((dividePotential x y t (e t))^T))) ≤
      ∑ e ∈ E, weightedTensor A y e *
        orderedPairEnergy (fun t => Real.sqrt ((dividePotential x y t (e t))^T)) := by
    apply Finset.sum_le_sum
    intro e he
    exact mul_le_mul_of_nonneg_right (hfull e he)
      (sqrt_power_pair_energy_nonnegative _ _)
  have hsecond : (∑ e ∈ E, weightedTensor A y e *
      orderedPairEnergy (fun t => Real.sqrt ((dividePotential x y t (e t))^T))) ≤
      ∑ e, weightedTensor A y e *
        orderedPairEnergy (fun t => Real.sqrt ((dividePotential x y t (e t))^T)) := by
    exact Finset.sum_le_sum_of_subset_of_nonneg (Finset.subset_univ E)
      (fun e _ _ => mul_nonneg (hC e)
        (sqrt_power_pair_energy_nonnegative _ _))
  exact hfirst.trans hsecond

/-- A pointwise, support-weighted AM–GM certificate useful before any
localization or spectral argument. -/
theorem support_sqrt_pair_le_tangent_defect {m T : ℕ} (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (y x : Potential m T) (hy : ∀ t i, 0 < y t i)
    (hx : ∀ t i, 0 ≤ x t i)
    (E : Finset (Cell m T)) {c : ℝ} (hc : 0 ≤ c)
    (hfull : ∀ e ∈ E, c ≤ weightedTensor A y e) :
    c * supportSqrtPowerPairEnergy E (dividePotential x y) ≤
      2 * (T : ℝ)^2 * (amgmTangent A y x - evaluate A x) := by
  exact (support_sqrt_pair_le_weighted hA y x
    (fun t i => (hy t i).le) E hc hfull).trans
      (weighted_sqrt_pair_le_tangent_defect hT hA y x hy hx)

end DegreeSix.GeneralTensor
