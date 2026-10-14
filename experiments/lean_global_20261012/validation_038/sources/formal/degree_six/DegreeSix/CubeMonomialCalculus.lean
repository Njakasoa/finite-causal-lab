import DegreeSix.PositivePowerDerivatives

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 5

namespace DegreeSix.ProbabilityCalculus
open scoped BigOperators Topology

def cubeExponent : EdgePoint := fun _ => 1/3

def cubeMonomial : EdgePoint → ℝ := powerProduct cubeExponent

def cubeSecondCoefficient (p : EdgePoint) (i j : Fin 3) : ℝ :=
  (if i=j then (-2 : ℝ) else 1) * cubeMonomial p / (9*p i*p j)

def cubeThirdCoefficient (p : EdgePoint) (i j k : Fin 3) : ℝ :=
  (if i=j ∧ j=k then (10 : ℝ) else if i=j ∨ i=k ∨ j=k then -2 else 1) *
    cubeMonomial p / (27*p i*p j*p k)

theorem cube_monomial_positive {p : EdgePoint} (hp : p∈positiveOrthant) :
    0 < cubeMonomial p := power_product_positive cubeExponent hp

theorem cube_monomial_first_fderiv {p : EdgePoint} (hp : p∈positiveOrthant) (z : EdgePoint) :
    fderiv ℝ cubeMonomial p z=∑ i, cubeMonomial p/(3*p i)*z i := by
  change fderiv ℝ (powerProduct cubeExponent) p z = _
  rw [power_product_fderiv cubeExponent hp,power_first_apply]
  apply Finset.sum_congr rfl
  intro i _
  rw [power_product_step _ hp]
  simp only [cubeExponent,cubeMonomial]
  ring

theorem cube_second_coefficient {p : EdgePoint} (hp : p∈positiveOrthant) (i j : Fin 3) :
    cubeExponent i * exponentStep cubeExponent i j *
      powerProduct (exponentStep (exponentStep cubeExponent i) j) p=cubeSecondCoefficient p i j := by
  rw [power_product_step _ hp,power_product_step _ hp]
  fin_cases i <;> fin_cases j <;>
    norm_num [cubeExponent,exponentStep,cubeSecondCoefficient,cubeMonomial] <;> ring

theorem cube_third_coefficient {p : EdgePoint} (hp : p∈positiveOrthant) (i j k : Fin 3) :
    cubeExponent i * exponentStep cubeExponent i j * exponentStep (exponentStep cubeExponent i) j k *
      powerProduct (exponentStep (exponentStep (exponentStep cubeExponent i) j) k) p=
        cubeThirdCoefficient p i j k := by
  rw [power_product_step _ hp,power_product_step _ hp,power_product_step _ hp]
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [cubeExponent,exponentStep,cubeThirdCoefficient,cubeMonomial] <;> ring

theorem cube_monomial_second_fderiv {p : EdgePoint} (hp : p∈positiveOrthant) (z w : EdgePoint) :
    fderiv ℝ (fderiv ℝ cubeMonomial) p z w=
      ∑ i, ∑ j, cubeSecondCoefficient p i j*z j*w i := by
  change fderiv ℝ (fderiv ℝ (powerProduct cubeExponent)) p z w = _
  rw [power_product_second_fderiv cubeExponent hp,power_second_apply]
  simp_rw [cube_second_coefficient hp]

theorem cube_monomial_third_fderiv {p : EdgePoint} (hp : p∈positiveOrthant) (z w v : EdgePoint) :
    fderiv ℝ (fderiv ℝ (fderiv ℝ cubeMonomial)) p z w v=
      ∑ i, ∑ j, ∑ k, cubeThirdCoefficient p i j k*z k*w j*v i := by
  change fderiv ℝ (fderiv ℝ (fderiv ℝ (powerProduct cubeExponent))) p z w v = _
  rw [power_product_third_fderiv cubeExponent hp,power_third_apply]
  simp_rw [cube_third_coefficient hp]

theorem cube_monomial_hessian {p : EdgePoint} (hp : p∈positiveOrthant) (z w : EdgePoint) :
    fderiv ℝ (fderiv ℝ cubeMonomial) p z w=-(cubeMonomial p/9)*
      ((z 0/p 0-z 1/p 1)*(w 0/p 0-w 1/p 1)+
       (z 0/p 0-z 2/p 2)*(w 0/p 0-w 2/p 2)+
       (z 1/p 1-z 2/p 2)*(w 1/p 1-w 2/p 2)) := by
  rw [cube_monomial_second_fderiv hp]
  norm_num [cubeSecondCoefficient,Fin.sum_univ_three]
  field_simp [ne_of_gt (hp 0),ne_of_gt (hp 1),ne_of_gt (hp 2)]
  ring

theorem cube_monomial_hessian_nonpositive {p : EdgePoint} (hp : p∈positiveOrthant) (z : EdgePoint) :
    fderiv ℝ (fderiv ℝ cubeMonomial) p z z ≤ 0 := by
  rw [cube_monomial_hessian hp]
  have hh := (cube_monomial_positive hp).le
  have h0 := mul_self_nonneg (z 0/p 0-z 1/p 1)
  have h1 := mul_self_nonneg (z 0/p 0-z 2/p 2)
  have h2 := mul_self_nonneg (z 1/p 1-z 2/p 2)
  exact mul_nonpos_of_nonpos_of_nonneg (neg_nonpos.mpr (div_nonneg hh (by norm_num)))
    (by linarith)

end DegreeSix.ProbabilityCalculus
