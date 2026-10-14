import DegreeSix.LayerChordDefect

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def outerCellLossConstant : ℝ := levelGapConstant^2/4

theorem outer_cell_loss_constant_positive : 0 < outerCellLossConstant := by
  unfold outerCellLossConstant levelGapConstant
  norm_num

/-- An outer cell of mass at least one costs order q^-2 in the actual norm,
    using only binary group counts and the exact total high-degree moment. -/
theorem noncentral_cell_norm_gap (q : ℕ) (hq : 40 ≤ q) (A : RealTensor)
    (hA : ∀ e, 0 ≤ A e) (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1)
    (hs : ∀ r, (∑ i, σ r i)=10) (hmass : mass A=16*(q : ℝ)+10)
    (hmoment : (∑ e, A e*(cellHigh σ e : ℝ))=30*((q : ℝ)+1))
    (e : Cell) (he : ¬centralTypesCell σ e) (hentry : 1 ≤ A e) :
    outerCellLossConstant/(q : ℝ)^2 ≤ norm A-relaxedMinimum q := by
  have ht := scalar_parameter_small_bounds q (by omega)
  have ht0 : 0 ≤ scalarParameter q := by linarith [ht.1]
  have hc := cube_normalizer_quarter_lower ht.1 ht.2
  have hcn : 0 ≤ cubeNormalizer (scalarParameter q) := by linarith
  have hgap := scalar_two_level_gap_lower q hq
  have hgap0 : 0 ≤ levelGapConstant/(q : ℝ) := by unfold levelGapConstant; positivity
  have hsq := pow_le_pow_left₀ hgap0 hgap 2
  have hnum := noncentral_cell_numerator_gap q A hA σ hσ ht.1 hmass hmoment e he hentry
  have heval : evaluate A (twoLevelProfile σ (scalarParameter q))-relaxedMinimum q=
      (cubeNormalizer (scalarParameter q))^3*
        ((∑ f, A f*(scalarParameter q)^(cellHigh σ f))-scalarNumerator q (scalarParameter q)) := by
    rw [relaxed_minimum_eq_scalar q (by omega),evaluate_two_level]
    unfold scalarReference scalarQuotient
    rw [cube_normalizer_cube ht0]
    ring
  calc
    _ = (1/4 : ℝ)*(levelGapConstant/(q : ℝ))^2 := by unfold outerCellLossConstant; field_simp
    _ ≤ cubeNormalizer (scalarParameter q)*(cubeNormalizer (scalarParameter q)*(scalarParameter q-1))^2 :=
      mul_le_mul hc hsq (sq_nonneg _) hcn
    _ = (cubeNormalizer (scalarParameter q))^3*(scalarParameter q-1)^2 := by ring
    _ ≤ (cubeNormalizer (scalarParameter q))^3*
        ((∑ f, A f*(scalarParameter q)^(cellHigh σ f))-scalarNumerator q (scalarParameter q)) :=
      mul_le_mul_of_nonneg_left hnum (pow_nonneg hcn _)
    _ = evaluate A (twoLevelProfile σ (scalarParameter q))-relaxedMinimum q := heval.symm
    _ ≤ _ := sub_le_sub_right (evaluate_le_norm A (two_level_profile_mem σ hσ hs ht0)) _

/-- Integrality is used exactly here: any nonzero cell has mass at least1.
    The resulting support conclusion does not assume individual balance. -/
theorem integer_central_support_of_moments (q : ℕ) (hq : 40 ≤ q) (K : ℝ)
    (hthreshold : K < outerCellLossConstant*(q : ℝ)) (A : IntegerTensor)
    (hA : A ∈ integerDomain q) (hnear : norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) (hs : ∀ r, (∑ i, σ r i)=10)
    (hmoment : (∑ e, castTensor A e*(cellHigh σ e : ℝ))=30*((q : ℝ)+1)) :
    ∀ e, ¬centralTypesCell σ e → A e=0 := by
  have hmass : mass (castTensor A)=16*(q : ℝ)+10 := by
    rw [cast_tensor_mass,hA]
    simp only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat]
  intro e he
  by_contra hz
  have hentry : (1 : ℝ) ≤ castTensor A e := by
    change (1 : ℝ) ≤ (A e : ℝ)
    exact_mod_cast (show 1 ≤ A e by omega)
  have hgap := noncentral_cell_norm_gap q hq (castTensor A) (fun f => Nat.cast_nonneg _) σ hσ hs
    hmass hmoment e he hentry
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have hmul := mul_le_mul_of_nonneg_right (hgap.trans hnear) (pow_nonneg hqp.le 3)
  have he1 : (outerCellLossConstant/(q : ℝ)^2)*(q : ℝ)^3=outerCellLossConstant*(q : ℝ) := by field_simp
  have he2 : (K/(q : ℝ)^3)*(q : ℝ)^3=K := by field_simp
  rw [he1,he2] at hmul
  linarith

theorem uniform_outer_loss_threshold (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 40 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → K < outerCellLossConstant*(q : ℝ) := by
  have hc := outer_cell_loss_constant_positive
  have hfrac : 0 ≤ K/outerCellLossConstant := by positivity
  obtain ⟨Q,hQ⟩ := exists_nat_gt (40+K/outerCellLossConstant)
  have hQ40 : (40 : ℝ) ≤ Q := by linarith
  refine ⟨Q,by exact_mod_cast hQ40,?_⟩
  intro q hq
  have hqr : (Q : ℝ) ≤ q := by exact_mod_cast hq
  have hr : K/outerCellLossConstant < (q : ℝ) := by linarith
  have h := (div_lt_iff₀ hc).mp hr
  nlinarith only [h]

end DegreeSix.Tensor
