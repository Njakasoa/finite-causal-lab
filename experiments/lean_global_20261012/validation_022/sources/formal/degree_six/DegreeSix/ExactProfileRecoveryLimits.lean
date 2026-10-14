import DegreeSix.ExactProfileRecovery
import DegreeSix.PositiveCentralGapUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem recovery_parameter_positive (k : ℕ) : 0 < recoveryParameter k := by
  simp only [recoveryParameter]
  omega

theorem recovery_parameter_tendsto : Tendsto recoveryParameter atTop atTop :=
  tendsto_atTop_mono (fun k => by dsimp [recoveryParameter]; omega) tendsto_id

/-- A finite residue-dependent numerator vanishes after division by any
    divergent natural parameter sequence. The whole sequence is covered. -/
theorem finite_residue_div_limit {m : ℕ} (hm : 0 < m) (f : ℕ → ℝ)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop) :
    Tendsto (fun k => f (k%m)/(q k : ℝ)) atTop (𝓝 (0 : ℝ)) := by
  let S : ℝ := ∑ r : Fin m, |f r|
  have hb (k : ℕ) : |f (k%m)| ≤ S := by
    let r : Fin m := ⟨k%m,Nat.mod_lt k hm⟩
    exact Finset.single_le_sum (f := fun r : Fin m => |f r|)
      (fun r _ => abs_nonneg (f r)) (Finset.mem_univ r)
  have hu : Tendsto (fun k => S*(q k : ℝ)⁻¹) atTop (𝓝 (0 : ℝ)) := by
    simpa using (inverse_natural_sequence_limit q hq).const_mul S
  rw [tendsto_zero_iff_abs_tendsto_zero]
  apply squeeze_zero (fun k => abs_nonneg _) _ hu
  intro k
  rw [abs_div,abs_of_nonneg (show 0 ≤ (q k : ℝ) from Nat.cast_nonneg _),div_eq_mul_inv]
  exact mul_le_mul_of_nonneg_right (hb k) (inv_nonneg.mpr (Nat.cast_nonneg _))

theorem recovery_scaled_cell_formula {C : Weights} {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (k : ℕ) (l : Fin 2) (i j s : Labels) :
    recoveryWeights m H k l i j s/(recoveryParameter k : ℝ)=C l i j s+
      (planTensor (canonicalPlan (k%m)) l i j s-
        (recoveryParameter (k%m) : ℝ)*C l i j s)/(recoveryParameter k : ℝ) := by
  have hq : (recoveryParameter k : ℝ) ≠ 0 := by
    exact_mod_cast (ne_of_gt (recovery_parameter_positive k))
  have he : ((k/m : ℕ) : ℝ)*(45*(m : ℝ))=
      (recoveryParameter k : ℝ)-(recoveryParameter (k%m) : ℝ) := by
    linarith [recovery_parameter_decomposition m k]
  rw [recovery_weights_formula hH,he]
  field_simp
  ring

/-- Every cell converges on all indices. No separate residue subsequence or
    bounded numerical grid is substituted for this limit. -/
theorem recovery_scaled_cell_limit {C : Weights} {m : ℕ} (hm : 0 < m) {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (l : Fin 2) (i j s : Labels) :
    Tendsto (fun k => recoveryWeights m H k l i j s/(recoveryParameter k : ℝ))
      atTop (𝓝 (C l i j s)) := by
  have hz := finite_residue_div_limit hm
    (fun r => planTensor (canonicalPlan r) l i j s-(recoveryParameter r : ℝ)*C l i j s)
    recoveryParameter recovery_parameter_tendsto
  simpa only [recovery_scaled_cell_formula hH,add_zero] using hz.const_add (C l i j s)

theorem recovery_profile_limit {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (r : Fin 3) (i : Labels) :
    Tendsto (fun k => Coupling.margin (recoveryWeights m H k) 0 r i-
      relaxedDegree (recoveryParameter k) r i) atTop (𝓝 (charge r i)) := by
  simpa only [recovery_first_margin hC hH,add_sub_cancel_left] using
    (tendsto_const_nhds : Tendsto (fun _ : ℕ => charge r i) atTop (𝓝 (charge r i)))

/-- Any positive rational feasible coupling has an exact-profile integer
    recovery with the compiled upper asymptotic energy certificate. -/
theorem rational_coupling_integer_minimum_upper (C : Weights) (hC : Feasible C)
    (hr : RationalWeights C) (hp : ∀ e, centralCell e → 0 < mergedTensor C e)
    {R : ℝ} (hR : EnergyBound C charge R) {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ k : ℕ in atTop, (recoveryParameter k : ℝ)^3*
      (integerMinimum (recoveryParameter k)-relaxedMinimum (recoveryParameter k)) < gamma*R+ε := by
  obtain ⟨m,H,hm,hH⟩ := clear_rational_coupling_denominators C hr hC.1
  have hu := positive_central_gap_eventual_upper recoveryParameter recovery_parameter_tendsto
    (recoveryWeights m H) C charge hp
    (Filter.Eventually.of_forall (recovery_weights_nonneg m H))
    (Filter.Eventually.of_forall (recovery_weights_supported hC hH))
    (Filter.Eventually.of_forall (recovery_total_margin hC hH))
    (recovery_scaled_cell_limit hm hH) (recovery_profile_limit hC hH) hR ε hε
  filter_upwards [hu] with k hk
  exact lt_of_le_of_lt (mul_le_mul_of_nonneg_left
    (sub_le_sub_right (integer_minimum_upper_recovery hC hH k) _) (by positivity)) hk

end DegreeSix.Tensor
