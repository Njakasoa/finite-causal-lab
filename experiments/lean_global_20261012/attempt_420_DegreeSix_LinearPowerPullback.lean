import DegreeSix.CubeMonomialCalculus

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7

namespace DegreeSix.ProbabilityCalculus
open scoped Topology
open Filter
variable {V : Type*} [NormedAddCommGroup V] [NormedSpace ℝ V]

def pullOne (P : V →L[ℝ] EdgePoint) :
    (EdgePoint →L[ℝ] ℝ) →L[ℝ] (V →L[ℝ] ℝ) :=
  (ContinuousLinearMap.compL ℝ V EdgePoint ℝ).flip P

def pullTwo (P : V →L[ℝ] EdgePoint) :
    (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ)) →L[ℝ] (V →L[ℝ] (V →L[ℝ] ℝ)) :=
  (ContinuousLinearMap.compL ℝ V (EdgePoint →L[ℝ] ℝ) (V →L[ℝ] ℝ) (pullOne P)).comp
    ((ContinuousLinearMap.compL ℝ V EdgePoint (EdgePoint →L[ℝ] ℝ)).flip P)

def pullThree (P : V →L[ℝ] EdgePoint) :
    (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ))) →L[ℝ]
      (V →L[ℝ] (V →L[ℝ] (V →L[ℝ] ℝ))) :=
  (ContinuousLinearMap.compL ℝ V (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ))
    (V →L[ℝ] (V →L[ℝ] ℝ)) (pullTwo P)).comp
    ((ContinuousLinearMap.compL ℝ V EdgePoint (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ))).flip P)

theorem pull_one_apply (P : V →L[ℝ] EdgePoint) (D : EdgePoint →L[ℝ] ℝ) (z : V) :
    pullOne P D z=D (P z) := rfl

theorem pull_two_apply (P : V →L[ℝ] EdgePoint)
    (D : EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ)) (z w : V) :
    pullTwo P D z w=D (P z) (P w) := rfl

theorem pull_three_apply (P : V →L[ℝ] EdgePoint)
    (D : EdgePoint →L[ℝ] (EdgePoint →L[ℝ] (EdgePoint →L[ℝ] ℝ))) (z w v : V) :
    pullThree P D z w v=D (P z) (P w) (P v) := rfl

theorem pulled_power_first (P : V →L[ℝ] EdgePoint) (α : EdgePoint) {p : V}
    (hp : P p∈positiveOrthant) :
    fderiv ℝ (fun x => powerProduct α (P x)) p=pullOne P (powerFirst α (P p)) :=
  ((power_product_has_fderiv α hp).comp p P.hasFDerivAt).fderiv

theorem pulled_power_second (P : V →L[ℝ] EdgePoint) (α : EdgePoint) {p : V}
    (hp : P p∈positiveOrthant) :
    fderiv ℝ (fderiv ℝ (fun x => powerProduct α (P x))) p=pullTwo P (powerSecond α (P p)) := by
  have he : fderiv ℝ (fun x => powerProduct α (P x)) =ᶠ[𝓝 p]
      (fun x => pullOne P (powerFirst α (P x))) := by
    filter_upwards [P.continuous.continuousAt.preimage_mem_nhds (positive_orthant_eventually hp)] with x hx
    exact pulled_power_first P α hx
  rw [he.fderiv_eq]
  exact ((pullOne P).hasFDerivAt.comp p ((power_first_has_fderiv α hp).comp p P.hasFDerivAt)).fderiv

theorem pulled_power_third (P : V →L[ℝ] EdgePoint) (α : EdgePoint) {p : V}
    (hp : P p∈positiveOrthant) :
    fderiv ℝ (fderiv ℝ (fderiv ℝ (fun x => powerProduct α (P x)))) p=
      pullThree P (powerThird α (P p)) := by
  have he : fderiv ℝ (fderiv ℝ (fun x => powerProduct α (P x))) =ᶠ[𝓝 p]
      (fun x => pullTwo P (powerSecond α (P x))) := by
    filter_upwards [P.continuous.continuousAt.preimage_mem_nhds (positive_orthant_eventually hp)] with x hx
    exact pulled_power_second P α hx
  rw [he.fderiv_eq]
  exact ((pullTwo P).hasFDerivAt.comp p ((power_second_has_fderiv α hp).comp p P.hasFDerivAt)).fderiv

end DegreeSix.ProbabilityCalculus
