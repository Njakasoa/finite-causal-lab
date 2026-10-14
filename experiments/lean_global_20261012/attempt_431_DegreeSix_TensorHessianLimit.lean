import DegreeSix.TensorProbabilityBounds
import DegreeSix.TensorProbabilityBridge
import DegreeSix.TensorPlanBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus Filter

def uniformProbability : Potential := fun _ _ => 1/16

def uniformEdgeProbability : EdgePoint := fun _ => 1/16

theorem uniform_probability_positive : uniformProbability∈probabilityPositive := by
  intro r i
  norm_num [uniformProbability]

theorem uniform_edge_positive : uniformEdgeProbability∈positiveOrthant := by
  intro r
  norm_num [uniformEdgeProbability]

theorem uniform_monomial_value : cubeMonomial uniformEdgeProbability=1/16 := by
  have h := cube_of_cube_root (by norm_num : (0 : ℝ)≤1/16)
  simpa [cubeMonomial,powerProduct,cubeExponent,uniformEdgeProbability,Fin.prod_univ_three,pow_succ] using h

theorem uniform_edge_hessian (z w : EdgePoint) :
    fderiv ℝ (fderiv ℝ cubeMonomial) uniformEdgeProbability z w=-(16/9 : ℝ)*
      ((z 0-z 1)*(w 0-w 1)+(z 0-z 2)*(w 0-w 2)+(z 1-z 2)*(w 1-w 2)) := by
  rw [cube_monomial_hessian uniform_edge_positive,uniform_monomial_value]
  norm_num [uniformEdgeProbability]
  ring

theorem merged_tensor_cell_sum (B : Weights) (f : Cell → ℝ) :
    (∑ e, mergedTensor B e*f e)=total (fun l i j k => B l i j k*f (i,j,k)) := by
  simp only [mergedTensor,total,Fin.sum_univ_two,add_mul,Finset.sum_add_distrib,Fintype.sum_prod_type]

theorem uniform_probability_hessian (B : Weights) (z w : Potential) :
    fderiv ℝ (fderiv ℝ (probabilityObjective (mergedTensor B))) uniformProbability z w=
      -(16/9 : ℝ)*bilinear B z w := by
  rw [probability_objective_second_apply _ uniform_probability_positive]
  have he (e : Cell) : cellProjection e uniformProbability=uniformEdgeProbability := rfl
  simp_rw [he,uniform_edge_hessian]
  let f : Cell → ℝ := fun e =>
    (z 0 e.1-z 1 e.2.1)*(w 0 e.1-w 1 e.2.1)+
    (z 0 e.1-z 2 e.2.2)*(w 0 e.1-w 2 e.2.2)+
    (z 1 e.2.1-z 2 e.2.2)*(w 1 e.2.1-w 2 e.2.2)
  change (∑ e, mergedTensor B e*(-(16/9 : ℝ)*f e))=-(16/9 : ℝ)*bilinear B z w
  have hf : (∑ e, mergedTensor B e*(-(16/9 : ℝ)*f e))=
      -(16/9 : ℝ)*(∑ e, mergedTensor B e*f e) := by
    rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro e _
    ring
  rw [hf,merged_tensor_cell_sum]
  rfl

theorem uniform_probability_hessian_laplace (B : Weights) (z w : Potential) :
    fderiv ℝ (fderiv ℝ (probabilityObjective (mergedTensor B))) uniformProbability z w=
      -(16/9 : ℝ)*dot (laplace B z) w := by
  rw [uniform_probability_hessian,bilinear_laplace]

theorem probability_second_div (q : ℝ) (A : RealTensor) (p : Potential) :
    probabilitySecond (fun e => A e/q) p=q⁻¹ • probabilitySecond A p := by
  unfold probabilitySecond
  rw [Finset.smul_sum]
  apply Finset.sum_congr rfl
  intro e _
  rw [smul_smul]
  congr 1
  ring

/-- Convergence in the nested operator norm, with no positivity or
    connectivity requirement on the tensors or on their limit. Only the
    evaluation points converge to the strictly positive uniform point. -/
theorem probability_normalized_hessian_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℝ) (A : ι → RealTensor) (C : RealTensor) (p : ι → Potential)
    (hA : ∀ e, Tendsto (fun n => A n e/q n) l (𝓝 (C e)))
    (hp : Tendsto p l (𝓝 uniformProbability)) :
    Tendsto (fun n => (q n)⁻¹ • fderiv ℝ (fderiv ℝ (probabilityObjective (A n))) (p n))
      l (𝓝 (probabilitySecond C uniformProbability)) := by
  have hfield : Tendsto (fun n => probabilitySecond (fun e => A n e/q n) (p n))
      l (𝓝 (probabilitySecond C uniformProbability)) := by
    unfold probabilitySecond
    apply tendsto_finsetSum
    intro e _
    apply (hA e).smul
    have hcell : Tendsto (fun n => cellProjection e (p n)) l
        (𝓝 (cellProjection e uniformProbability)) := (cellProjection e).continuous.continuousAt.tendsto.comp hp
    have hsecond := (power_second_has_fderiv cubeExponent
      (cell_projection_positive e uniform_probability_positive)).continuousAt.tendsto.comp hcell
    exact (pullTwo (cellProjection e)).continuous.continuousAt.tendsto.comp hsecond
  apply hfield.congr'
  filter_upwards [hp.eventually (probability_positive_eventually uniform_probability_positive)] with n hn
  rw [probability_objective_second_fderiv _ hn,probability_second_div]

theorem probability_normalized_hessian_bilinear_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℝ) (A : ι → RealTensor) (B : Weights) (p : ι → Potential)
    (hA : ∀ e, Tendsto (fun n => A n e/q n) l (𝓝 (mergedTensor B e)))
    (hp : Tendsto p l (𝓝 uniformProbability)) (z w : Potential) :
    Tendsto (fun n => (q n)⁻¹ * fderiv ℝ (fderiv ℝ (probabilityObjective (A n))) (p n) z w)
      l (𝓝 (-(16/9 : ℝ)*bilinear B z w)) := by
  have h0 := probability_normalized_hessian_limit q A (mergedTensor B) p hA hp
  have h1 := (ContinuousLinearMap.apply ℝ (Potential →L[ℝ] ℝ) z).continuous.continuousAt.tendsto.comp h0
  have h := (ContinuousLinearMap.apply ℝ ℝ w).continuous.continuousAt.tendsto.comp h1
  have he := probability_objective_second_fderiv (mergedTensor B) uniform_probability_positive
  simp only [ContinuousLinearMap.apply_apply,Function.comp_apply,smul_apply,smul_eq_mul] at h
  rw [← he,uniform_probability_hessian] at h
  exact h

end DegreeSix.Tensor
