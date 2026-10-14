import DegreeSix.TensorSmoothingHistory

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem smoothing_step_weight (s : SmoothingStep) (hg : 2 ≤ s.gap) :
    0 ≤ 1/(s.gap : ℝ) ∧ 1/(s.gap : ℝ) ≤ 1 := by
  have hr : (2 : ℝ) ≤ s.gap := by exact_mod_cast hg
  have hp : (0 : ℝ) < s.gap := by linarith
  exact ⟨(one_div_pos.mpr hp).le,(div_le_one hp).mpr (by linarith)⟩

theorem smoothing_step_norm_le (s : SmoothingStep) (hg : 2 ≤ s.gap) (A : RealTensor) :
    norm (applySmoothingStep s A) ≤ norm A := by
  have hw := smoothing_step_weight s hg
  exact norm_permute_mix_le hw.1 hw.2 _ A

theorem smoothing_step_margins (s : SmoothingStep) {D : DegreeTable} {A : RealTensor}
    (hD : HasMargins D A) (hgap : s.gap=D (s.mode,s.source)-D (s.mode,s.target))
    (hd : D (s.mode,s.target)+2 ≤ D (s.mode,s.source)) :
    HasMargins (DegreeSix.Blocks.transfer D (s.mode,s.source) (s.mode,s.target))
      (applySmoothingStep s A) := by
  have hle : D (s.mode,s.target) ≤ D (s.mode,s.source) := by omega
  unfold applySmoothingStep
  rw [hgap,Nat.cast_sub hle]
  exact margin_transfer_mix D A hD s.mode s.source s.target hd

/-- The operator stored by the history itself realizes the transfer. Its
    nonnegativity, total mass, integral margins and norm bound are conclusions. -/
theorem smoothing_step_feasible (q : ℕ) (s : SmoothingStep) {D : DegreeTable} {A : RealTensor}
    (hA : A ∈ relaxedDomain q) (hD : HasMargins D A)
    (hgap : s.gap=D (s.mode,s.source)-D (s.mode,s.target))
    (hd : D (s.mode,s.target)+2 ≤ D (s.mode,s.source)) :
    applySmoothingStep s A ∈ relaxedDomain q ∧
      HasMargins (DegreeSix.Blocks.transfer D (s.mode,s.source) (s.mode,s.target))
        (applySmoothingStep s A) ∧ norm (applySmoothingStep s A) ≤ norm A := by
  have hg : 2 ≤ s.gap := by omega
  have hw := smoothing_step_weight s hg
  have hX := smoothing_step_margins s hD hgap hd
  refine ⟨?_,hX,smoothing_step_norm_le s hg A⟩
  apply (relaxed_iff_integer_margins q _).mpr
  refine ⟨mix_tensor_nonnegative hw.1 hw.2 hA.1 (fun e => hA.1 _),?_,?_⟩
  · change mass (mixTensor _ A (permuteTensor _ A))= _
    rw [mass_mix,mass_permute,hA.2.1]
    ring
  · intro t i
    exact ⟨DegreeSix.Blocks.transfer D (s.mode,s.source) (s.mode,s.target) (t,i),hX t i⟩

theorem smoothing_history_realizes {D E : DegreeTable} {L : List SmoothingStep}
    (h : SmoothingHistory D L E) (q : ℕ) {A : RealTensor}
    (hA : A ∈ relaxedDomain q) (hD : HasMargins D A) :
    smoothTensor L A ∈ relaxedDomain q ∧ HasMargins E (smoothTensor L A) ∧
      norm (smoothTensor L A) ≤ norm A := by
  induction h with
  | nil => exact ⟨hA,hD,le_rfl⟩
  | snoc prior s hgap hd ih =>
    have hs := smoothing_step_feasible q s ih.1 ih.2.1 hgap hd
    rw [smooth_tensor_snoc]
    exact ⟨hs.1,hs.2.1,hs.2.2.trans ih.2.2⟩

/-- A bounded explicit word balances every feasible tensor whose natural
    margins lie in a fixed window. All q, including zero, are allowed. -/
theorem exists_bounded_two_level_smoothing (q N : ℕ) {A : RealTensor} {D : DegreeTable}
    (hA : A ∈ relaxedDomain q) (hD : HasMargins D A)
    (hwindow : ∀ r, q-N ≤ D r ∧ D r ≤ q+N) :
    ∃ (E : DegreeTable) (L : List SmoothingStep), SmoothingHistory D L E ∧
      L.length ≤ 24*N^2 ∧ (∀ s ∈ L, 2 ≤ s.gap ∧ s.gap ≤ 2*N) ∧
      smoothTensor L A ∈ relaxedDomain q ∧ HasMargins E (smoothTensor L A) ∧
      norm (smoothTensor L A) ≤ norm A ∧ BalancedDegrees E ∧
      (∀ t i, q ≤ E (t,i) ∧ E (t,i) ≤ q+1) ∧
      (∀ t, (Finset.univ.filter (fun i => E (t,i)=q)).card=6 ∧
        (Finset.univ.filter (fun i => E (t,i)=q+1)).card=10) := by
  obtain ⟨E,L,hL,hb,hlen,hletters⟩ := exists_bounded_balanced_smoothing q N D hwindow
  have hr := smoothing_history_realizes hL q hA hD
  have hs := has_margins_sum hr.1 hr.2.1
  exact ⟨E,L,hL,hlen,hletters,hr.1,hr.2.1,hr.2.2,hb,
    balanced_degrees_levels q E hs hb,fun t =>
      ⟨balanced_degrees_low_count q E hs hb t,balanced_degrees_high_count q E hs hb t⟩⟩

end DegreeSix.Tensor
