import DegreeSix.NearSeparatedGroups
import DegreeSix.NoncentralNormGap

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem cell_high_moment_from_margins (q : ℝ) (A : RealTensor) (σ : HighTypes)
    (hmargins : ∀ r, (∑ i, margin A r i*(σ r i : ℝ))=10*(q+1)) :
    (∑ e, A e*(cellHigh σ e : ℝ))=30*(q+1) := by
  have hs : (∑ r, ∑ i, margin A r i*(σ r i : ℝ))=30*(q+1) := by
    simp only [hmargins,Fin.sum_univ_three]
    ring
  have h := (all_margin_test A (fun r i => (σ r i : ℝ))).symm.trans hs
  simpa only [cellHigh,Nat.cast_add] using h

/-- All near integer tensors are central for derived six/ten groups above
    a single threshold depending only on K. Individual degree balance and
    bounded first-layer profiles are not imported as hypotheses. -/
theorem near_integer_central_groups (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ σ : HighTypes, (∀ r i, σ r i ≤ 1) ∧ (∀ r, (∑ i, σ r i)=10) ∧
        (∀ r, (Finset.univ.filter (fun i => σ r i=0)).card=6 ∧
          (Finset.univ.filter (fun i => σ r i=1)).card=10) ∧
        (∀ r, (∑ i, (naturalMargin A r i : ℝ)*(σ r i : ℝ))=10*((q : ℝ)+1)) ∧
        (∀ r, (∑ i ∈ Finset.univ.filter (fun i => σ r i=0), naturalMargin A r i)=6*q ∧
          (∑ i ∈ Finset.univ.filter (fun i => σ r i=1), naturalMargin A r i)=10*(q+1)) ∧
        (∀ e, ¬centralTypesCell σ e → A e=0) := by
  obtain ⟨Q,hQ,hgroups⟩ := near_integer_separated_groups K hK
  obtain ⟨R,hR,houter⟩ := uniform_outer_loss_threshold K hK
  refine ⟨max Q R,le_trans hQ (le_max_left _ _),?_⟩
  intro q hq A hA hnear
  have hqQ : Q ≤ q := (le_max_left _ _).trans hq
  have hqR : R ≤ q := (le_max_right _ _).trans hq
  obtain ⟨σ,hσ,hs,hcounts,hhigh,hsums,_⟩ := hgroups q hqQ A hA hnear
  have hmargins (r : Fin 3) : (∑ i, margin (castTensor A) r i*(σ r i : ℝ))=10*((q : ℝ)+1) := by
    simp only [cast_tensor_margin]
    exact hhigh r
  have hmoment := cell_high_moment_from_margins q (castTensor A) σ hmargins
  have hcentral := integer_central_support_of_moments q (by omega) K (houter q hqR) A hA hnear
    σ hσ hs hmoment
  exact ⟨σ,hσ,hs,hcounts,hhigh,hsums,hcentral⟩

/-- The structural centrality conclusion holds for every actual integer
    minimizer, without selecting a particular sequence of minimizers. -/
theorem integer_minimizer_central_groups :
    ∃ Q : ℕ, 7200 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)=integerMinimum q →
      ∃ σ : HighTypes, (∀ r i, σ r i ≤ 1) ∧ (∀ r, (∑ i, σ r i)=10) ∧
        (∀ r, (Finset.univ.filter (fun i => σ r i=0)).card=6 ∧
          (Finset.univ.filter (fun i => σ r i=1)).card=10) ∧
        (∀ r, (∑ i, (naturalMargin A r i : ℝ)*(σ r i : ℝ))=10*((q : ℝ)+1)) ∧
        (∀ r, (∑ i ∈ Finset.univ.filter (fun i => σ r i=0), naturalMargin A r i)=6*q ∧
          (∑ i ∈ Finset.univ.filter (fun i => σ r i=1), naturalMargin A r i)=10*(q+1)) ∧
        (∀ e, ¬centralTypesCell σ e → A e=0) := by
  obtain ⟨Q,hQ,h⟩ := near_integer_central_groups integerGapConstant
    (by norm_num [integerGapConstant,normGapConstant])
  refine ⟨max Q 7200,le_max_right _ _,?_⟩
  intro q hq A hA hmin
  apply h q ((le_max_left _ _).trans hq) A hA
  rw [hmin]
  exact (integer_norm_gap_upper q ((le_max_right _ _).trans hq)).2

end DegreeSix.Tensor
