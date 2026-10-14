import DegreeSix.StochasticLevelPartition
import DegreeSix.SmoothingMarginMatrix

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem smoothing_history_valid_gaps {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) : ∀ s ∈ L, 2 ≤ s.gap := by
  induction h with
  | nil => simp
  | snoc prior s hgap hd ih =>
    intro u hu
    rw [List.mem_append,List.mem_singleton] at hu
    rcases hu with hu | hu
    · exact ih u hu
    · subst u
      omega

theorem degree_high_degree_sum (q : ℕ) (E : DegreeTable) (r : Fin 3)
    (hc : (∑ j, degreeHigh q E r j)=10) :
    (∑ j, (E (r,j) : ℝ)*(degreeHigh q E r j : ℝ))=10*((q : ℝ)+1) := by
  have hi (j : Labels) : (E (r,j) : ℝ)*(degreeHigh q E r j : ℝ)=
      ((q : ℝ)+1)*(degreeHigh q E r j : ℝ) := by
    by_cases hh : E (r,j)=q+1 <;> simp [degreeHigh,hh]
  have hcast : (∑ j, (degreeHigh q E r j : ℝ))=10 := by exact_mod_cast hc
  simp only [hi,← Finset.mul_sum,hcast]
  ring

theorem history_pulled_high_counts (q : ℕ) {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) {A : RealTensor} (hA : A ∈ relaxedDomain q)
    (hD : HasMargins D A) (hb : BalancedDegrees E)
    (hno : NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E)) (r : Fin 3) :
    (Finset.univ.filter (fun i => pulledHighTypes (smoothingMatrices L) (degreeHigh q E) r i=0)).card=6 ∧
      (Finset.univ.filter (fun i => pulledHighTypes (smoothingMatrices L) (degreeHigh q E) r i=1)).card=10 := by
  have hr := smoothing_history_realizes h q hA hD
  have hs := has_margins_sum hr.1 hr.2.1
  exact pulled_high_counts _ (smoothing_matrices_bistochastic L (smoothing_history_valid_gaps h)) _
    (degree_high_binary q E) (balanced_degree_high_sum q E hs hb) hno r

theorem history_pulled_high_degree_sum (q : ℕ) {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) {A : RealTensor} (hA : A ∈ relaxedDomain q)
    (hD : HasMargins D A) (hb : BalancedDegrees E)
    (hno : NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E)) (r : Fin 3) :
    (∑ i, (D (r,i) : ℝ)*(pulledHighTypes (smoothingMatrices L) (degreeHigh q E) r i : ℝ))=
      10*((q : ℝ)+1) := by
  have hr := smoothing_history_realizes h q hA hD
  have hs := has_margins_sum hr.1 hr.2.1
  rw [pulled_high_degree_moment _ (smoothing_matrices_bistochastic L (smoothing_history_valid_gaps h))
    _ (degree_high_binary q E) hno D E (smoothing_history_degree_matrix h q hA hD)]
  exact degree_high_degree_sum q E r (balanced_degree_high_sum q E hs hb r)

/-- Group sizes and group degree sums are conclusions about the original
    tensor. The degrees within either group need not yet be balanced. -/
theorem history_pulled_level_degree_sums (q : ℕ) {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) {A : RealTensor} (hA : A ∈ relaxedDomain q)
    (hD : HasMargins D A) (hb : BalancedDegrees E)
    (hno : NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E)) (r : Fin 3) :
    (∑ i ∈ Finset.univ.filter (fun i => pulledHighTypes (smoothingMatrices L) (degreeHigh q E) r i=0), D (r,i))=6*q ∧
      (∑ i ∈ Finset.univ.filter (fun i => pulledHighTypes (smoothingMatrices L) (degreeHigh q E) r i=1), D (r,i))=10*(q+1) := by
  let τ := pulledHighTypes (smoothingMatrices L) (degreeHigh q E)
  have hτ (i : Labels) : τ r i ≤ 1 := pulled_high_binary _ _ r i
  have hm : (∑ i, D (r,i)*τ r i)=10*(q+1) := by
    exact_mod_cast history_pulled_high_degree_sum q h hA hD hb hno r
  have hh : (∑ i ∈ Finset.univ.filter (fun i => τ r i=1), D (r,i))=10*(q+1) := by
    rw [Finset.sum_filter]
    calc
      _ = ∑ i, D (r,i)*τ r i := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : τ r i=1
        · simp only [hi,ite_true,mul_one]
        · have hz : τ r i=0 := by have h := hτ i; omega
          simp only [hi,hz,ite_false,mul_zero]
      _ = _ := hm
  have he : (∑ i ∈ Finset.univ.filter (fun i => τ r i=0), D (r,i))+
      (∑ i ∈ Finset.univ.filter (fun i => τ r i=1), D (r,i))=16*q+10 := by
    rw [Finset.sum_filter,Finset.sum_filter,← Finset.sum_add_distrib]
    calc
      _ = ∑ i, D (r,i) := by
        apply Finset.sum_congr rfl
        intro i _
        have hi := hτ i
        split_ifs <;> omega
      _ = _ := has_margins_sum hA hD r
  change _=6*q ∧ _=10*(q+1)
  change _=6*q ∧ _=10*(q+1) at ⊢
  exact ⟨by change (∑ i ∈ Finset.univ.filter (fun i => τ r i=0), D (r,i))=6*q; omega,hh⟩

theorem history_pulled_scalar_test (q : ℕ) (hq : 6 ≤ q) {D E : DegreeTable}
    {L : List SmoothingStep} (h : SmoothingHistory D L E) {A : RealTensor}
    (hA : A ∈ relaxedDomain q) (hD : HasMargins D A) (hb : BalancedDegrees E)
    (hno : NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E)) :
    relaxedMinimum q ≤ evaluate A (twoLevelProfile
      (pulledHighTypes (smoothingMatrices L) (degreeHigh q E)) (scalarParameter q)) := by
  have ht := smoothing_scalar_test q hq h hA hD hb
  rw [← matrix_profile_smoothing,pulled_high_two_level_profile _
    (smoothing_matrices_bistochastic L (smoothing_history_valid_gaps h)) _ (degree_high_binary q E) hno] at ht
  exact ht

end DegreeSix.Tensor
