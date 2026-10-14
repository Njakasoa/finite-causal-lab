import DegreeSix.CentralTypeResidual
import DegreeSix.ScalarDegreeIntervals

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem near_central_type_residual_square (q : ℕ) (hq : 40 ≤ q) (K : ℝ)
    (A : RealTensor) (hA : ∀ e, 0 ≤ A e) (σ : HighTypes)
    (hσ : ∀ r i, σ r i ≤ 1) (hs : ∀ r, (∑ i, σ r i)=10)
    (hcentral : ∀ e, ¬centralTypesCell σ e → A e=0)
    (hmass : mass A=16*(q : ℝ)+10)
    (hmoment : (∑ e, A e*(cellHigh σ e : ℝ))=30*((q : ℝ)+1))
    (hnear : norm A-relaxedMinimum q ≤ K/(q : ℝ)^3) (r : Fin 3) (i : Labels) :
    (modeResidual A (twoLevelProfile σ (scalarParameter q)) (relaxedMinimum q) r i)^2 ≤
      131072*K/(q : ℝ)^2 := by
  have ht := scalar_parameter_small_bounds q (by omega)
  have htp : 0 < scalarParameter q := by linarith
  have hy := two_level_profile_mem σ hσ hs htp.le
  have hyp := two_level_profile_positive σ htp
  have hβ := two_level_profile_cube_lower σ ht.1 ht.2
  have he : evaluate A (twoLevelProfile σ (scalarParameter q))=relaxedMinimum q := by
    rw [central_type_evaluation q A σ hcentral hmass hmoment htp.le,
      relaxed_minimum_eq_scalar q (by omega)]
    rfl
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have hvalue : 0 ≤ relaxedMinimum q := by linarith [relaxed_minimum_lower q]
  have hupper : relaxedMinimum q ≤ 2*(q : ℝ) := by
    have h := relaxed_minimum_upper q (by omega)
    have hh : (1 : ℝ) ≤ q := by exact_mod_cast (show 1≤q by omega)
    linarith
  exact (near_mode_residual_square q hqp K A hA _ hy hyp hβ _ hvalue hupper he hnear r).2 i

/-- Centrality and group moments suffice: individual balance is a conclusion
    obtained from integrality and the actual norm proximity. -/
theorem central_integer_individual_balance (q : ℕ) (hq : 48 ≤ q) (K : ℝ)
    (hthreshold : 131072*K/(q : ℝ)^2 < 1/64)
    (A : IntegerTensor) (hA : A ∈ integerDomain q) (σ : HighTypes)
    (hσ : ∀ r i, σ r i ≤ 1) (hs : ∀ r, (∑ i, σ r i)=10)
    (hcentral : ∀ e, ¬centralTypesCell σ e → A e=0)
    (hmoment : (∑ e, castTensor A e*(cellHigh σ e : ℝ))=30*((q : ℝ)+1))
    (hnear : norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3) :
    ∀ r i, naturalMargin A r i=q+σ r i := by
  have hn : ∀ e, 0 ≤ castTensor A e := fun e => Nat.cast_nonneg _
  have hc : ∀ e, ¬centralTypesCell σ e → castTensor A e=0 := by
    intro e he
    simp only [castTensor,hcentral e he,Nat.cast_zero]
  have ht := scalar_parameter_small_bounds q (by omega)
  intro r i
  by_contra hbad
  let ρ := modeResidual (castTensor A) (twoLevelProfile σ (scalarParameter q)) (relaxedMinimum q) r i
  have hres : ρ^2 ≤ 131072*K/(q : ℝ)^2 := near_central_type_residual_square q (by omega) K
    (castTensor A) hn σ hσ hs hc (integer_mass_real q hA) hmoment hnear r i
  have hF := first_type_margin_bounds (castTensor A) hn σ r i
  rw [cast_tensor_margin] at hF
  have hform := central_type_residual_formula (castTensor A) σ hc
    (by linarith : 0 < scalarParameter q) (relaxedMinimum q) r i
  rw [cast_tensor_margin] at hform
  have hgap := integer_degree_residual_gap q (naturalMargin A r i) (σ r i) hq (hσ r i)
    (scalarParameter q) (margin (firstTypeTensor (castTensor A) σ) r i) (relaxedMinimum q) ρ
    ht.1 (scalar_parameter_half_bound q hq) hF.1 hF.2 (relaxed_minimum_lower q)
    (relaxed_minimum_three_quarter_upper q (by omega)) hform hbad
  have hsq := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 1/8) hgap 2
  rw [sq_abs] at hsq
  norm_num at hsq
  linarith

theorem uniform_individual_balance_threshold (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 48 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → 131072*K/(q : ℝ)^2 < 1/64 := by
  obtain ⟨Q,hQ⟩ := exists_nat_gt (48+8388608*K)
  have hQ48 : (48 : ℝ) ≤ Q := by linarith
  refine ⟨Q,by exact_mod_cast hQ48,?_⟩
  intro q hq
  have hqr : (Q : ℝ) ≤ q := by exact_mod_cast hq
  have hqp : 0 < (q : ℝ) := by linarith
  have hs : (q : ℝ) ≤ (q : ℝ)^2 := by nlinarith only [mul_nonneg hqp.le (show 0 ≤ (q : ℝ)-1 by linarith)]
  apply (div_lt_iff₀ (sq_pos_of_pos hqp)).mpr
  nlinarith only [hQ,hqr,hs]

/-- One threshold works for every near integer tensor, with derived groups
    and individual degrees q+σ. No chosen sequence or cell positivity is used. -/
theorem near_integer_balanced_central_groups (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 48 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ σ : HighTypes, (∀ r i, σ r i ≤ 1) ∧ (∀ r, (∑ i, σ r i)=10) ∧
        (∀ r, (Finset.univ.filter (fun i => σ r i=0)).card=6 ∧
          (Finset.univ.filter (fun i => σ r i=1)).card=10) ∧
        (∀ r i, naturalMargin A r i=q+σ r i) ∧
        (∀ e, ¬centralTypesCell σ e → A e=0) := by
  obtain ⟨Q,hQ,hcentral⟩ := near_integer_central_groups K hK
  obtain ⟨R,hR,hth⟩ := uniform_individual_balance_threshold K hK
  refine ⟨max Q R,hR.trans (le_max_right _ _),?_⟩
  intro q hq A hA hnear
  have hqQ : Q ≤ q := (le_max_left _ _).trans hq
  have hqR : R ≤ q := (le_max_right _ _).trans hq
  obtain ⟨σ,hσ,hs,hcounts,hhigh,_,hc⟩ := hcentral q hqQ A hA hnear
  have hmargin (r : Fin 3) : (∑ i, margin (castTensor A) r i*(σ r i : ℝ))=10*((q : ℝ)+1) := by
    simp only [cast_tensor_margin]
    exact hhigh r
  have hm := cell_high_moment_from_margins q (castTensor A) σ hmargin
  have hb := central_integer_individual_balance q (by omega) K (hth q hqR) A hA σ hσ hs hc hm hnear
  exact ⟨σ,hσ,hs,hcounts,hb,hc⟩

theorem integer_minimizer_balanced_central_groups :
    ∃ Q : ℕ, 7200 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)=integerMinimum q →
      ∃ σ : HighTypes, (∀ r i, σ r i ≤ 1) ∧ (∀ r, (∑ i, σ r i)=10) ∧
        (∀ r, (Finset.univ.filter (fun i => σ r i=0)).card=6 ∧
          (Finset.univ.filter (fun i => σ r i=1)).card=10) ∧
        (∀ r i, naturalMargin A r i=q+σ r i) ∧
        (∀ e, ¬centralTypesCell σ e → A e=0) := by
  obtain ⟨Q,hQ,h⟩ := near_integer_balanced_central_groups integerGapConstant
    (by norm_num [integerGapConstant,normGapConstant])
  refine ⟨max Q 7200,le_max_right _ _,?_⟩
  intro q hq A hA hmin
  apply h q ((le_max_left _ _).trans hq) A hA
  rw [hmin]
  exact (integer_norm_gap_upper q ((le_max_right _ _).trans hq)).2

end DegreeSix.Tensor
