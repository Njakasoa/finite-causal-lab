import DegreeSix.CubeMonomialCalculus

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7

namespace DegreeSix.ProbabilityCalculus
open scoped BigOperators

theorem cube_monomial_le_one {p : EdgePoint} (hp : p∈positiveOrthant) (hu : ∀ i, p i≤1) :
    cubeMonomial p ≤ 1 := by
  unfold cubeMonomial powerProduct
  apply Finset.prod_le_one₀
  · intro i _
    exact Real.rpow_nonneg (hp i).le _
  · intro i _
    exact Real.rpow_le_one (hp i).le (hu i) (by norm_num [cubeExponent])

theorem edge_projection_norm_le (i : Fin 3) : ‖edgeProjection i‖≤1 := by
  apply ContinuousLinearMap.opNorm_le_bound _ zero_le_one
  intro z
  simpa only [edgeProjection,ContinuousLinearMap.proj_apply,one_mul] using norm_le_pi_norm z i

theorem edge_second_basis_norm_le (i j : Fin 3) : ‖edgeSecondBasis i j‖≤1 := by
  rw [edgeSecondBasis,ContinuousLinearMap.norm_smulRight_apply]
  exact (mul_le_mul (edge_projection_norm_le j) (edge_projection_norm_le i) (norm_nonneg _) zero_le_one).trans
    (by norm_num)

theorem edge_third_basis_norm_le (i j k : Fin 3) : ‖edgeThirdBasis i j k‖≤1 := by
  rw [edgeThirdBasis,ContinuousLinearMap.norm_smulRight_apply]
  exact (mul_le_mul (edge_projection_norm_le k) (edge_second_basis_norm_le i j) (norm_nonneg _) zero_le_one).trans
    (by norm_num)

theorem cube_second_coefficient_bound {a : ℝ} (ha : 0<a) {p : EdgePoint}
    (hl : ∀ i, a≤p i) (hu : ∀ i, p i≤1) (i j : Fin 3) :
    |cubeSecondCoefficient p i j| ≤ 2/(9*a^2) := by
  have hp : p∈positiveOrthant := fun i => ha.trans_le (hl i)
  have hm := cube_monomial_positive hp
  have hmu := cube_monomial_le_one hp hu
  have hpi := hp i
  have hpj := hp j
  have hc : |if i=j then (-2 : ℝ) else 1|≤2 := by split_ifs <;> norm_num
  have hn : |(if i=j then (-2 : ℝ) else 1)*cubeMonomial p|≤2 := by
    rw [abs_mul,abs_of_pos hm]
    nlinarith [abs_nonneg (if i=j then (-2 : ℝ) else 1)]
  have hd : 9*a^2≤9*p i*p j := by
    have h := mul_le_mul (hl i) (hl j) (ha.le) (hp i).le
    nlinarith
  unfold cubeSecondCoefficient
  rw [abs_div,abs_of_pos (by positivity : 0<9*p i*p j)]
  exact (div_le_div_of_nonneg_right hn (by positivity)).trans
    (div_le_div_of_nonneg_left (by norm_num) (by positivity) hd)

theorem cube_third_coefficient_bound {a : ℝ} (ha : 0<a) {p : EdgePoint}
    (hl : ∀ i, a≤p i) (hu : ∀ i, p i≤1) (i j k : Fin 3) :
    |cubeThirdCoefficient p i j k| ≤ 10/(27*a^3) := by
  have hp : p∈positiveOrthant := fun i => ha.trans_le (hl i)
  have hm := cube_monomial_positive hp
  have hmu := cube_monomial_le_one hp hu
  have hpi := hp i
  have hpj := hp j
  have hpk := hp k
  have hc : |if i=j ∧ j=k then (10 : ℝ) else if i=j ∨ i=k ∨ j=k then -2 else 1|≤10 := by
    split_ifs <;> norm_num
  have hn : |(if i=j ∧ j=k then (10 : ℝ) else if i=j ∨ i=k ∨ j=k then -2 else 1)*cubeMonomial p|≤10 := by
    rw [abs_mul,abs_of_pos hm]
    nlinarith [abs_nonneg (if i=j ∧ j=k then (10 : ℝ) else if i=j ∨ i=k ∨ j=k then -2 else 1)]
  have hd : 27*a^3≤27*p i*p j*p k := by
    have h2 := mul_le_mul (hl i) (hl j) ha.le (hp i).le
    have h3 := mul_le_mul h2 (hl k) ha.le (mul_nonneg (hp i).le (hp j).le)
    nlinarith
  unfold cubeThirdCoefficient
  rw [abs_div,abs_of_pos (by positivity : 0<27*p i*p j*p k)]
  exact (div_le_div_of_nonneg_right hn (by positivity)).trans
    (div_le_div_of_nonneg_left (by norm_num) (by positivity) hd)

theorem cube_second_fderiv_norm_bound {a : ℝ} (ha : 0<a) {p : EdgePoint}
    (hl : ∀ i, a≤p i) (hu : ∀ i, p i≤1) :
    ‖fderiv ℝ (fderiv ℝ cubeMonomial) p‖≤2/a^2 := by
  have hp : p∈positiveOrthant := fun i => ha.trans_le (hl i)
  change ‖fderiv ℝ (fderiv ℝ (powerProduct cubeExponent)) p‖≤_
  rw [power_product_second_fderiv cubeExponent hp]
  unfold powerSecond
  simp_rw [cube_second_coefficient hp]
  calc
    _ ≤ ∑ i : Fin 3, ∑ j : Fin 3, ‖cubeSecondCoefficient p i j • edgeSecondBasis i j‖ :=
      (norm_sum_le _ _).trans (Finset.sum_le_sum (fun i _ => norm_sum_le _ _))
    _ ≤ ∑ _i : Fin 3, ∑ _j : Fin 3, 2/(9*a^2) := by
      apply Finset.sum_le_sum
      intro i _
      apply Finset.sum_le_sum
      intro j _
      rw [norm_smul,Real.norm_eq_abs]
      exact (mul_le_mul (cube_second_coefficient_bound ha hl hu i j) (edge_second_basis_norm_le i j)
        (norm_nonneg _) (by positivity)).trans (by ring_nf; rfl)
    _ = 2/a^2 := by simp; ring

theorem cube_third_fderiv_norm_bound {a : ℝ} (ha : 0<a) {p : EdgePoint}
    (hl : ∀ i, a≤p i) (hu : ∀ i, p i≤1) :
    ‖fderiv ℝ (fderiv ℝ (fderiv ℝ cubeMonomial)) p‖≤10/a^3 := by
  have hp : p∈positiveOrthant := fun i => ha.trans_le (hl i)
  change ‖fderiv ℝ (fderiv ℝ (fderiv ℝ (powerProduct cubeExponent))) p‖≤_
  rw [power_product_third_fderiv cubeExponent hp]
  unfold powerThird
  simp_rw [cube_third_coefficient hp]
  calc
    _ ≤ ∑ i : Fin 3, ∑ j : Fin 3, ∑ k : Fin 3, ‖cubeThirdCoefficient p i j k • edgeThirdBasis i j k‖ :=
      (norm_sum_le _ _).trans (Finset.sum_le_sum (fun i _ =>
        (norm_sum_le _ _).trans (Finset.sum_le_sum (fun j _ => norm_sum_le _ _))))
    _ ≤ ∑ _i : Fin 3, ∑ _j : Fin 3, ∑ _k : Fin 3, 10/(27*a^3) := by
      apply Finset.sum_le_sum
      intro i _
      apply Finset.sum_le_sum
      intro j _
      apply Finset.sum_le_sum
      intro k _
      rw [norm_smul,Real.norm_eq_abs]
      exact (mul_le_mul (cube_third_coefficient_bound ha hl hu i j k) (edge_third_basis_norm_le i j k)
        (norm_nonneg _) (by positivity)).trans (by ring_nf; rfl)
    _ = 10/a^3 := by simp; ring

end DegreeSix.ProbabilityCalculus
