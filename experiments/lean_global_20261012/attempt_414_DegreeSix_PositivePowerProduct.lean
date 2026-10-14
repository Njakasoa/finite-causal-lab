import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.Calculus.FDeriv.Mul
import Mathlib.Analysis.Calculus.FDeriv.Congr
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.ProbabilityCalculus
open scoped BigOperators Topology
open Filter

abbrev EdgePoint := Fin 3 → ℝ

def positiveOrthant : Set EdgePoint := {p | ∀ i, 0 < p i}

def powerProduct (α p : EdgePoint) : ℝ := ∏ i, (p i) ^ (α i)

def exponentStep (α : EdgePoint) (i : Fin 3) : EdgePoint :=
  fun j => α j - if j=i then 1 else 0

def edgeProjection (i : Fin 3) : EdgePoint →L[ℝ] ℝ :=
  ContinuousLinearMap.proj i

def powerFirst (α p : EdgePoint) : EdgePoint →L[ℝ] ℝ :=
  ∑ i, (α i * powerProduct (exponentStep α i) p) • edgeProjection i

theorem positive_orthant_open : IsOpen positiveOrthant := by
  unfold positiveOrthant
  change IsOpen (⋂ i : Fin 3, {p : EdgePoint | 0 < p i})
  exact isOpen_iInter_of_finite (fun i => isOpen_lt continuous_const (continuous_apply i))

theorem positive_orthant_eventually {p : EdgePoint} (hp : p∈positiveOrthant) :
    ∀ᶠ x in 𝓝 p, x∈positiveOrthant := positive_orthant_open.mem_nhds hp

theorem power_product_positive (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    0 < powerProduct α p := by
  apply Finset.prod_pos
  intro i _
  exact Real.rpow_pos_of_pos (hp i) _

theorem power_product_step (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant)
    (i : Fin 3) : powerProduct (exponentStep α i) p=powerProduct α p / p i := by
  fin_cases i <;>
    simp [powerProduct,exponentStep,Fin.prod_univ_three,
      Real.rpow_sub_one (ne_of_gt (hp 0)),Real.rpow_sub_one (ne_of_gt (hp 1)),
      Real.rpow_sub_one (ne_of_gt (hp 2))] <;> ring

theorem power_first_apply (α p z : EdgePoint) :
    powerFirst α p z=∑ i, α i * powerProduct (exponentStep α i) p * z i := by
  simp [powerFirst,edgeProjection]

theorem power_product_has_fderiv (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    HasFDerivAt (powerProduct α) (powerFirst α p) p := by
  have hd (i : Fin 3) := (hasFDerivAt_apply i p).rpow_const
    (p := α i) (Or.inl (ne_of_gt (hp i)))
  have h := ((hd 0).mul (hd 1)).mul (hd 2)
  convert h using 1
  · funext x
    simp [powerProduct,Fin.prod_univ_three]
  · ext z
    simp [powerFirst,edgeProjection,exponentStep,
      powerProduct,Fin.sum_univ_three,Fin.prod_univ_three,
      Real.rpow_sub_one (ne_of_gt (hp 0)),Real.rpow_sub_one (ne_of_gt (hp 1)),
      Real.rpow_sub_one (ne_of_gt (hp 2))]
    ring

theorem power_product_fderiv (α : EdgePoint) {p : EdgePoint} (hp : p∈positiveOrthant) :
    fderiv ℝ (powerProduct α) p=powerFirst α p := (power_product_has_fderiv α hp).fderiv

end DegreeSix.ProbabilityCalculus
