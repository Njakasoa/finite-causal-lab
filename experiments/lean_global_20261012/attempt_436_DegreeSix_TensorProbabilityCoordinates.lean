import DegreeSix.TensorProbabilityBridge
import DegreeSix.TensorTwoLevelTest
import DegreeSix.TensorWeightedNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus

def coordinateBasis (r : Fin 3) (i : Labels) : Potential :=
  fun s j => if s=r ∧ j=i then 1 else 0

theorem coordinate_basis_apply (r s : Fin 3) (i j : Labels) :
    coordinateBasis r i s j=if s=r ∧ j=i then 1 else 0 := rfl

theorem dot_coordinate_basis (z : Potential) (r : Fin 3) (i : Labels) :
    dot z (coordinateBasis r i)=z r i := by
  classical
  simp [dot,coordinateBasis,mul_ite,ite_and]

theorem coordinate_basis_expansion (z : Potential) :
    z=∑ r, ∑ i, z r i • coordinateBasis r i := by
  classical
  ext s j
  simp [coordinateBasis,smul_eq_mul,mul_ite,ite_and]

theorem linear_coordinate_expansion (D : Potential →L[ℝ] ℝ) (z : Potential) :
    D z=∑ r, ∑ i, z r i * D (coordinateBasis r i) := by
  conv_lhs => rw [coordinate_basis_expansion z]
  simp only [map_sum,map_smul,smul_eq_mul]

theorem probability_first_apply (A : RealTensor) {p : Potential}
    (hp : p∈probabilityPositive) (z : Potential) :
    fderiv ℝ (probabilityObjective A) p z=
      ∑ e, A e * ∑ r, cubeMonomial (cellProjection e p)/(3*p r (coordinate e r))*
        z r (coordinate e r) := by
  rw [probability_objective_fderiv A hp]
  simp only [probabilityFirst,sum_apply,smul_apply,smul_eq_mul,pull_one_apply]
  apply Finset.sum_congr rfl
  intro e _
  rw [← power_product_fderiv cubeExponent (cell_projection_positive e hp)]
  change A e * fderiv ℝ cubeMonomial (cellProjection e p) (cellProjection e z)=_
  rw [cube_monomial_first_fderiv (cell_projection_positive e hp)]
  rfl

theorem probability_first_on_cubes (A : RealTensor) {y : Potential}
    (hy : ∀ r i, 0<y r i) (z : Potential) :
    fderiv ℝ (probabilityObjective A) (cubeCoordinates y) z=
      ∑ r, ∑ i, margin (weightedTensor A y) r i/(3*(y r i)^3)*z r i := by
  have hp : cubeCoordinates y∈probabilityPositive := fun r i => pow_pos (hy r i) 3
  have he (e : Cell) : cubeMonomial (cellProjection e (cubeCoordinates y))=
      y 0 e.1*y 1 e.2.1*y 2 e.2.2 := by
    simp only [cubeMonomial,powerProduct,Fin.prod_univ_three]
    change ((y 0 e.1)^3)^(1/3 : ℝ)*((y 1 e.2.1)^3)^(1/3 : ℝ)*
      ((y 2 e.2.2)^3)^(1/3 : ℝ)=_
    rw [cube_root_cube (hy 0 e.1).le,cube_root_cube (hy 1 e.2.1).le,
      cube_root_cube (hy 2 e.2.2).le]
  rw [probability_first_apply A hp]
  calc
    _ = ∑ e, weightedTensor A y e *
        (z 0 e.1/(3*(y 0 e.1)^3)+z 1 e.2.1/(3*(y 1 e.2.1)^3)+
          z 2 e.2.2/(3*(y 2 e.2.2)^3)) := by
      apply Finset.sum_congr rfl
      intro e _
      rw [he]
      simp only [Fin.sum_univ_three,cubeCoordinates,coordinate,weightedTensor,
        Matrix.cons_val_zero,Matrix.cons_val_one,Matrix.cons_val_two]
      ring
    _ = ∑ r, ∑ i, margin (weightedTensor A y) r i*(z r i/(3*(y r i)^3)) :=
      (all_margin_test _ (fun r i => z r i/(3*(y r i)^3))).symm
    _ = _ := by
      apply Finset.sum_congr rfl
      intro r _
      apply Finset.sum_congr rfl
      intro i _
      ring

theorem probability_coordinate_on_cubes (A : RealTensor) {y : Potential}
    (hy : ∀ r i, 0<y r i) (r : Fin 3) (i : Labels) :
    fderiv ℝ (probabilityObjective A) (cubeCoordinates y) (coordinateBasis r i)=
      margin (weightedTensor A y) r i/(3*(y r i)^3) := by
  rw [probability_first_on_cubes A hy]
  exact dot_coordinate_basis (fun s j => margin (weightedTensor A y) s j/(3*(y s j)^3)) r i

end DegreeSix.Tensor
