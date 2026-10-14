import DegreeSix.TensorReferenceCoordinates
import DegreeSix.CentralGraphCoercivity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def cubicDisplacement (p y : Potential) : Potential := fun r i => (p r i)^3-(y r i)^3

def ratioCharge (p y : Potential) : Potential := fun r i => (divideProfile p y r i)^3-1

def squaredDisplacement (p y : Potential) : ℝ := ∑ r, ∑ i, (cubicDisplacement p y r i)^2

theorem squared_displacement_nonnegative (p y : Potential) : 0 ≤ squaredDisplacement p y := by
  apply Finset.sum_nonneg
  intro r _
  exact Finset.sum_nonneg (fun i _ => sq_nonneg _)

theorem ratio_displacement_identity (p y : Potential) (hy : ∀ r i, 0 < y r i)
    (r : Fin 3) (i : Labels) :
    (y r i)^3*ratioCharge p y r i=cubicDisplacement p y r i := by
  unfold ratioCharge divideProfile cubicDisplacement
  have hn := ne_of_gt (hy r i)
  field_simp

theorem unit_cube_sum {p : Potential} (hp : p ∈ unitDomain) :
    (∑ r, ∑ i, (p r i)^3)=3 := by
  simp only [hp.2,Fin.sum_univ_three]
  norm_num

/-- Cubic displacements of arbitrary independent unit vectors, including
    boundary vectors, are controlled by the central graph. -/
theorem reference_displacement_graph_bound {t : ℝ} (ht : 1 ≤ t)
    {p : Potential} (hp : p ∈ unitDomain) :
    squaredDisplacement p (normalizedReference t) ≤
      192*centralGraphEnergy (ratioCharge p (normalizedReference t)) := by
  let y := normalizedReference t
  have hyu : y ∈ unitDomain := normalized_reference_mem ht
  have hyp : ∀ r i, 0 < y r i := normalized_reference_positive ht
  have hw : ∀ r i, 0 ≤ (y r i)^3 := fun r i => pow_nonneg (hyp r i).le _
  have hu : ∀ r i, (y r i)^3 ≤ 1 := by
    intro r i
    have h := unit_coordinate_bounds hyu r i
    calc
      _ ≤ (1 : ℝ)^3 := by gcongr <;> first | exact h.1 | exact h.2
      _ = 1 := by norm_num
  have hz : (∑ r, ∑ i, (y r i)^3*ratioCharge p y r i)=0 := by
    simp only [ratio_displacement_identity p y hyp,cubicDisplacement,
      Finset.sum_sub_distrib,unit_cube_sum hp,unit_cube_sum hyu,sub_self]
  have h := centered_graph_coercivity (fun r i => (y r i)^3) (ratioCharge p y)
    hw hu (unit_cube_sum hyu) hz
  simpa only [ratio_displacement_identity p y hyp,squaredDisplacement] using h

end DegreeSix.Tensor
