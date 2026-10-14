import DegreeSix.TensorProbabilitySmooth
import DegreeSix.TensorProbabilitySegments
import Mathlib.Analysis.Calculus.IteratedDeriv.Defs
import Mathlib.Analysis.Calculus.Deriv.Mul

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

def probabilityPath (A : RealTensor) (p d : Potential) (u : ℝ) : ℝ :=
  probabilityObjective A (probabilityLine p d u)

def probabilityPathFirst (A : RealTensor) (p d : Potential) (u : ℝ) : ℝ :=
  probabilityFirst A (probabilityLine p d u) d

def probabilityPathSecond (A : RealTensor) (p d : Potential) (u : ℝ) : ℝ :=
  probabilitySecond A (probabilityLine p d u) d d

def probabilityPathThird (A : RealTensor) (p d : Potential) (u : ℝ) : ℝ :=
  probabilityThird A (probabilityLine p d u) d d d

theorem probability_line_positive_eventually (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    ∀ᶠ v in 𝓝 u, probabilityLine p d v∈probabilityPositive :=
  (probability_line_cont_diff 0 p d).continuous.continuousAt.eventually
    (probability_positive_eventually hp)

theorem probability_path_cont_diff_at (n : WithTop ℕ∞) (A : RealTensor) (p d : Potential)
    {u : ℝ} (hp : probabilityLine p d u∈probabilityPositive) :
    ContDiffAt ℝ n (probabilityPath A p d) u :=
  (probability_objective_cont_diff_at n A hp).comp u
    (probability_line_cont_diff n p d).contDiffAt

theorem probability_path_has_deriv (A : RealTensor) (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    HasDerivAt (probabilityPath A p d) (probabilityPathFirst A p d u) u :=
  (probability_objective_has_fderiv A hp).comp_hasDerivAt u (probability_line_has_deriv p d u)

theorem probability_path_first_has_deriv (A : RealTensor) (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    HasDerivAt (probabilityPathFirst A p d) (probabilityPathSecond A p d u) u := by
  have hc := (probability_first_has_fderiv A hp).comp_hasDerivAt u (probability_line_has_deriv p d u)
  change HasDerivAt (fun v => probabilityFirst A (probabilityLine p d v) d)
    (probabilitySecond A (probabilityLine p d u) d d) u
  simpa only [Function.comp_apply,map_zero,add_zero] using
    hc.clm_apply (hasDerivAt_const u d)

theorem probability_path_second_has_deriv (A : RealTensor) (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    HasDerivAt (probabilityPathSecond A p d) (probabilityPathThird A p d u) u := by
  have hc := (probability_second_has_fderiv A hp).comp_hasDerivAt u (probability_line_has_deriv p d u)
  have hd : HasDerivAt (fun v => probabilitySecond A (probabilityLine p d v) d)
      (probabilityThird A (probabilityLine p d u) d d) u := by
    simpa only [Function.comp_apply,map_zero,add_zero] using hc.clm_apply (hasDerivAt_const u d)
  change HasDerivAt (fun v => probabilitySecond A (probabilityLine p d v) d d)
    (probabilityThird A (probabilityLine p d u) d d d) u
  simpa only [Function.comp_apply,map_zero,add_zero] using
    hd.clm_apply (hasDerivAt_const u d)

theorem probability_path_deriv (A : RealTensor) (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    deriv (probabilityPath A p d) u=probabilityPathFirst A p d u :=
  (probability_path_has_deriv A p d hp).deriv

theorem probability_path_second_deriv (A : RealTensor) (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    deriv (deriv (probabilityPath A p d)) u=probabilityPathSecond A p d u := by
  have he : deriv (probabilityPath A p d)=ᶠ[𝓝 u] probabilityPathFirst A p d := by
    filter_upwards [probability_line_positive_eventually p d hp] with v hv
    exact probability_path_deriv A p d hv
  rw [he.deriv_eq]
  exact (probability_path_first_has_deriv A p d hp).deriv

theorem probability_path_third_iterated_deriv (A : RealTensor) (p d : Potential) {u : ℝ}
    (hp : probabilityLine p d u∈probabilityPositive) :
    iteratedDeriv 3 (probabilityPath A p d) u=probabilityPathThird A p d u := by
  have he : deriv (deriv (probabilityPath A p d))=ᶠ[𝓝 u] probabilityPathSecond A p d := by
    filter_upwards [probability_line_positive_eventually p d hp] with v hv
    exact probability_path_second_deriv A p d hv
  rw [iteratedDeriv_succ,iteratedDeriv_succ,iteratedDeriv_one,he.deriv_eq]
  exact (probability_path_second_has_deriv A p d hp).deriv

end DegreeSix.Tensor
