import DegreeSix.TensorSmoothingMatrices
import DegreeSix.WeightedCubicDefect

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def matrixProfile (P : ProfileMatrices) (p : Potential) : Potential :=
  fun r i => ∑ j, P r i j*p r j

theorem matrix_profile_smoothing (L : List SmoothingStep) (p : Potential) :
    matrixProfile (smoothingMatrices L) p=smoothingProfile L p := by
  funext r i
  exact (smoothing_matrices_action L p r i).symm

theorem stochastic_cubic_total_defect (P : ProfileMatrices) (hP : DoublyStochastic P)
    (p : Potential) (r : Fin 3) :
    (∑ j, (p r j)^3)-(∑ i, (matrixProfile P p r i)^3)=
      ∑ i, ((∑ j, P r i j*(p r j)^3)-(weightedMean (P r i) (p r))^3) := by
  have he : (∑ i, ∑ j, P r i j*(p r j)^3)=∑ j, (p r j)^3 := by
    rw [Finset.sum_comm]
    simp_rw [← Finset.sum_mul,hP.2.2,one_mul]
  rw [Finset.sum_sub_distrib,he]
  rfl

/-- A single row mixing two separated coordinates forces a quantitative
    loss in the whole mode's cube sum. Boundary and zero weights are included. -/
theorem stochastic_cubic_pair_defect_lower (P : ProfileMatrices) (hP : DoublyStochastic P)
    (p : Potential) {b : ℝ} (hb : 0 ≤ b) (hp : ∀ t i, b ≤ p t i)
    (r : Fin 3) (i j k : Labels) :
    (3*b/2)*P r i j*P r i k*(p r j-p r k)^2 ≤
      (∑ j, (p r j)^3)-(∑ i, (matrixProfile P p r i)^3) := by
  have hrow (a : Labels) : 0 ≤ (∑ j, P r a j*(p r j)^3)-(weightedMean (P r a) (p r))^3 := by
    calc
      0 ≤ 3*b*weightedVariance (P r a) (p r) :=
        mul_nonneg (by positivity) (Finset.sum_nonneg
          (fun j _ => mul_nonneg (hP.1 r a j) (sq_nonneg _)))
      _ ≤ _ := weighted_cubic_defect_lower (P r a) (p r) (hP.2.1 r a) (hP.1 r a) (hp r)
  rw [stochastic_cubic_total_defect P hP p r]
  exact (weighted_cubic_pair_defect_lower (P r i) (p r) (hP.2.1 r i)
    (hP.1 r i) hb (hp r) j k).trans
      (Finset.single_le_sum (s := Finset.univ)
        (f := fun a : Labels => (∑ j, P r a j*(p r j)^3)-(weightedMean (P r a) (p r))^3)
        (fun a _ => hrow a) (Finset.mem_univ i))

theorem stochastic_cubic_positive_floor_defect (P : ProfileMatrices) (hP : DoublyStochastic P)
    (p : Potential) {b η : ℝ} (hb : 0 ≤ b) (hη : 0 ≤ η) (hp : ∀ t i, b ≤ p t i)
    (r : Fin 3) (i j k : Labels) (hij : η ≤ P r i j) (hik : η ≤ P r i k) :
    (3*b/2)*η^2*(p r j-p r k)^2 ≤
      (∑ j, (p r j)^3)-(∑ i, (matrixProfile P p r i)^3) := by
  have hm : η*η ≤ P r i j*P r i k := mul_le_mul hij hik hη (hP.1 r i j)
  have h := mul_le_mul_of_nonneg_left hm
    (mul_nonneg (show 0 ≤ 3*b/2 by positivity) (sq_nonneg (p r j-p r k)))
  have hl := stochastic_cubic_pair_defect_lower P hP p hb hp r i j k
  nlinarith only [h,hl]

end DegreeSix.Tensor
