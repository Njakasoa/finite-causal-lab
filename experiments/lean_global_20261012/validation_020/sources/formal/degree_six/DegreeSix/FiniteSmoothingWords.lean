import DegreeSix.TensorSmoothingHistory
import Mathlib.Data.Set.Finite.List

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling

abbrev BoundedSmoothingStep (N : ℕ) := {s : SmoothingStep // 2 ≤ s.gap ∧ s.gap ≤ 2*N}

instance boundedSmoothingStepFinite (N : ℕ) : Finite (BoundedSmoothingStep N) := by
  apply Finite.of_injective (fun s : BoundedSmoothingStep N =>
    (s.1.mode,s.1.source,s.1.target,(⟨s.1.gap,by have h := s.2.2; omega⟩ : Fin (2*N+1))))
  rintro ⟨⟨t,i,j,g⟩,hs⟩ ⟨⟨u,k,l,h⟩,ht⟩ he
  apply Subtype.ext
  simp only [Prod.mk.injEq,Fin.mk.injEq] at he
  rcases he with ⟨rfl,rfl,rfl,rfl⟩
  rfl

def boundedSmoothingWords (N : ℕ) : Set (List SmoothingStep) :=
  {L | L.length ≤ 24*N^2 ∧ ∀ s ∈ L, 2 ≤ s.gap ∧ s.gap ≤ 2*N}

/-- This set includes all bounded histories, without fixing a strategy or
    searching a finite grid of tensors. Its definition is independent of q. -/
theorem bounded_smoothing_words_finite (N : ℕ) : (boundedSmoothingWords N).Finite := by
  apply ((List.finite_length_le (BoundedSmoothingStep N) (24*N^2)).image
    (List.map (fun s : BoundedSmoothingStep N => s.1))).subset
  intro L hL
  let K : List (BoundedSmoothingStep N) := L.attach.map (fun s => ⟨s.1,hL.2 s.1 s.2⟩)
  refine ⟨K,?_,?_⟩
  · simpa [K] using hL.1
  · simp [K,List.map_map,Function.comp_def]

theorem smoothing_history_mem_words {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q N : ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) : L ∈ boundedSmoothingWords N :=
  ⟨smoothing_history_length_window h q N hD,smoothing_history_letters_window h q N hD⟩

def finiteSmoothingOperators (N : ℕ) : Set (RealTensor → RealTensor) :=
  (fun L => smoothTensor L) '' boundedSmoothingWords N

theorem finite_smoothing_operators_finite (N : ℕ) : (finiteSmoothingOperators N).Finite :=
  (bounded_smoothing_words_finite N).image _

theorem smoothing_history_operator_mem {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q N : ℕ)
    (hD : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) :
    smoothTensor L ∈ finiteSmoothingOperators N :=
  ⟨L,smoothing_history_mem_words h q N hD,rfl⟩

end DegreeSix.Tensor
