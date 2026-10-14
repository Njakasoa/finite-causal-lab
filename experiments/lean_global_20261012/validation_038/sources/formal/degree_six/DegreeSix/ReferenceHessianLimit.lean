import DegreeSix.TensorHessianLimit
import DegreeSix.ReferenceAmplitudeLimits

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus Filter

def referenceProbability (q : ℕ) : Potential := cubeCoordinates (normalizedReference (scalarParameter q))

theorem reference_probability_mem (q : ℕ) (hq : 6≤q) : referenceProbability q∈probabilityDomain :=
  cube_coordinates_mem (normalized_reference_mem (scalar_parameter_small_bounds q hq).1)

theorem reference_probability_compact_bounds (q : ℕ) (hq : 6≤q) :
    ∀ r i, (1/32 : ℝ)≤referenceProbability q r i ∧ referenceProbability q r i≤1 := by
  obtain ⟨ht,hu⟩ := scalar_parameter_small_bounds q hq
  intro r i
  refine ⟨normalized_reference_cube_lower ht hu r i,?_⟩
  have hp := reference_probability_mem q hq
  have h := Finset.single_le_sum (fun j _ => hp.1 r j) (Finset.mem_univ i)
  rwa [hp.2 r] at h

theorem reference_probability_limit : Tendsto referenceProbability atTop (𝓝 uniformProbability) := by
  apply tendsto_pi_nhds.mpr
  intro r
  apply tendsto_pi_nhds.mpr
  intro i
  exact reference_cube_limit r i

theorem reference_hessian_operator_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (C : RealTensor)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (C e))) :
    Tendsto (fun n => (q n : ℝ)⁻¹ • fderiv ℝ (fderiv ℝ (probabilityObjective (A n)))
      (referenceProbability (q n))) l (𝓝 (probabilitySecond C uniformProbability)) :=
  probability_normalized_hessian_limit (fun n => (q n : ℝ)) A C _ hA (reference_probability_limit.comp hq)

theorem reference_hessian_bilinear_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e))) (z w : Potential) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * fderiv ℝ (fderiv ℝ (probabilityObjective (A n)))
      (referenceProbability (q n)) z w) l (𝓝 (-(16/9 : ℝ)*bilinear B z w)) :=
  probability_normalized_hessian_bilinear_limit (fun n => (q n : ℝ)) A B _ hA
    (reference_probability_limit.comp hq) z w

theorem reference_layer_hessian_bilinear_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → Weights) (B : Weights)
    (hA : ∀ r i j k, Tendsto (fun n => A n r i j k/(q n : ℝ)) l (𝓝 (B r i j k)))
    (z w : Potential) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * fderiv ℝ (fderiv ℝ (probabilityObjective (mergedTensor (A n))))
      (referenceProbability (q n)) z w) l (𝓝 (-(16/9 : ℝ)*bilinear B z w)) := by
  apply reference_hessian_bilinear_limit q hq _ B _ z w
  intro e
  simpa only [mergedTensor,Finset.sum_div] using
    tendsto_finsetSum Finset.univ (fun r _ => hA r e.1 e.2.1 e.2.2)

theorem reference_hessian_laplace_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e))) (z w : Potential) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * fderiv ℝ (fderiv ℝ (probabilityObjective (A n)))
      (referenceProbability (q n)) z w) l (𝓝 (-(16/9 : ℝ)*dot (laplace B z) w)) := by
  simpa only [bilinear_laplace] using reference_hessian_bilinear_limit q hq A B hA z w

end DegreeSix.Tensor
