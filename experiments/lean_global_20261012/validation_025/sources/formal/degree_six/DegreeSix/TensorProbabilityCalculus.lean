import DegreeSix.LinearPowerPullback
import DegreeSix.TensorDomains

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus Filter

def probabilityPositive : Set Potential := {p | ∀ r i, 0 < p r i}

def cellProjection (e : Cell) : Potential →L[ℝ] EdgePoint :=
  ContinuousLinearMap.pi (fun r =>
    (ContinuousLinearMap.proj (coordinate e r) : (Labels → ℝ) →L[ℝ] ℝ).comp
      (ContinuousLinearMap.proj r : Potential →L[ℝ] (Labels → ℝ)))

theorem cell_projection_apply (e : Cell) (p : Potential) (r : Fin 3) :
    cellProjection e p r=p r (coordinate e r) := rfl

theorem probability_positive_open : IsOpen probabilityPositive := by
  simp only [probabilityPositive,Set.ofPred_forall]
  apply isOpen_iInter_of_finite
  intro r
  apply isOpen_iInter_of_finite
  intro i
  exact isOpen_lt continuous_const ((continuous_apply i).comp (continuous_apply r))

theorem probability_positive_eventually {p : Potential} (hp : p∈probabilityPositive) :
    ∀ᶠ x in 𝓝 p, x∈probabilityPositive := probability_positive_open.mem_nhds hp

theorem cell_projection_positive (e : Cell) {p : Potential} (hp : p∈probabilityPositive) :
    cellProjection e p∈positiveOrthant := fun r => hp r (coordinate e r)

/-- Probabilistic coordinates; no simplex constraint is imposed on the
    ambient function used for its Frechet derivatives. -/
def probabilityObjective (A : RealTensor) (p : Potential) : ℝ :=
  ∑ e, A e * cubeMonomial (cellProjection e p)

def probabilityFirst (A : RealTensor) (p : Potential) : Potential →L[ℝ] ℝ :=
  ∑ e, A e • pullOne (cellProjection e) (powerFirst cubeExponent (cellProjection e p))

def probabilitySecond (A : RealTensor) (p : Potential) : Potential →L[ℝ] (Potential →L[ℝ] ℝ) :=
  ∑ e, A e • pullTwo (cellProjection e) (powerSecond cubeExponent (cellProjection e p))

def probabilityThird (A : RealTensor) (p : Potential) :
    Potential →L[ℝ] (Potential →L[ℝ] (Potential →L[ℝ] ℝ)) :=
  ∑ e, A e • pullThree (cellProjection e) (powerThird cubeExponent (cellProjection e p))

theorem probability_objective_has_fderiv (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive) :
    HasFDerivAt (probabilityObjective A) (probabilityFirst A p) p := by
  have he (e : Cell) := ((power_product_has_fderiv cubeExponent (cell_projection_positive e hp)).comp
    p (cellProjection e).hasFDerivAt).const_mul (A e)
  convert HasFDerivAt.fun_sum (u := Finset.univ) (fun e _ => he e) using 1
  · rfl
  · ext z
    simp [probabilityFirst,pull_one_apply]

theorem probability_objective_fderiv (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive) :
    fderiv ℝ (probabilityObjective A) p=probabilityFirst A p :=
  (probability_objective_has_fderiv A hp).fderiv

theorem probability_first_has_fderiv (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive) :
    HasFDerivAt (probabilityFirst A) (probabilitySecond A p) p := by
  have he (e : Cell) := ((pullOne (cellProjection e)).hasFDerivAt.comp p
    ((power_first_has_fderiv cubeExponent (cell_projection_positive e hp)).comp p
      (cellProjection e).hasFDerivAt)).const_smul (A e)
  convert HasFDerivAt.fun_sum (u := Finset.univ) (fun e _ => he e) using 1
  · rfl
  · ext z w
    simp [probabilitySecond,pull_two_apply,pull_one_apply]

theorem probability_objective_second_fderiv (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive) :
    fderiv ℝ (fderiv ℝ (probabilityObjective A)) p=probabilitySecond A p := by
  have he : fderiv ℝ (probabilityObjective A) =ᶠ[𝓝 p] probabilityFirst A := by
    filter_upwards [probability_positive_eventually hp] with x hx
    exact probability_objective_fderiv A hx
  rw [he.fderiv_eq]
  exact (probability_first_has_fderiv A hp).fderiv

theorem probability_second_has_fderiv (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive) :
    HasFDerivAt (probabilitySecond A) (probabilityThird A p) p := by
  have he (e : Cell) := ((pullTwo (cellProjection e)).hasFDerivAt.comp p
    ((power_second_has_fderiv cubeExponent (cell_projection_positive e hp)).comp p
      (cellProjection e).hasFDerivAt)).const_smul (A e)
  convert HasFDerivAt.fun_sum (u := Finset.univ) (fun e _ => he e) using 1
  · rfl
  · ext z w v
    simp [probabilityThird,pull_three_apply,pull_two_apply]

theorem probability_objective_third_fderiv (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive) :
    fderiv ℝ (fderiv ℝ (fderiv ℝ (probabilityObjective A))) p=probabilityThird A p := by
  have he : fderiv ℝ (fderiv ℝ (probabilityObjective A)) =ᶠ[𝓝 p] probabilitySecond A := by
    filter_upwards [probability_positive_eventually hp] with x hx
    exact probability_objective_second_fderiv A hx
  rw [he.fderiv_eq]
  exact (probability_second_has_fderiv A hp).fderiv

theorem probability_objective_second_apply (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive)
    (z w : Potential) :
    fderiv ℝ (fderiv ℝ (probabilityObjective A)) p z w=
      ∑ e, A e * fderiv ℝ (fderiv ℝ cubeMonomial) (cellProjection e p)
        (cellProjection e z) (cellProjection e w) := by
  rw [probability_objective_second_fderiv A hp]
  simp only [probabilitySecond,sum_apply,smul_apply,smul_eq_mul,pull_two_apply]
  apply Finset.sum_congr rfl
  intro e _
  change A e * _=A e * fderiv ℝ (fderiv ℝ (powerProduct cubeExponent)) _ _ _
  rw [power_product_second_fderiv cubeExponent (cell_projection_positive e hp)]

theorem probability_objective_third_apply (A : RealTensor) {p : Potential} (hp : p∈probabilityPositive)
    (z w v : Potential) :
    fderiv ℝ (fderiv ℝ (fderiv ℝ (probabilityObjective A))) p z w v=
      ∑ e, A e * fderiv ℝ (fderiv ℝ (fderiv ℝ cubeMonomial)) (cellProjection e p)
        (cellProjection e z) (cellProjection e w) (cellProjection e v) := by
  rw [probability_objective_third_fderiv A hp]
  simp only [probabilityThird,sum_apply,smul_apply,smul_eq_mul,pull_three_apply]
  apply Finset.sum_congr rfl
  intro e _
  change A e * _=A e * fderiv ℝ (fderiv ℝ (fderiv ℝ (powerProduct cubeExponent))) _ _ _ _
  rw [power_product_third_fderiv cubeExponent (cell_projection_positive e hp)]

theorem probability_hessian_nonpositive (A : RealTensor) (hA : ∀ e, 0≤A e)
    {p : Potential} (hp : p∈probabilityPositive) (z : Potential) :
    fderiv ℝ (fderiv ℝ (probabilityObjective A)) p z z ≤ 0 := by
  rw [probability_objective_second_apply A hp]
  apply Finset.sum_nonpos
  intro e _
  exact mul_nonpos_of_nonneg_of_nonpos (hA e)
    (cube_monomial_hessian_nonpositive (cell_projection_positive e hp) _)

end DegreeSix.Tensor
