import DegreeSix.PositivePowerProduct

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 5

namespace DegreeSix.ProbabilityCalculus
open scoped BigOperators Topology
open Filter

def edgeSecondBasis (i j : Fin 3) : EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ) :=
  (edgeProjection j).smulRight (edgeProjection i)

def edgeThirdBasis (i j k : Fin 3) :
    EdgePoint →L[ℝ] (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ)) :=
  (edgeProjection k).smulRight (edgeSecondBasis i j)

def powerSecond (α p : EdgePoint) : EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ) :=
  ∑ i, ∑ j, (α i * exponentStep α i j *
    powerProduct (exponentStep (exponentStep α i) j) p) • edgeSecondBasis i j

def powerThird (α p : EdgePoint) :
    EdgePoint →L[ℝ] (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ)) :=
  ∑ i, ∑ j, ∑ k, (α i * exponentStep α i j * exponentStep (exponentStep α i) j k *
    powerProduct (exponentStep (exponentStep (exponentStep α i) j) k) p) • edgeThirdBasis i j k

theorem power_first_has_fderiv (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    HasFDerivAt (powerFirst α) (powerSecond α p) p := by
  have hi (i : Fin 3) := ((power_product_has_fderiv (exponentStep α i) hp).const_mul (α i)).smul_const
    (edgeProjection i)
  have h := HasFDerivAt.fun_sum (u := Finset.univ) (fun i _ => hi i)
  convert h using 1
  · rfl
  · ext z w
    simp [powerSecond,powerFirst,edgeSecondBasis,edgeProjection,Fin.sum_univ_three]
    ring

theorem power_product_second_fderiv (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    fderiv ℝ (fderiv ℝ (powerProduct α)) p=powerSecond α p := by
  have he : fderiv ℝ (powerProduct α) =ᶠ[𝓝 p] powerFirst α := by
    filter_upwards [positive_orthant_eventually hp] with x hx
    exact power_product_fderiv α hx
  rw [he.fderiv_eq]
  exact (power_first_has_fderiv α hp).fderiv

theorem power_second_has_fderiv (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    HasFDerivAt (powerSecond α) (powerThird α p) p := by
  have hij (i j : Fin 3) := ((power_product_has_fderiv (exponentStep (exponentStep α i) j) hp).const_mul
    (α i * exponentStep α i j)).smul_const (edgeSecondBasis i j)
  have h := HasFDerivAt.fun_sum (u := Finset.univ) (fun i _ =>
    HasFDerivAt.fun_sum (u := Finset.univ) (fun j _ => hij i j))
  convert h using 1
  · rfl
  · ext z w v
    simp [powerThird,powerFirst,edgeThirdBasis,edgeSecondBasis,edgeProjection,Fin.sum_univ_three]
    ring

theorem power_product_third_fderiv (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    fderiv ℝ (fderiv ℝ (fderiv ℝ (powerProduct α))) p=powerThird α p := by
  have he : fderiv ℝ (fderiv ℝ (powerProduct α)) =ᶠ[𝓝 p] powerSecond α := by
    filter_upwards [positive_orthant_eventually hp] with x hx
    exact power_product_second_fderiv α hx
  rw [he.fderiv_eq]
  exact (power_second_has_fderiv α hp).fderiv

theorem power_second_apply (α p z w : EdgePoint) :
    powerSecond α p z w=∑ i, ∑ j, α i * exponentStep α i j *
      powerProduct (exponentStep (exponentStep α i) j) p * z j * w i := by
  simp [powerSecond,edgeSecondBasis,edgeProjection,mul_assoc]

theorem power_third_apply (α p z w v : EdgePoint) :
    powerThird α p z w v=∑ i, ∑ j, ∑ k, α i * exponentStep α i j *
      exponentStep (exponentStep α i) j k *
      powerProduct (exponentStep (exponentStep (exponentStep α i) j) k) p * z k * w j * v i := by
  simp [powerThird,edgeThirdBasis,edgeSecondBasis,edgeProjection,mul_assoc]

end DegreeSix.ProbabilityCalculus
