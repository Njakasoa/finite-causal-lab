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
  split_ifs <;> simp_all

theorem smoothing_step_matrix_rows (s : SmoothingStep) (r : Fin 3) (i : Labels) :
    (∑ j, smoothingStepMatrix s r i j)=1 := by
  by_cases hr : r=s.mode
  · simp [smoothingStepMatrix,hr,Finset.sum_add_distrib]
  · simp [smoothingStepMatrix,hr]

theorem smoothing_step_matrix_columns (s : SmoothingStep) (r : Fin 3) (j : Labels) :
    (∑ i, smoothingStepMatrix s r i j)=1 := by
  by_cases hr : r=s.mode
  · simp [smoothingStepMatrix,hr,Equiv.swap_apply_eq_iff,Finset.sum_add_distrib]
  · simp [smoothingStepMatrix,hr]

theorem smoothing_step_matrix_action (s : SmoothingStep) (p : Potential)
    (r : Fin 3) (i : Labels) :
    applySmoothingProfile s p r i=∑ j, smoothingStepMatrix s r i j*p r j := by
  by_cases hr : r=s.mode
  · simp [applySmoothingProfile,smoothingStepMatrix,hr,add_mul,
      Finset.sum_add_distrib]
  · simp [applySmoothingProfile,smoothingStepMatrix,hr]

/-- Products are bistochastic, but need not be symmetric. No commutation or
    reversal of the word is assumed. -/
theorem smoothing_matrices_bistochastic (L : List SmoothingStep)
    (hL : ∀ s ∈ L, 2 ≤ s.gap) : DoublyStochastic (smoothingMatrices L) := by
  induction L with
  | nil =>
    refine ⟨?_,?_,?_⟩
    · intro r i j
      simp only [smoothingMatrices,Matrix.one_apply]
      split_ifs <;> norm_num
    · intro r i
      simp [smoothingMatrices,Matrix.one_apply]
    · intro r j
      simp [smoothingMatrices,Matrix.one_apply]
  | cons s L ih =>
    have hs := hL s List.mem_cons_self
    have ht := ih (fun u hu => hL u (List.mem_cons_of_mem s hu))
    refine ⟨?_,?_,?_⟩
    · intro r i j
      change 0 ≤ ∑ k, smoothingStepMatrix s r i k*smoothingMatrices L r k j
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

/-- The finite operator family has one positive lower bound for every
    positive matrix entry, uniformly in every word and in q. -/
theorem finite_smoothing_matrix_positive_floor (N : ℕ) :
    ∃ η : ℝ, 0 < η ∧ ∀ P ∈ finiteSmoothingMatrices N, ∀ r i j,
      0 < P r i j → η ≤ P r i j := by
  let C : Set ℝ := ⋃ P ∈ finiteSmoothingMatrices N,
    Set.range (fun v : Fin 3 × Labels × Labels => P v.1 v.2.1 v.2.2)
  have hC : C.Finite := (finite_smoothing_matrices_finite N).biUnion
    (fun P _ => Set.finite_range (fun v : Fin 3 × Labels × Labels => P v.1 v.2.1 v.2.2))
  let S : Set ℝ := insert 1 (C ∩ {x | 0 < x})
  have hS : S.Finite := (hC.subset Set.inter_subset_left).insert 1
  obtain ⟨η,hη,hmin⟩ := Set.exists_min_image S id hS ⟨1,Set.mem_insert 1 _⟩
  have hp : 0 < η := by
    rcases hη with he | he
    · rw [he]
      norm_num
    · exact he.2
  refine ⟨η,hp,?_⟩
  intro P hP r i j hij
  apply hmin
  apply Set.mem_insert_of_mem
  refine ⟨?_,hij⟩
  exact Set.mem_iUnion.mpr ⟨P,Set.mem_iUnion.mpr ⟨hP,⟨(r,i,j),rfl⟩⟩⟩

end DegreeSix.Tensor
