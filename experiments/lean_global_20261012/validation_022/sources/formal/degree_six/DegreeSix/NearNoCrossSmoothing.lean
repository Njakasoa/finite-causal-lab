import DegreeSix.NoCrossLevelMixing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- Every near integer tensor has a constructed balancing history without
    cross-level mixing, under one threshold common to all q and tensors. -/
theorem near_integer_no_cross_level_smoothing (K : ℝ) (hK : 0 ≤ K) :
    ∃ N Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ (E : DegreeTable) (L : List SmoothingStep), L ∈ boundedSmoothingWords N ∧
        SmoothingHistory (fun r => naturalMargin A r.1 r.2) L E ∧
        smoothTensor L (castTensor A) ∈ relaxedDomain q ∧
        HasMargins E (smoothTensor L (castTensor A)) ∧
        norm (smoothTensor L (castTensor A)) ≤ norm (castTensor A) ∧
        BalancedDegrees E ∧ (∀ t i, q ≤ E (t,i) ∧ E (t,i) ≤ q+1) ∧
        (∀ t, (Finset.univ.filter (fun i => E (t,i)=q)).card=6 ∧
          (Finset.univ.filter (fun i => E (t,i)=q+1)).card=10) ∧
        NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E) := by
  obtain ⟨N,hN⟩ := near_integer_finite_smoothing K hK
  obtain ⟨Q,hQ,hno⟩ := smoothing_history_no_cross_level_mixing K hK N
  refine ⟨N,Q,hQ,?_⟩
  intro q hq A hA hnear
  obtain ⟨E,L,hLN,hL,_,hB,hE,hNorm,hbal,hlevels,hcounts⟩ := hN q (by omega) A hA hnear
  have hD : HasMargins (fun r => naturalMargin A r.1 r.2) (castTensor A) := cast_tensor_margin A
  have hmix := hno q hq (castTensor A) _ E L (cast_integer_mem_relaxed hA) hD hL hLN hbal hnear
  exact ⟨E,L,hLN,hL,hB,hE,hNorm,hbal,hlevels,hcounts,hmix⟩

/-- The statement applies simultaneously to every actual integer minimizer,
    using the already constructed universal K/q^3 upper bound. -/
theorem integer_minimizer_no_cross_level_smoothing :
    ∃ N Q : ℕ, 7200 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)=integerMinimum q →
      ∃ (E : DegreeTable) (L : List SmoothingStep), L ∈ boundedSmoothingWords N ∧
        SmoothingHistory (fun r => naturalMargin A r.1 r.2) L E ∧
        smoothTensor L (castTensor A) ∈ relaxedDomain q ∧
        HasMargins E (smoothTensor L (castTensor A)) ∧ BalancedDegrees E ∧
        NoCrossLevelMixing (smoothingMatrices L) (degreeHigh q E) := by
  obtain ⟨N,Q,hQ,h⟩ := near_integer_no_cross_level_smoothing integerGapConstant
    (by norm_num [integerGapConstant,normGapConstant])
  refine ⟨N,max Q 7200,le_max_right _ _,?_⟩
  intro q hq A hA hmin
  have h7200 : 7200 ≤ q := (le_max_right Q 7200).trans hq
  have hnear : norm (castTensor A)-relaxedMinimum q ≤ integerGapConstant/(q : ℝ)^3 := by
    rw [hmin]
    exact (integer_norm_gap_upper q h7200).2
  obtain ⟨E,L,hLN,hL,hB,hE,_,hbal,_,_,hno⟩ := h q ((le_max_left _ _).trans hq) A hA hnear
  exact ⟨E,L,hLN,hL,hB,hE,hbal,hno⟩

end DegreeSix.Tensor
