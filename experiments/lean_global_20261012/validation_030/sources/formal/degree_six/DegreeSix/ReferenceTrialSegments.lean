import DegreeSix.ReferenceHessianLimit
import DegreeSix.TensorProbabilitySegments

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

def referenceTrial (q : ℕ) (h : Potential) : Potential :=
  referenceProbability q+((q : ℝ)⁻¹)^2•h

theorem potential_coordinate_abs_le_norm (h : Potential) (r : Fin 3) (i : Labels) :
    |h r i|≤‖h‖ :=
  (norm_le_pi_norm (h r) i).trans (norm_le_pi_norm h r)

theorem reference_trial_normalized (q : ℕ) (hq : 6≤q) (h : Potential) (hh : centered h) :
    ∀ r, (∑ i, referenceTrial q h r i)=1 := by
  intro r
  change (∑ i, (referenceProbability q r i+((q : ℝ)⁻¹)^2*h r i))=1
  rw [Finset.sum_add_distrib,← Finset.mul_sum,hh r,(reference_probability_mem q hq).2 r]
  ring

theorem reference_trial_lower (q : ℕ) (hq : 6≤q) (h : Potential)
    (hsmall : ((q : ℝ)⁻¹)^2*‖h‖≤1/64) :
    ∀ r i, (1/64 : ℝ)≤referenceTrial q h r i := by
  intro r i
  have hb := (mul_le_mul_of_nonneg_left (potential_coordinate_abs_le_norm h r i)
    (sq_nonneg ((q : ℝ)⁻¹))).trans hsmall
  have he : |((q : ℝ)⁻¹)^2*h r i|≤1/64 := by
    simpa only [abs_mul,abs_of_nonneg (sq_nonneg ((q : ℝ)⁻¹))] using hb
  have hl := (reference_probability_compact_bounds q hq r i).1
  change (1/64 : ℝ)≤referenceProbability q r i+((q : ℝ)⁻¹)^2*h r i
  linarith [(abs_le.mp he).1]

theorem reference_trial_mem (q : ℕ) (hq : 6≤q) (h : Potential) (hh : centered h)
    (hsmall : ((q : ℝ)⁻¹)^2*‖h‖≤1/64) : referenceTrial q h∈probabilityDomain := by
  exact ⟨fun r i => (by norm_num : (0 : ℝ)≤1/64).trans (reference_trial_lower q hq h hsmall r i),
    reference_trial_normalized q hq h hh⟩

theorem reference_trial_displacement_norm (q : ℕ) (h : Potential) :
    ‖referenceTrial q h-referenceProbability q‖=((q : ℝ)⁻¹)^2*‖h‖ := by
  rw [referenceTrial,add_sub_cancel_left,_root_.norm_smul,Real.norm_eq_abs,
    abs_of_nonneg (sq_nonneg ((q : ℝ)⁻¹))]

theorem reference_trial_scale_tendsto (h : Potential) :
    Tendsto (fun q : ℕ => ((q : ℝ)⁻¹)^2*‖h‖) atTop (𝓝 0) := by
  have hinv : Tendsto (fun q : ℕ => (q : ℝ)⁻¹) atTop (𝓝 0) :=
    tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop
  simpa using (hinv.pow 2).mul_const ‖h‖

theorem reference_trial_eventually_admissible (h : Potential) (hh : centered h) :
    ∀ᶠ q : ℕ in atTop, referenceTrial q h∈probabilityDomain ∧
      ∀ r i, (1/64 : ℝ)≤referenceTrial q h r i ∧ referenceTrial q h r i≤1 := by
  have hsmall := (reference_trial_scale_tendsto h).eventually
    (gt_mem_nhds (by norm_num : (0 : ℝ)<1/64))
  filter_upwards [eventually_ge_atTop (6 : ℕ),hsmall] with q hq hs
  have hp := reference_trial_mem q hq h hh hs.le
  exact ⟨hp,fun r i => ⟨reference_trial_lower q hq h hs.le r i,
    probability_domain_coordinate_upper hp r i⟩⟩

end DegreeSix.Tensor
