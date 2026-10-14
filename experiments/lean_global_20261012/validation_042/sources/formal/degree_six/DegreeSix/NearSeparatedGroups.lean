import DegreeSix.NearNoCrossSmoothing
import DegreeSix.SeparatedGroupMargins

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- The original integer tensor has derived six/ten groups and exact group
    degree sums. This does not assume or assert individual degree balance. -/
theorem near_integer_separated_groups (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ σ : HighTypes, (∀ r i, σ r i ≤ 1) ∧ (∀ r, (∑ i, σ r i)=10) ∧
        (∀ r, (Finset.univ.filter (fun i => σ r i=0)).card=6 ∧
          (Finset.univ.filter (fun i => σ r i=1)).card=10) ∧
        (∀ r, (∑ i, (naturalMargin A r i : ℝ)*(σ r i : ℝ))=10*((q : ℝ)+1)) ∧
        (∀ r, (∑ i ∈ Finset.univ.filter (fun i => σ r i=0), naturalMargin A r i)=6*q ∧
          (∑ i ∈ Finset.univ.filter (fun i => σ r i=1), naturalMargin A r i)=10*(q+1)) ∧
        relaxedMinimum q ≤ evaluate (castTensor A) (twoLevelProfile σ (scalarParameter q)) := by
  obtain ⟨N,Q,hQ,h⟩ := near_integer_no_cross_level_smoothing K hK
  refine ⟨Q,hQ,?_⟩
  intro q hq A hA hnear
  obtain ⟨E,L,_,hL,hB,hE,_,hbal,_,_,hno⟩ := h q hq A hA hnear
  have hcast := cast_integer_mem_relaxed hA
  have hD : HasMargins (fun r => naturalMargin A r.1 r.2) (castTensor A) := cast_tensor_margin A
  have hP := smoothing_matrices_bistochastic L (smoothing_history_valid_gaps hL)
  have hs := has_margins_sum hB hE
  let σ := pulledHighTypes (smoothingMatrices L) (degreeHigh q E)
  refine ⟨σ,pulled_high_binary _ _,?_,?_,?_,?_,?_⟩
  · intro r
    exact (pulled_high_sum _ hP _ (degree_high_binary q E) hno r).trans
      (balanced_degree_high_sum q E hs hbal r)
  · exact history_pulled_high_counts q hL hcast hD hbal hno
  · intro r
    exact history_pulled_high_degree_sum q hL hcast hD hbal hno r
  · intro r
    exact history_pulled_level_degree_sums q hL hcast hD hbal hno r
  · exact history_pulled_scalar_test q (by omega) hL hcast hD hbal hno

end DegreeSix.Tensor
