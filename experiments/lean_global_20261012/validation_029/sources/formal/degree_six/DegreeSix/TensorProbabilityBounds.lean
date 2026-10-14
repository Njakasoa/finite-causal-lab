import DegreeSix.TensorProbabilityCalculus
import DegreeSix.CubeMonomialBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.ProbabilityCalculus
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

theorem pull_one_norm_le (P : V →L[ℝ] EdgePoint) (hP : ∀ z, ‖P z‖≤‖z‖)
    (D : EdgePoint →L[ℝ] ℝ) : ‖pullOne P D‖≤‖D‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg D)
  intro z
  rw [pull_one_apply]
  exact (D.le_opNorm _).trans (mul_le_mul_of_nonneg_left (hP z) (norm_nonneg D))

theorem pull_two_norm_le (P : V →L[ℝ] EdgePoint) (hP : ∀ z, ‖P z‖≤‖z‖)
    (D : EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ)) : ‖pullTwo P D‖≤‖D‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg D)
  intro z
  change ‖pullOne P (D (P z))‖≤_
  exact (pull_one_norm_le P hP _).trans ((D.le_opNorm _).trans
    (mul_le_mul_of_nonneg_left (hP z) (norm_nonneg D)))

theorem pull_three_norm_le (P : V →L[ℝ] EdgePoint) (hP : ∀ z, ‖P z‖≤‖z‖)
    (D : EdgePoint →L[ℝ] (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ))) :
    ‖pullThree P D‖≤‖D‖ := by
  apply ContinuousLinearMap.opNorm_le_bound _ (norm_nonneg D)
  intro z
  change ‖pullTwo P (D (P z))‖≤_
  exact (pull_two_norm_le P hP _).trans ((D.le_opNorm _).trans
    (mul_le_mul_of_nonneg_left (hP z) (norm_nonneg D)))

end DegreeSix.ProbabilityCalculus

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus

theorem cell_projection_contraction (e : Cell) (z : Potential) : ‖cellProjection e z‖≤‖z‖ := by
  apply pi_norm_le_iff_of_nonneg (norm_nonneg z) |>.mpr
  intro r
  exact (norm_le_pi_norm (z r) (coordinate e r)).trans (norm_le_pi_norm z r)

theorem probability_second_norm_bound (A : RealTensor) (hA : ∀ e, 0≤A e)
    {a : ℝ} (ha : 0<a) {p : Potential} (hl : ∀ r i, a≤p r i) (hu : ∀ r i, p r i≤1) :
    ‖fderiv ℝ (fderiv ℝ (probabilityObjective A)) p‖≤2*mass A/a^2 := by
  have hp : p∈probabilityPositive := fun r i => ha.trans_le (hl r i)
  rw [probability_objective_second_fderiv A hp]
  unfold probabilitySecond
  calc
    _ ≤ ∑ e, ‖A e • pullTwo (cellProjection e) (powerSecond cubeExponent (cellProjection e p))‖ := norm_sum_le _ _
    _ ≤ ∑ e, A e*(2/a^2) := by
      apply Finset.sum_le_sum
      intro e _
      rw [_root_.norm_smul,Real.norm_eq_abs,abs_of_nonneg (hA e)]
      apply mul_le_mul_of_nonneg_left _ (hA e)
      apply (pull_two_norm_le _ (cell_projection_contraction e) _).trans
      have he := cube_second_fderiv_norm_bound ha (fun r => hl r (coordinate e r)) (fun r => hu r (coordinate e r))
      change ‖fderiv ℝ (fderiv ℝ (powerProduct cubeExponent)) (cellProjection e p)‖≤_ at he
      rwa [power_product_second_fderiv cubeExponent (cell_projection_positive e hp)] at he
    _ = 2*mass A/a^2 := by rw [← Finset.sum_mul]; unfold mass; ring

theorem probability_third_norm_bound (A : RealTensor) (hA : ∀ e, 0≤A e)
    {a : ℝ} (ha : 0<a) {p : Potential} (hl : ∀ r i, a≤p r i) (hu : ∀ r i, p r i≤1) :
    ‖fderiv ℝ (fderiv ℝ (fderiv ℝ (probabilityObjective A))) p‖≤10*mass A/a^3 := by
  have hp : p∈probabilityPositive := fun r i => ha.trans_le (hl r i)
  rw [probability_objective_third_fderiv A hp]
  unfold probabilityThird
  calc
    _ ≤ ∑ e, ‖A e • pullThree (cellProjection e) (powerThird cubeExponent (cellProjection e p))‖ := norm_sum_le _ _
    _ ≤ ∑ e, A e*(10/a^3) := by
      apply Finset.sum_le_sum
      intro e _
      rw [_root_.norm_smul,Real.norm_eq_abs,abs_of_nonneg (hA e)]
      apply mul_le_mul_of_nonneg_left _ (hA e)
      apply (pull_three_norm_le _ (cell_projection_contraction e) _).trans
      have he := cube_third_fderiv_norm_bound ha (fun r => hl r (coordinate e r)) (fun r => hu r (coordinate e r))
      change ‖fderiv ℝ (fderiv ℝ (fderiv ℝ (powerProduct cubeExponent))) (cellProjection e p)‖≤_ at he
      rwa [power_product_third_fderiv cubeExponent (cell_projection_positive e hp)] at he
    _ = 10*mass A/a^3 := by rw [← Finset.sum_mul]; unfold mass; ring

theorem probability_second_mass_bound (q : ℕ) (A : RealTensor) (hA : ∀ e, 0≤A e)
    (hm : mass A=16*(q : ℝ)+10) {a : ℝ} (ha : 0<a) {p : Potential}
    (hl : ∀ r i, a≤p r i) (hu : ∀ r i, p r i≤1) :
    ‖fderiv ℝ (fderiv ℝ (probabilityObjective A)) p‖≤2*(16*(q : ℝ)+10)/a^2 := by
  simpa only [hm] using probability_second_norm_bound A hA ha hl hu

theorem probability_third_mass_bound (q : ℕ) (A : RealTensor) (hA : ∀ e, 0≤A e)
    (hm : mass A=16*(q : ℝ)+10) {a : ℝ} (ha : 0<a) {p : Potential}
    (hl : ∀ r i, a≤p r i) (hu : ∀ r i, p r i≤1) :
    ‖fderiv ℝ (fderiv ℝ (fderiv ℝ (probabilityObjective A))) p‖≤10*(16*(q : ℝ)+10)/a^3 := by
  simpa only [hm] using probability_third_norm_bound A hA ha hl hu

end DegreeSix.Tensor
