import DegreeSix.TensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open Filter

def positiveRegularization (A : RealTensor) (n : ℕ) : RealTensor :=
  fun e => A e+1/((n : ℝ)+1)

theorem positive_regularization_positive (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (n : ℕ) : ∀ e, 0 < positiveRegularization A n e := by
  intro e
  exact add_pos_of_nonneg_of_pos (hA e) (by unfold positiveRegularization; positivity)

theorem positive_regularization_majorizes (A : RealTensor) (n : ℕ) :
    ∀ e, A e ≤ positiveRegularization A n e := by
  intro e
  exact le_add_of_nonneg_right (by positivity)

theorem positive_regularization_tendsto (A : RealTensor) :
    Tendsto (positiveRegularization A) atTop (𝓝 A) := by
  have ht : Tendsto (fun n : ℕ => (n : ℝ)+1) atTop atTop := by
    exact tendsto_atTop_add_const_right atTop 1 tendsto_natCast_atTop_atTop
  have hi : Tendsto (fun n : ℕ => 1/((n : ℝ)+1)) atTop (𝓝 (0 : ℝ)) := by
    simpa only [one_div] using tendsto_inv_atTop_zero.comp ht
  apply tendsto_pi_nhds.mpr
  intro e
  simpa only [positiveRegularization,add_zero] using tendsto_const_nhds.add hi

theorem positive_regularization_norm_tendsto (A : RealTensor) :
    Tendsto (fun n => norm (positiveRegularization A n)) atTop (𝓝 (norm A)) :=
  norm_continuous.continuousAt.tendsto.comp (positive_regularization_tendsto A)

end DegreeSix.Tensor
