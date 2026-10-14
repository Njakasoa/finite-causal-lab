import DegreeSix.TensorCoordinateHessian
import DegreeSix.TensorResidualGradient
import DegreeSix.TensorCellCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling DegreeSix.Balancing Filter

theorem probability_coordinate_amplitude_residual (A : RealTensor) {y : Potential}
    (hy : ∀ r i, 0<y r i) (value : ℝ) (r : Fin 3) (i : Labels) :
    fderiv ℝ (probabilityObjective A) (cubeCoordinates y) (coordinateBasis r i)-value/3=
      amplitudeResidual A y value r i/(3*(y r i)^3) := by
  rw [probability_coordinate_on_cubes A hy]
  unfold amplitudeResidual
  field_simp [ne_of_gt (hy r i)]

theorem reference_residual_coordinate_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (δ : Potential)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) (r : Fin 3) (i : Labels) :
    Tendsto (fun n => (q n : ℝ)*(fderiv ℝ (probabilityObjective (mergedTensor (B n)))
      (referenceProbability (q n)) (coordinateBasis r i)-relaxedMinimum (q n)/3))
      l (𝓝 (-(15/128 : ℝ)*δ r i)) := by
  have hn := reference_amplitude_residual_limit q hq B δ hs hm hδ r i
  have hd : Tendsto (fun n => 3*(normalizedReference (scalarParameter (q n)) r i)^3)
      l (𝓝 (3/16 : ℝ)) := by
    convert (tendsto_const_nhds (x := (3 : ℝ))).mul ((reference_cube_limit r i).comp hq) using 1 <;> norm_num
  have hdiv : Tendsto (fun n => (q n : ℝ)*amplitudeResidual (mergedTensor (B n))
      (normalizedReference (scalarParameter (q n))) (relaxedMinimum (q n)) r i/
        (3*(normalizedReference (scalarParameter (q n)) r i)^3))
      l (𝓝 (-(15/128 : ℝ)*δ r i)) := by
    convert hn.div hd (by norm_num : (3/16 : ℝ)≠0) using 1
    norm_num [scalarSlope]
    ring
  apply hdiv.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hqn
  rw [referenceProbability,probability_coordinate_amplitude_residual _
    (normalized_reference_positive (scalar_parameter_small_bounds (q n) hqn).1)]
  ring

theorem reference_hessian_coordinate_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e)))
    (r s : Fin 3) (i j : Labels) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * probabilityHessianCoordinate (A n)
      (referenceProbability (q n)) r i s j)
      l (𝓝 (probabilityHessianCoordinate (mergedTensor B) uniformProbability r i s j)) := by
  simpa only [probabilityHessianCoordinate,uniform_probability_hessian] using
    reference_hessian_bilinear_limit q hq A B hA (coordinateBasis r i) (coordinateBasis s j)

theorem reference_hessian_diagonal_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e)))
    (r : Fin 3) (i : Labels) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * probabilityHessianCoordinate (A n)
      (referenceProbability (q n)) r i r i)
      l (𝓝 (-(32/9 : ℝ)*(Coupling.margin B 0 r i+Coupling.margin B 1 r i))) := by
  simpa only [uniform_hessian_coordinate_diagonal] using reference_hessian_coordinate_limit q hq A B hA r r i i

theorem reference_hessian_same_mode_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e)))
    (r : Fin 3) (i j : Labels) (hij : i≠j) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * probabilityHessianCoordinate (A n)
      (referenceProbability (q n)) r i r j) l (𝓝 0) := by
  simpa only [uniform_hessian_coordinate_same_mode B r i j hij] using
    reference_hessian_coordinate_limit q hq A B hA r r i j

theorem reference_hessian_cross_modes_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e)))
    (r s : Fin 3) (hrs : r≠s) (i j : Labels) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * probabilityHessianCoordinate (A n)
      (referenceProbability (q n)) r i s j) l (𝓝 ((16/9 : ℝ)*pairedMargin B r i s j)) := by
  simpa only [uniform_hessian_coordinate_cross_modes B r s hrs i j] using
    reference_hessian_coordinate_limit q hq A B hA r s i j

theorem feasible_reference_hessian_diagonal_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (B : Weights) (hB : Feasible B)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (mergedTensor B e)))
    (r : Fin 3) (i : Labels) :
    Tendsto (fun n => (q n : ℝ)⁻¹ * probabilityHessianCoordinate (A n)
      (referenceProbability (q n)) r i r i) l (𝓝 (-(32/9 : ℝ))) := by
  simpa only [feasible_uniform_hessian_diagonal B hB r i] using
    reference_hessian_coordinate_limit q hq A B hA r r i i

end DegreeSix.Tensor
