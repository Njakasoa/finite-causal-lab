import DegreeSix.TensorProbabilityCalculus
import Mathlib.Analysis.Calculus.ContDiff.Operations

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus

theorem cell_objective_cont_diff_at (n : WithTop ℕ∞) (e : Cell) {p : Potential}
    (hp : p∈probabilityPositive) :
    ContDiffAt ℝ n (fun z => cubeMonomial (cellProjection e z)) p := by
  have hc (r : Fin 3) : ContDiffAt ℝ n
      (fun z : Potential => (z r (coordinate e r)) ^ (1/3 : ℝ)) p := by
    have he : ContDiffAt ℝ n (fun z : Potential => z r (coordinate e r)) p :=
      ((ContinuousLinearMap.proj (coordinate e r) : (Labels → ℝ) →L[ℝ] ℝ).comp
        (ContinuousLinearMap.proj r : Potential →L[ℝ] (Labels → ℝ))).contDiff.contDiffAt
    exact he.rpow_const_of_ne (ne_of_gt (hp r (coordinate e r)))
  convert ((hc 0).mul (hc 1)).mul (hc 2) using 1
  funext z
  simp [cubeMonomial,powerProduct,cubeExponent,Fin.prod_univ_three,cell_projection_apply]

theorem probability_objective_cont_diff_at (n : WithTop ℕ∞) (A : RealTensor)
    {p : Potential} (hp : p∈probabilityPositive) :
    ContDiffAt ℝ n (probabilityObjective A) p := by
  unfold probabilityObjective
  exact ContDiffAt.sum (fun e _ => contDiffAt_const.mul (cell_objective_cont_diff_at n e hp))

theorem probability_objective_cont_diff_on (n : WithTop ℕ∞) (A : RealTensor) :
    ContDiffOn ℝ n (probabilityObjective A) probabilityPositive :=
  fun _ hp => (probability_objective_cont_diff_at n A hp).contDiffWithinAt

end DegreeSix.Tensor
