import DegreeSix.TensorMarginVariance
import DegreeSix.ScalarReferenceExpansion
import DegreeSix.TensorIntegerNormUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def marginOffsetSquareBound (K : ℝ) : ℝ := 832*(2+K)+25/4

theorem integer_mass_real (q : ℕ) {A : IntegerTensor} (hA : A ∈ integerDomain q) :
    mass (castTensor A)=16*(q : ℝ)+10 := by
  rw [cast_tensor_mass,hA]
  simp only [Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat]

theorem degree_offset_variance_identity (d : Labels → ℝ) (q : ℝ)
    (hs : (∑ i, d i)=16*q+10) :
    (∑ i, (d i-q)^2)=(∑ i, (d i-(q+5/8))^2)+25/4 := by
  have hz : (∑ i, (d i-(q+5/8)))=0 := by
    simp only [Finset.sum_sub_distrib,hs,Finset.sum_const,Finset.card_univ,
      Fintype.card_fin,nsmul_eq_mul]
    ring
  have he (i : Labels) : (d i-q)^2=
      (d i-(q+5/8))^2+(5/4)*(d i-(q+5/8))+25/64 := by ring
  simp only [he,Finset.sum_add_distrib,← Finset.mul_sum,hz,mul_zero,add_zero,
    Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
  ring

/-- Uniform bound on the integer margin offsets of every tensor within
    K/q^3 of the true relaxed minimum. Neither central support nor balanced
    margins nor proximity of cell coefficients is assumed. -/
theorem near_integer_margin_offsets (K : ℝ) (hK : 0 ≤ K) (q : ℕ) (hq : 6 ≤ q)
    {A : IntegerTensor} (hA : A ∈ integerDomain q)
    (hnear : norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3) (r : Fin 3) :
    (∑ i, ((naturalMargin A r i : ℝ)-(q : ℝ))^2) ≤ marginOffsetSquareBound K := by
  have hqr : 1 ≤ (q : ℝ) := by exact_mod_cast (show 1≤q by omega)
  have hqp : 0 < (q : ℝ) := by linarith
  have hn : 0 < 16*(q : ℝ)+10 := by positivity
  have hmass := integer_mass_real q hA
  have hnonneg : ∀ e, 0 ≤ castTensor A e := fun e => Nat.cast_nonneg _
  have hvariance := margin_variance_norm_control hnonneg hn hmass r
  have hmean := (relaxed_minimum_mean_bounds q hq).2
  have hq3 : (q : ℝ) ≤ (q : ℝ)^3 := by
    have hp : (1 : ℝ) ≤ (q : ℝ)^2 := one_le_pow₀ hqr
    nlinarith only [mul_nonneg hqp.le (sub_nonneg.mpr hp)]
  have hKq := div_le_div_of_nonneg_left hK hqp hq3
  have hupper : norm (castTensor A)-((q : ℝ)+5/8) ≤ (2+K)/(q : ℝ) := by
    have he : (2+K)/(q : ℝ)=2/(q : ℝ)+K/(q : ℝ) := by ring
    rw [he]
    linarith
  have hmeanid : (16*(q : ℝ)+10)/16=(q : ℝ)+5/8 := by ring
  rw [hmeanid] at hvariance
  have hv : (∑ i, (margin (castTensor A) r i-((q : ℝ)+5/8))^2) ≤ 832*(2+K) := by
    calc
      _ ≤ 32*(16*(q : ℝ)+10)*(norm (castTensor A)-((q : ℝ)+5/8)) := hvariance
      _ ≤ 32*(16*(q : ℝ)+10)*((2+K)/(q : ℝ)) :=
        mul_le_mul_of_nonneg_left hupper (by positivity)
      _ ≤ 32*(26*(q : ℝ))*((2+K)/(q : ℝ)) := by
        apply mul_le_mul_of_nonneg_right _ (by positivity)
        nlinarith
      _ = 832*(2+K) := by field_simp; norm_num
  have he := degree_offset_variance_identity (margin (castTensor A) r) q
    (by rw [sum_margins,hmass])
  simp only [cast_tensor_margin] at hv he
  unfold marginOffsetSquareBound
  linarith

/-- The uniform offset estimate applies in particular to every actual
    integer minimizer, whose existence was already proved. -/
theorem integer_minimizer_margin_offsets (q : ℕ) (hq : 7200 ≤ q)
    {A : IntegerTensor} (hA : A ∈ integerDomain q)
    (hmin : norm (castTensor A)=integerMinimum q) (r : Fin 3) :
    (∑ i, ((naturalMargin A r i : ℝ)-(q : ℝ))^2) ≤ marginOffsetSquareBound integerGapConstant := by
  apply near_integer_margin_offsets integerGapConstant (by norm_num [integerGapConstant,normGapConstant])
    q (by omega) hA
  rw [hmin]
  exact (integer_norm_gap_upper q hq).2

end DegreeSix.Tensor
