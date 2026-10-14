import DegreeSix.TensorTwoLevelTest

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem degree_high_binary (q : ℕ) (D : DegreeTable) (r : Fin 3) (i : Labels) :
    degreeHigh q D r i≤1 := by unfold degreeHigh; split <;> omega

theorem balanced_high_moment (q : ℕ) {A : RealTensor} {D : DegreeTable}
    (hD : HasMargins D A) (hl : ∀ r i, D (r,i)=q+degreeHigh q D r i)
    (hs : ∀ r, (∑ i, degreeHigh q D r i)=10) :
    (∑ e, A e*(cellHigh (degreeHigh q D) e : ℝ))=30*((q : ℝ)+1) := by
  have hi (r : Fin 3) (i : Labels) :
      margin A r i*(degreeHigh q D r i : ℝ)=((q : ℝ)+1)*(degreeHigh q D r i : ℝ) := by
    rw [hD r i,hl,Nat.cast_add]
    by_cases h : D (r,i)=q+1 <;> simp [degreeHigh,h]
  have hs' (r : Fin 3) : (∑ i, (degreeHigh q D r i : ℝ))=10 := by exact_mod_cast hs r
  calc
    _ = ∑ r, ∑ i, margin A r i*(degreeHigh q D r i : ℝ) := by
      simpa only [cellHigh,Nat.cast_add] using
        (all_margin_test A (fun r i => (degreeHigh q D r i : ℝ))).symm
    _ = ∑ _r : Fin 3, ((q : ℝ)+1)*10 := by simp only [hi,← Finset.mul_sum,hs']
    _ = _ := by rw [Fin.sum_univ_three]; ring

theorem balanced_layer_numerator_lower (q : ℕ) {A : RealTensor}
    (hA : A∈relaxedDomain q) {D : DegreeTable} (hD : HasMargins D A)
    (hl : ∀ r i, D (r,i)=q+degreeHigh q D r i)
    (hs : ∀ r, (∑ i, degreeHigh q D r i)=10) {t : ℝ} (ht : 0≤t) :
    scalarNumerator q t≤∑ e, A e*t^(cellHigh (degreeHigh q D) e) := by
  have h := layer_sum_lower hA.1 (degreeHigh q D) (degree_high_binary q D) ht
  have hm : mass A=16*(q : ℝ)+10 := by exact_mod_cast hA.2.1
  rw [hm,balanced_high_moment q hD hl hs] at h
  unfold scalarNumerator
  nlinarith

theorem balanced_scalar_lower (q : ℕ) {A : RealTensor}
    (hA : A∈relaxedDomain q) {D : DegreeTable} (hD : HasMargins D A)
    (hl : ∀ r i, D (r,i)=q+degreeHigh q D r i)
    (hs : ∀ r, (∑ i, degreeHigh q D r i)=10) {t : ℝ} (ht : 0≤t) :
    scalarQuotient q t≤norm A := by
  have htest := evaluate_le_norm A
    (two_level_profile_mem (degreeHigh q D) (degree_high_binary q D) hs ht)
  rw [evaluate_two_level,cube_normalizer_cube ht] at htest
  have hnum := balanced_layer_numerator_lower q hA hD hl hs ht
  have hden : 0≤1/scalarDenominator t := (one_div_pos.mpr (scalar_denominator_positive ht)).le
  have hb := mul_le_mul_of_nonneg_left hnum hden
  have hlower : scalarQuotient q t≤(1/scalarDenominator t)*
      (∑ e, A e*t^(cellHigh (degreeHigh q D) e)) := by
    simpa only [scalarQuotient,div_eq_mul_inv,one_mul,mul_comm] using hb
  exact hlower.trans htest

/-- The lower bound is for the actual relaxed minimum. Its balanced
    minimizer is constructed, not assumed to contain only central layers. -/
theorem relaxed_minimum_scalar_lower (q : ℕ) {t : ℝ} (ht : 0≤t) :
    scalarQuotient q t≤relaxedMinimum q := by
  obtain ⟨D,B,hB,hD,he,_,hl,hs⟩ := balanced_relaxed_minimum_attained q
  rw [← he]
  exact balanced_scalar_lower q hB hD hl hs ht

theorem scalar_reference_le_relaxed (q : ℕ) (hq : 6≤q) :
    scalarReference q≤relaxedMinimum q := by
  have ht := (scalar_parameter_spec q hq).1
  exact relaxed_minimum_scalar_lower q (by linarith : 0≤scalarParameter q)

end DegreeSix.Tensor
