import DegreeSix.GeneralCausalClassLimits
import DegreeSix.GeneralTensorInversePowerBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open DegreeSix.GeneralTensor

/-- Both operational error orders hold uniformly for every sufficiently
    large size of the fixed format, without restricting its residue class. -/
theorem modular_eventual_inverse_power_deficit_bounds {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ K : ℝ, 0 ≤ K ∧ ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      (0 ≤ 1 - modularSuccess m T r hr q / (1 / (relaxedMinimum m T q r)^T) ∧
        1 - modularSuccess m T r hr q / (1 / (relaxedMinimum m T q r)^T) ≤
          K / (q : ℝ)^4) ∧
      (0 ≤ 1 / (relaxedMinimum m T q r)^T - modularSuccess m T r hr q ∧
        1 / (relaxedMinimum m T q r)^T - modularSuccess m T r hr q ≤
          K / (q : ℝ)^(T+4)) := by
  obtain ⟨K, hK, Q, hQ, hb⟩ := finite_gh_eventual_tensor_inverse_power_deficits hm hT hr hrm
  refine ⟨K, hK, Q, hQ, ?_⟩
  intro q hq
  have hpos := finite_gh_minima_positive hm hT hr hrm (hQ.trans hq)
  have hid : (1 / (integerMinimum m T q r)^T) / (1 / (relaxedMinimum m T q r)^T) =
      (relaxedMinimum m T q r / integerMinimum m T q r)^T := by
    rw [div_pow]
    field_simp [ne_of_gt hpos.1, ne_of_gt hpos.2.2]
  simpa only [modular_success_spectral_formula (by omega : 0 < m) hT hr q, hid] using hb q hq

end DegreeSix.GeneralCausal
