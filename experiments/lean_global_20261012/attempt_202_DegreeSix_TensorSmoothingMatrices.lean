import DegreeSix.TensorSmoothingAdjoint
import DegreeSix.FiniteSmoothingWords
import Mathlib.Data.Matrix.Mul

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

abbrev ProfileMatrices := Fin 3 → Matrix Labels Labels ℝ

/-- Rows index adjoint output coordinates, columns input coordinates. -/
def smoothingStepMatrix (s : SmoothingStep) (r : Fin 3) : Matrix Labels Labels ℝ :=
  fun i j => if r=s.mode then
    (1-1/(s.gap : ℝ))*(if i=j then 1 else 0)+
      (1/(s.gap : ℝ))*(if Equiv.swap s.source s.target i=j then 1 else 0)
    else if i=j then 1 else 0

def smoothingMatrices : List SmoothingStep → ProfileMatrices
  | [] => fun _ => 1
  | s::L => fun r => smoothingStepMatrix s r*smoothingMatrices L r

def DoublyStochastic (P : ProfileMatrices) : Prop :=
  (∀ r i j, 0 ≤ P r i j) ∧ (∀ r i, (∑ j, P r i j)=1) ∧
    (∀ r j, (∑ i, P r i j)=1)

theorem smoothing_step_matrix_nonnegative (s : SmoothingStep) (hg : 2 ≤ s.gap)
    (r : Fin 3) (i j : Labels) : 0 ≤ smoothingStepMatrix s r i j := by
  have hw := smoothing_step_weight s hg
  unfold smoothingStepMatrix
  split_ifs <;> simp_all <;> linarith

theorem smoothing_step_matrix_rows (s : SmoothingStep) (r : Fin 3) (i : Labels) :
    (∑ j, smoothingStepMatrix s r i j)=1 := by
  by_cases hr : r=s.mode
  · simp [smoothingStepMatrix,hr,Finset.sum_add_distrib,← Finset.mul_sum]
  · simp [smoothingStepMatrix,hr]

theorem smoothing_step_matrix_columns (s : SmoothingStep) (r : Fin 3) (j : Labels) :
    (∑ i, smoothingStepMatrix s r i j)=1 := by
  by_cases hr : r=s.mode
  · simp [smoothingStepMatrix,hr,Equiv.swap_apply_eq_iff,Finset.sum_add_distrib,← Finset.mul_sum]
  · simp [smoothingStepMatrix,hr]

theorem smoothing_step_matrix_action (s : SmoothingStep) (p : Potential)
    (r : Fin 3) (i : Labels) :
    applySmoothingProfile s p r i=∑ j, smoothingStepMatrix s r i j*p r j := by
  by_cases hr : r=s.mode
  · simp [applySmoothingProfile,smoothingStepMatrix,hr,add_mul,mul_assoc,
      Finset.sum_add_distrib,← Finset.mul_sum]
  · simp [applySmoothingProfile,smoothingStepMatrix,hr]

/-- Products are bistochastic, but need not be symmetric. No commutation or
    reversal of the word is assumed. -/
theorem smoothing_matrices_bistochastic (L : List SmoothingStep)
    (hL : ∀ s ∈ L, 2 ≤ s.gap) : DoublyStochastic (smoothingMatrices L) := by
  induction L with
  | nil => simp [smoothingMatrices,DoublyStochastic,Matrix.one_apply]
  | cons s L ih =>
    have hs := hL s List.mem_cons_self
    have ht := ih (fun u hu => hL u (List.mem_cons_of_mem s hu))
    refine ⟨?_,?_,?_⟩
    · intro r i j
      exact Finset.sum_nonneg (fun k _ =>
        mul_nonneg (smoothing_step_matrix_nonnegative s hs r i k) (ht.1 r k j))
    · intro r i
      change (∑ j, ∑ k, smoothingStepMatrix s r i k*smoothingMatrices L r k j)=1
      rw [Finset.sum_comm]
      simp_rw [← Finset.mul_sum,ht.2.1,mul_one]
      exact smoothing_step_matrix_rows s r i
    · intro r j
      change (∑ i, ∑ k, smoothingStepMatrix s r i k*smoothingMatrices L r k j)=1
      rw [Finset.sum_comm]
      simp_rw [← Finset.sum_mul,smoothing_step_matrix_columns,one_mul]
      exact ht.2.2 r j

theorem smoothing_matrices_action (L : List SmoothingStep) (p : Potential)
    (r : Fin 3) (i : Labels) :
    smoothingProfile L p r i=∑ j, smoothingMatrices L r i j*p r j := by
  induction L generalizing i with
  | nil => simp [smoothingProfile,smoothingMatrices,Matrix.one_apply]
  | cons s L ih =>
    change applySmoothingProfile s (smoothingProfile L p) r i=
      ∑ j, (smoothingStepMatrix s r*smoothingMatrices L r) i j*p r j
    rw [smoothing_step_matrix_action]
    simp_rw [ih]
    simp only [Matrix.mul_apply,Finset.sum_mul,Finset.mul_sum]
    rw [Finset.sum_comm]
    apply Finset.sum_congr rfl
    intro j _
    apply Finset.sum_congr rfl
    intro k _
    ring

def finiteSmoothingMatrices (N : ℕ) : Set ProfileMatrices :=
  smoothingMatrices '' boundedSmoothingWords N

theorem finite_smoothing_matrices_finite (N : ℕ) : (finiteSmoothingMatrices N).Finite :=
  (bounded_smoothing_words_finite N).image _

theorem smoothing_history_matrices_mem {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q N : ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) :
    smoothingMatrices L ∈ finiteSmoothingMatrices N :=
  ⟨L,smoothing_history_mem_words h q N hD,rfl⟩

end DegreeSix.Tensor
