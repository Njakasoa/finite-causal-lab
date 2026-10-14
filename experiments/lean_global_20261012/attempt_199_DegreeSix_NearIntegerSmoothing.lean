import DegreeSix.TensorSmoothingRealization
import DegreeSix.FiniteSmoothingWords
import DegreeSix.NearMarginOffsetFamily

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem degree_window_of_square_bound (q N : ℕ) (D : DegreeTable) (C : ℝ)
    (hC : C < N) (hD : ∀ r, ((D r : ℝ)-(q : ℝ))^2 ≤ C) :
    ∀ r, q-(N+1) ≤ D r ∧ D r ≤ q+(N+1) := by
  intro r
  have hs : ((D r : ℝ)-(q : ℝ))^2 ≤ (N : ℝ) := (hD r).trans hC.le
  have hlo : (q : ℝ) ≤ (D r : ℝ)+((N : ℝ)+1) := by
    nlinarith only [hs,sq_nonneg ((D r : ℝ)-(q : ℝ)+1/2)]
  have hhi : (D r : ℝ) ≤ (q : ℝ)+((N : ℝ)+1) := by
    nlinarith only [hs,sq_nonneg ((D r : ℝ)-(q : ℝ)-1/2)]
  have hl : q ≤ D r+(N+1) := by exact_mod_cast hlo
  have hh : D r ≤ q+(N+1) := by exact_mod_cast hhi
  constructor <;> omega

/-- One finite family works for every near integer tensor, simultaneously
    over all q≥6. Central support and individually balanced degrees are not
    assumptions; the balanced tensor is obtained by the stored operator. -/
theorem near_integer_finite_smoothing (K : ℝ) (hK : 0 ≤ K) :
    ∃ N : ℕ, ∀ (q : ℕ), 6 ≤ q → ∀ A : IntegerTensor, A ∈ integerDomain q →
      norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ (E : DegreeTable) (L : List SmoothingStep),
        L ∈ boundedSmoothingWords N ∧
        SmoothingHistory (fun r => naturalMargin A r.1 r.2) L E ∧
        smoothTensor L ∈ finiteSmoothingOperators N ∧
        smoothTensor L (castTensor A) ∈ relaxedDomain q ∧
        HasMargins E (smoothTensor L (castTensor A)) ∧
        norm (smoothTensor L (castTensor A)) ≤ norm (castTensor A) ∧
        BalancedDegrees E ∧ (∀ t i, q ≤ E (t,i) ∧ E (t,i) ≤ q+1) ∧
        (∀ t, (Finset.univ.filter (fun i => E (t,i)=q)).card=6 ∧
          (Finset.univ.filter (fun i => E (t,i)=q+1)).card=10) := by
  obtain ⟨N,hN⟩ := exists_nat_gt (marginOffsetSquareBound K)
  refine ⟨N+1,?_⟩
  intro q hq A hA hnear
  have hoff := near_integer_margin_offsets_mem K hK q hq hA hnear
  let D : DegreeTable := fun r => naturalMargin A r.1 r.2
  have hsq (r : Fin 3 × Labels) : ((D r : ℝ)-(q : ℝ))^2 ≤ marginOffsetSquareBound K := by
    simpa only [D,integerMarginOffsets,Int.cast_sub,Int.cast_natCast] using hoff r
  have hwindow := degree_window_of_square_bound q N D (marginOffsetSquareBound K) hN hsq
  have hD : HasMargins D (castTensor A) := fun t i => cast_tensor_margin A t i
  obtain ⟨E,L,hL,hlen,hletters,hB,hE,hNorm,hbal,hlevels,hcounts⟩ :=
    exists_bounded_two_level_smoothing q (N+1) (cast_integer_mem_relaxed hA) hD hwindow
  exact ⟨E,L,⟨hlen,hletters⟩,hL,smoothing_history_operator_mem hL q (N+1) hwindow,
    hB,hE,hNorm,hbal,hlevels,hcounts⟩

end DegreeSix.Tensor
