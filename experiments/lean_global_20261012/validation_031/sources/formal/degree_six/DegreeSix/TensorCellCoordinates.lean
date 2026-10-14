import DegreeSix.TensorProbabilityCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus

theorem cell_projection_coordinate_absent (e : Cell) (r : Fin 3) (i : Labels)
    (hi : coordinate e r≠i) : cellProjection e (coordinateBasis r i)=0 := by
  ext s
  by_cases hs : s=r
  · subst s
    simp [cell_projection_apply,coordinateBasis,hi]
  · simp [cell_projection_apply,coordinateBasis,hs]

theorem cell_first_coordinate_absent (e : Cell) {p : Potential} (hp : p∈probabilityPositive)
    (r : Fin 3) (i : Labels) (hi : coordinate e r≠i) :
    fderiv ℝ (fun x => cubeMonomial (cellProjection e x)) p (coordinateBasis r i)=0 := by
  change fderiv ℝ (fun x => powerProduct cubeExponent (cellProjection e x)) p _=0
  rw [pulled_power_first _ _ (cell_projection_positive e hp),pull_one_apply,
    cell_projection_coordinate_absent e r i hi,map_zero]

theorem cell_second_coordinates_absent (e : Cell) {p : Potential} (hp : p∈probabilityPositive)
    (r s : Fin 3) (i j : Labels) (hm : coordinate e r≠i ∨ coordinate e s≠j) :
    fderiv ℝ (fderiv ℝ (fun x => cubeMonomial (cellProjection e x))) p
      (coordinateBasis r i) (coordinateBasis s j)=0 := by
  change fderiv ℝ (fderiv ℝ (fun x => powerProduct cubeExponent (cellProjection e x))) p _ _=0
  rw [pulled_power_second _ _ (cell_projection_positive e hp),pull_two_apply]
  rcases hm with hm | hm
  · rw [cell_projection_coordinate_absent e r i hm]
    simp only [map_zero,zero_apply]
  · rw [cell_projection_coordinate_absent e s j hm,map_zero]

theorem cell_third_coordinates_absent (e : Cell) {p : Potential} (hp : p∈probabilityPositive)
    (r s t : Fin 3) (i j k : Labels)
    (hm : coordinate e r≠i ∨ coordinate e s≠j ∨ coordinate e t≠k) :
    fderiv ℝ (fderiv ℝ (fderiv ℝ (fun x => cubeMonomial (cellProjection e x)))) p
      (coordinateBasis r i) (coordinateBasis s j) (coordinateBasis t k)=0 := by
  change fderiv ℝ (fderiv ℝ (fderiv ℝ (fun x => powerProduct cubeExponent (cellProjection e x)))) p _ _ _=0
  rw [pulled_power_third _ _ (cell_projection_positive e hp),pull_three_apply]
  rcases hm with hm | hm | hm
  · rw [cell_projection_coordinate_absent e r i hm]
    simp only [map_zero,zero_apply]
  · rw [cell_projection_coordinate_absent e s j hm]
    simp only [map_zero,zero_apply]
  · rw [cell_projection_coordinate_absent e t k hm,map_zero]

theorem cell_second_derivative_pullback (e : Cell) {p : Potential} (hp : p∈probabilityPositive)
    (z w : Potential) :
    fderiv ℝ (fderiv ℝ (fun x => cubeMonomial (cellProjection e x))) p z w=
      fderiv ℝ (fderiv ℝ cubeMonomial) (cellProjection e p) (cellProjection e z) (cellProjection e w) := by
  change fderiv ℝ (fderiv ℝ (fun x => powerProduct cubeExponent (cellProjection e x))) p z w=
    fderiv ℝ (fderiv ℝ (powerProduct cubeExponent)) (cellProjection e p) _ _
  rw [pulled_power_second _ _ (cell_projection_positive e hp),
    power_product_second_fderiv _ (cell_projection_positive e hp),pull_two_apply]

theorem cell_second_coordinate_formula (e : Cell) {p : Potential} (hp : p∈probabilityPositive)
    (r s : Fin 3) (i j : Labels) :
    fderiv ℝ (fderiv ℝ (fun x => cubeMonomial (cellProjection e x))) p
      (coordinateBasis r i) (coordinateBasis s j)=
      if coordinate e r=i ∧ coordinate e s=j then
        if r=s then -2*cubeMonomial (cellProjection e p)/(9*(p r i)^2)
        else cubeMonomial (cellProjection e p)/(9*p r i*p s j) else 0 := by
  classical
  by_cases hi : coordinate e r=i
  · by_cases hj : coordinate e s=j
    · subst i
      subst j
      rw [cell_second_derivative_pullback e hp,cube_monomial_second_fderiv (cell_projection_positive e hp)]
      fin_cases r <;> fin_cases s <;>
        simp [cubeSecondCoefficient,cell_projection_apply,coordinateBasis,coordinate,Fin.sum_univ_three] <;> ring
    · rw [cell_second_coordinates_absent e hp r s i j (Or.inr hj)]
      simp [hj]
  · rw [cell_second_coordinates_absent e hp r s i j (Or.inl hi)]
    simp [hi]

theorem cell_first_coordinate_formula (e : Cell) {p : Potential} (hp : p∈probabilityPositive)
    (r : Fin 3) (i : Labels) :
    fderiv ℝ (fun x => cubeMonomial (cellProjection e x)) p (coordinateBasis r i)=
      if coordinate e r=i then cubeMonomial (cellProjection e p)/(3*p r i) else 0 := by
  classical
  by_cases hi : coordinate e r=i
  · subst i
    change fderiv ℝ (fun x => powerProduct cubeExponent (cellProjection e x)) p _=_
    rw [pulled_power_first _ _ (cell_projection_positive e hp),pull_one_apply,
      ← power_product_fderiv _ (cell_projection_positive e hp)]
    change fderiv ℝ cubeMonomial (cellProjection e p) _=_
    rw [cube_monomial_first_fderiv (cell_projection_positive e hp)]
    fin_cases r <;>
      simp [cell_projection_apply,coordinateBasis,coordinate,Fin.sum_univ_three]
  · rw [cell_first_coordinate_absent e hp r i hi]
    simp [hi]

theorem probability_second_coordinate_formula (A : RealTensor) {p : Potential}
    (hp : p∈probabilityPositive) (r s : Fin 3) (i j : Labels) :
    fderiv ℝ (fderiv ℝ (probabilityObjective A)) p (coordinateBasis r i) (coordinateBasis s j)=
      ∑ e, A e * (if coordinate e r=i ∧ coordinate e s=j then
        if r=s then -2*cubeMonomial (cellProjection e p)/(9*(p r i)^2)
        else cubeMonomial (cellProjection e p)/(9*p r i*p s j) else 0) := by
  rw [probability_objective_second_apply A hp]
  apply Finset.sum_congr rfl
  intro e _
  rw [← cell_second_derivative_pullback e hp,cell_second_coordinate_formula e hp]

theorem probability_second_distinct_same_mode (A : RealTensor) {p : Potential}
    (hp : p∈probabilityPositive) (r : Fin 3) (i j : Labels) (hij : i≠j) :
    fderiv ℝ (fderiv ℝ (probabilityObjective A)) p (coordinateBasis r i) (coordinateBasis r j)=0 := by
  rw [probability_second_coordinate_formula A hp]
  apply Finset.sum_eq_zero
  intro e _
  have hm : ¬(coordinate e r=i ∧ coordinate e r=j) :=
    fun h => hij (h.1.symm.trans h.2)
  simp [hm]

end DegreeSix.Tensor
