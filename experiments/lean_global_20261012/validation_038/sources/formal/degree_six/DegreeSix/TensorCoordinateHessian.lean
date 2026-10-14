import DegreeSix.TensorProbabilityCoordinates
import DegreeSix.TensorHessianLimit
import DegreeSix.CouplingLift

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def pairedMargin (B : Weights) (r : Fin 3) (i : Labels) (s : Fin 3) (j : Labels) : ℝ := by
  classical
  exact total (fun l a b c => if coordinate (a,b,c) r=i
    then if coordinate (a,b,c) s=j then B l a b c else 0 else 0)

/-- Entries of the actual ambient second Frechet derivative. -/
def probabilityHessianCoordinate (A : RealTensor) (p : Potential)
    (r : Fin 3) (i : Labels) (s : Fin 3) (j : Labels) : ℝ :=
  fderiv ℝ (fderiv ℝ (probabilityObjective A)) p (coordinateBasis r i) (coordinateBasis s j)

theorem paired_margin_symm (B : Weights) (r s : Fin 3) (i j : Labels) :
    pairedMargin B r i s j=pairedMargin B s j r i := by
  unfold pairedMargin
  congr 1
  funext l a b c
  by_cases hr : coordinate (a,b,c) r=i <;>
    by_cases hs : coordinate (a,b,c) s=j <;> simp [hr,hs]

theorem laplace_coordinate_same (B : Weights) (r : Fin 3) (i j : Labels) :
    laplace B (coordinateBasis r i) r j=
      if j=i then 2*(Coupling.margin B 0 r i+Coupling.margin B 1 r i) else 0 := by
  classical
  fin_cases r <;> by_cases hij : j=i <;>
    simp [laplace,coordinateBasis,Coupling.margin,Fin.sum_univ_two,hij] <;>
    simp only [← Finset.sum_mul] <;> ring

theorem laplace_coordinate_cross (B : Weights) (r s : Fin 3) (hrs : r≠s) (i j : Labels) :
    laplace B (coordinateBasis r i) s j= -pairedMargin B r i s j := by
  classical
  fin_cases r <;> fin_cases s <;> try contradiction
  all_goals
    dsimp only [laplace,coordinateBasis,pairedMargin,total,coordinate]
    simp [Fin.sum_univ_two,Finset.sum_neg_distrib,Finset.sum_ite_irrel]
  next =>
    change _=-(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if a=i then if b=j then B 1 a b c else 0 else 0)+
      -(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if a=i then if b=j then B 0 a b c else 0 else 0)
    simp
  next =>
    change _=-(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if a=i then if c=j then B 1 a b c else 0 else 0)+
      -(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if a=i then if c=j then B 0 a b c else 0 else 0)
    simp
  next =>
    change _=-(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if b=i then if a=j then B 1 a b c else 0 else 0)+
      -(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if b=i then if a=j then B 0 a b c else 0 else 0)
    simp
  next =>
    change _=-(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if b=i then if c=j then B 1 a b c else 0 else 0)+
      -(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if b=i then if c=j then B 0 a b c else 0 else 0)
    simp
  next =>
    change _=-(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if c=i then if a=j then B 1 a b c else 0 else 0)+
      -(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if c=i then if a=j then B 0 a b c else 0 else 0)
    simp
  next =>
    change _=-(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if c=i then if b=j then B 1 a b c else 0 else 0)+
      -(∑ a : Labels, ∑ b : Labels, ∑ c : Labels,
      if c=i then if b=j then B 0 a b c else 0 else 0)
    simp

theorem uniform_hessian_coordinate_diagonal (B : Weights) (r : Fin 3) (i : Labels) :
    probabilityHessianCoordinate (mergedTensor B) uniformProbability r i r i=
      -(32/9 : ℝ)*(Coupling.margin B 0 r i+Coupling.margin B 1 r i) := by
  unfold probabilityHessianCoordinate
  rw [uniform_probability_hessian_laplace,dot_coordinate_basis,laplace_coordinate_same]
  simp only [ite_true]
  ring

theorem uniform_hessian_coordinate_same_mode (B : Weights) (r : Fin 3) (i j : Labels)
    (hij : i≠j) :
    probabilityHessianCoordinate (mergedTensor B) uniformProbability r i r j=0 := by
  unfold probabilityHessianCoordinate
  rw [uniform_probability_hessian_laplace,dot_coordinate_basis,laplace_coordinate_same]
  simp [Ne.symm hij]

theorem uniform_hessian_coordinate_cross_modes (B : Weights) (r s : Fin 3) (hrs : r≠s)
    (i j : Labels) :
    probabilityHessianCoordinate (mergedTensor B) uniformProbability r i s j=
      (16/9 : ℝ)*pairedMargin B r i s j := by
  unfold probabilityHessianCoordinate
  rw [uniform_probability_hessian_laplace,dot_coordinate_basis,laplace_coordinate_cross B r s hrs]
  ring

theorem feasible_uniform_hessian_diagonal (B : Weights) (hB : Feasible B)
    (r : Fin 3) (i : Labels) :
    probabilityHessianCoordinate (mergedTensor B) uniformProbability r i r i=-(32/9 : ℝ) := by
  rw [uniform_hessian_coordinate_diagonal,total_margins hB,mul_one]

end DegreeSix.Tensor
