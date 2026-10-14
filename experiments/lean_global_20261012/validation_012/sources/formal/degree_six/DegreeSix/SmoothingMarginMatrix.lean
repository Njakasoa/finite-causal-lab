import DegreeSix.TensorSmoothingMatrices

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem smoothing_step_matrix_symmetric (s : SmoothingStep) (r : Fin 3) (i j : Labels) :
    smoothingStepMatrix s r i j=smoothingStepMatrix s r j i := by
  have hswap : Equiv.swap s.source s.target i=j ↔ Equiv.swap s.source s.target j=i :=
    Equiv.swap_apply_eq_iff.trans eq_comm
  by_cases hr : r=s.mode
  · simp only [smoothingStepMatrix,hr,ite_true]
    simp only [hswap,show i=j ↔ j=i from eq_comm]
  · simp only [smoothingStepMatrix,hr,ite_false]
    simp only [show i=j ↔ j=i from eq_comm]

theorem margin_smoothing_step_matrix (s : SmoothingStep) (A : RealTensor)
    (r : Fin 3) (j : Labels) :
    margin (applySmoothingStep s A) r j=∑ i, smoothingStepMatrix s r j i*margin A r i := by
  unfold applySmoothingStep
  rw [margin_mix,margin_permute,
    ← smoothing_step_matrix_action s (fun t k => margin A t k) r j]
  by_cases hr : r=s.mode
  · simp [applySmoothingProfile,DegreeSix.Partitions.swapLabels,hr]
  · simp only [applySmoothingProfile,DegreeSix.Partitions.swapLabels,hr,ite_false,Equiv.refl_apply]
    ring

/-- The degree action uses the transpose of the adjoint profile matrices.
    Symmetry is used for individual steps, never assumed for their product. -/
theorem margin_smoothing_word_matrix (L : List SmoothingStep) (A : RealTensor)
    (r : Fin 3) (j : Labels) :
    margin (smoothTensor L A) r j=∑ i, smoothingMatrices L r i j*margin A r i := by
  induction L generalizing A with
  | nil => simp [smoothTensor,smoothingMatrices,Matrix.one_apply]
  | cons s L ih =>
    change margin (smoothTensor L (applySmoothingStep s A)) r j=
      ∑ i, (smoothingStepMatrix s r*smoothingMatrices L r) i j*margin A r i
    rw [ih]
    simp_rw [margin_smoothing_step_matrix]
    simp only [Matrix.mul_apply,Finset.sum_mul,Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro k _
    apply Finset.sum_congr rfl
    intro i _
    rw [smoothing_step_matrix_symmetric s r i k]
    ring

theorem smoothing_history_degree_matrix {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q : ℕ) {A : RealTensor}
    (hA : A ∈ relaxedDomain q) (hD : HasMargins D A) (r : Fin 3) (j : Labels) :
    (E (r,j) : ℝ)=∑ i, smoothingMatrices L r i j*(D (r,i) : ℝ) := by
  have hr := smoothing_history_realizes h q hA hD
  calc
    _ = margin (smoothTensor L A) r j := (hr.2.1 r j).symm
    _ = ∑ i, smoothingMatrices L r i j*margin A r i := margin_smoothing_word_matrix L A r j
    _ = _ := by
      apply Finset.sum_congr rfl
      intro i _
      exact congrArg (fun u : ℝ => smoothingMatrices L r i j*u) (hD r i)

end DegreeSix.Tensor
