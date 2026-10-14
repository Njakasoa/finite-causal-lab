import DegreeSix.TensorProbabilityPath
import DegreeSix.ScalarSegmentTaylor
import DegreeSix.TensorProbabilityBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus

/-- Remainder after the actual ambient first and second Frechet derivatives. -/
def probabilityTaylorRemainder (A : RealTensor) (p d : Potential) : ℝ :=
  probabilityObjective A (p+d)-probabilityObjective A p-
    fderiv ℝ (probabilityObjective A) p d-
    fderiv ℝ (fderiv ℝ (probabilityObjective A)) p d d/2

theorem probability_taylor_lagrange (A : RealTensor) {p₀ p₁ : Potential}
    {a : ℝ} (ha : 0<a) (h₀ : ∀ r i, a≤p₀ r i) (h₁ : ∀ r i, a≤p₁ r i) :
    ∃ u∈Set.Ioo (0 : ℝ) 1, probabilityTaylorRemainder A p₀ (p₁-p₀)=
      probabilityPathThird A p₀ (p₁-p₀) u/6 := by
  have hp (u : ℝ) (hu : u∈Set.Icc (0 : ℝ) 1) :
      probabilityLine p₀ (p₁-p₀) u∈probabilityPositive :=
    fun r i => ha.trans_le (probability_chord_lower h₀ h₁ hu r i)
  have hzero := hp 0 (by constructor <;> norm_num)
  have hf : ContDiffOn ℝ 3 (probabilityPath A p₀ (p₁-p₀)) (Set.Icc 0 1) :=
    fun u hu => (probability_path_cont_diff_at 3 A p₀ (p₁-p₀) (hp u hu)).contDiffWithinAt
  obtain ⟨u,hu,he⟩ := second_order_segment_lagrange _ hf
    (probability_path_cont_diff_at 2 A p₀ (p₁-p₀) hzero)
  rw [probability_path_deriv A p₀ (p₁-p₀) hzero,
    probability_path_second_deriv A p₀ (p₁-p₀) hzero,
    probability_path_third_iterated_deriv A p₀ (p₁-p₀)
      (hp u ⟨hu.1.le,hu.2.le⟩)] at he
  refine ⟨u,hu,?_⟩
  have hp₀ : p₀∈probabilityPositive := fun r i => ha.trans_le (h₀ r i)
  simpa only [probabilityPath,probabilityPathFirst,probabilityPathSecond,
    probability_line_chord_one,probability_line_zero,probabilityTaylorRemainder,
    add_sub_cancel,probability_objective_fderiv A hp₀,
    probability_objective_second_fderiv A hp₀] using he

theorem probability_third_evaluation_bound (A : RealTensor) (hA : ∀ e, 0≤A e)
    {a : ℝ} (ha : 0<a) {p : Potential} (hl : ∀ r i, a≤p r i)
    (hu : ∀ r i, p r i≤1) (d : Potential) :
    |probabilityThird A p d d d|≤(10*mass A/a^3)*‖d‖^3 := by
  have hp : p∈probabilityPositive := fun r i => ha.trans_le (hl r i)
  have hb := probability_third_norm_bound A hA ha hl hu
  rw [probability_objective_third_fderiv A hp] at hb
  have h₁ := (probabilityThird A p).le_opNorm d
  have h₂ := (probabilityThird A p d).le_opNorm d
  have h₃ := (probabilityThird A p d d).le_opNorm d
  rw [Real.norm_eq_abs] at h₃
  calc
    _≤‖probabilityThird A p d d‖*‖d‖ := h₃
    _≤(‖probabilityThird A p d‖*‖d‖)*‖d‖ :=
      mul_le_mul_of_nonneg_right h₂ (norm_nonneg d)
    _≤((‖probabilityThird A p‖*‖d‖)*‖d‖)*‖d‖ :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right h₁ (norm_nonneg d)) (norm_nonneg d)
    _≤(((10*mass A/a^3)*‖d‖)*‖d‖)*‖d‖ :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_right
        (mul_le_mul_of_nonneg_right hb (norm_nonneg d)) (norm_nonneg d)) (norm_nonneg d)
    _=(10*mass A/a^3)*‖d‖^3 := by ring

theorem probability_taylor_remainder_bound (A : RealTensor) (hA : ∀ e, 0≤A e)
    {a : ℝ} (ha : 0<a) {p₀ p₁ : Potential}
    (h₀ : ∀ r i, a≤p₀ r i) (h₁ : ∀ r i, a≤p₁ r i)
    (u₀ : ∀ r i, p₀ r i≤1) (u₁ : ∀ r i, p₁ r i≤1) :
    |probabilityTaylorRemainder A p₀ (p₁-p₀)|≤
      (5*mass A/(3*a^3))*‖p₁-p₀‖^3 := by
  obtain ⟨u,hu,he⟩ := probability_taylor_lagrange A ha h₀ h₁
  have hs : u∈Set.Icc (0 : ℝ) 1 := ⟨hu.1.le,hu.2.le⟩
  have hb := probability_third_evaluation_bound A hA ha
    (probability_chord_lower h₀ h₁ hs) (probability_chord_upper u₀ u₁ hs) (p₁-p₀)
  rw [he,abs_div,abs_of_pos (by norm_num : (0 : ℝ)<6)]
  change |probabilityThird A (probabilityLine p₀ (p₁-p₀) u) (p₁-p₀) (p₁-p₀) (p₁-p₀)|/6≤_
  calc
    _≤((10*mass A/a^3)*‖p₁-p₀‖^3)/6 := div_le_div_of_nonneg_right hb (by norm_num)
    _=(5*mass A/(3*a^3))*‖p₁-p₀‖^3 := by ring

theorem probability_simplex_taylor_bound (A : RealTensor) (hA : ∀ e, 0≤A e)
    {a : ℝ} (ha : 0<a) {p₀ p₁ : Potential}
    (hp₀ : p₀∈probabilityDomain) (hp₁ : p₁∈probabilityDomain)
    (h₀ : ∀ r i, a≤p₀ r i) (h₁ : ∀ r i, a≤p₁ r i) :
    |probabilityTaylorRemainder A p₀ (p₁-p₀)|≤
      (5*mass A/(3*a^3))*‖p₁-p₀‖^3 :=
  probability_taylor_remainder_bound A hA ha h₀ h₁
    (probability_domain_coordinate_upper hp₀) (probability_domain_coordinate_upper hp₁)

end DegreeSix.Tensor
