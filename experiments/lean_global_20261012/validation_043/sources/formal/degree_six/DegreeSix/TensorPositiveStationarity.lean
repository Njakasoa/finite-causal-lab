import DegreeSix.TensorAdditiveVariation
import DegreeSix.TensorCellBasis
import DegreeSix.TensorWeightedNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling

theorem other_mode_product_nonnegative (p : Potential) (hp : p∈unitDomain)
    (r : Fin 3) (e : Cell) : 0 ≤ otherModeProduct p r e := by
  fin_cases r
  · exact mul_nonneg (hp.1 1 _) (hp.1 2 _)
  · exact mul_nonneg (hp.1 0 _) (hp.1 2 _)
  · exact mul_nonneg (hp.1 0 _) (hp.1 1 _)

theorem mode_slope_positive (A : RealTensor) (hA : ∀ e, 0 < A e)
    (p : Potential) (hp : p∈unitDomain) (r : Fin 3) (i : Labels) :
    0 < modeSlope A p r i := by
  obtain ⟨j0,h0⟩ := unit_mode_positive_coordinate p hp 0
  obtain ⟨j1,h1⟩ := unit_mode_positive_coordinate p hp 1
  obtain ⟨j2,h2⟩ := unit_mode_positive_coordinate p hp 2
  have hpos (e : Cell) (he : coordinate e r=i) (hprod : 0 < otherModeProduct p r e) :
      0 < modeSlope A p r i := by
    have hh : 0 < (if coordinate e r=i then A e*otherModeProduct p r e else 0) := by
      rw [ite_eq_left he]; exact mul_pos (hA e) hprod
    apply hh.trans_le
    unfold modeSlope
    exact Finset.single_le_sum
      (f := fun d : Cell => if coordinate d r=i then A d*otherModeProduct p r d else 0)
      (fun d _ => by
      split
      · exact mul_nonneg (hA d).le (other_mode_product_nonnegative p hp r d)
      · rfl) (Finset.mem_univ e)
  fin_cases r
  · exact hpos (i,j1,j2) rfl (mul_pos h1 h2)
  · exact hpos (j0,i,j2) rfl (mul_pos h0 h2)
  · exact hpos (j0,j1,i) rfl (mul_pos h0 h1)

/-- Positivity is a conclusion for every actual maximizer of a strictly
    positive tensor, not an assumption about its selected support. -/
theorem positive_tensor_maximizer_positive (A : RealTensor) (hA : ∀ e, 0 < A e)
    (p : Potential) (hp : p∈unitDomain) (he : evaluate A p=norm A) :
    ∀ r i, 0 < p r i := by
  have hn := norm_positive_of_cell A (0,0,0) (hA _)
  intro r i
  have hs := maximizer_mode_slope_le A (fun e => (hA e).le) p hp he hn r i
  have hw := mode_slope_positive A hA p hp r i
  have hx := hp.1 r i
  by_contra h
  have hz : p r i=0 := le_antisymm (le_of_not_gt h) hx
  rw [hz] at hs
  norm_num at hs
  linarith

theorem slope_weighted_margin (A : RealTensor) (p : Potential) (r : Fin 3) (i : Labels) :
    p r i*modeSlope A p r i=margin (weightedTensor A p) r i := by
  simp only [modeSlope,margin,Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  by_cases h : coordinate e r=i
  · simp only [h,ite_true,weightedTensor]
    rw [← h]
    have he := other_mode_product_identity p r e
    nlinarith only [congrArg (fun z : ℝ => A e*z) he]
  · simp only [h,ite_false,mul_zero]

theorem slope_euler_identity (A : RealTensor) (p : Potential) (r : Fin 3) :
    (∑ i, p r i*modeSlope A p r i)=evaluate A p := by
  simp only [slope_weighted_margin,sum_margins]
  rfl

theorem positive_tensor_maximizer_stationarity (A : RealTensor) (hA : ∀ e, 0 < A e)
    (p : Potential) (hp : p∈unitDomain) (he : evaluate A p=norm A) :
    ∀ r i, modeSlope A p r i=norm A*(p r i)^2 := by
  have hn := norm_positive_of_cell A (0,0,0) (hA _)
  have hyp := positive_tensor_maximizer_positive A hA p hp he
  intro r i
  let D : Labels → ℝ := fun j => p r j*(norm A*(p r j)^2-modeSlope A p r j)
  have hD (j : Labels) : 0 ≤ D j := mul_nonneg (hp.1 r j)
    (sub_nonneg.mpr (maximizer_mode_slope_le A (fun e => (hA e).le) p hp he hn r j))
  have hsum : (∑ j, D j)=0 := by
    have ht (j : Labels) : D j=norm A*(p r j)^3-p r j*modeSlope A p r j := by dsimp [D]; ring
    simp only [ht,Finset.sum_sub_distrib,← Finset.mul_sum,hp.2,mul_one,slope_euler_identity,he,sub_self]
  have hi : D i=0 := le_antisymm
    ((Finset.single_le_sum (fun j _ => hD j) (Finset.mem_univ i)).trans_eq hsum) (hD i)
  have hh : norm A*(p r i)^2-modeSlope A p r i=0 :=
    (mul_eq_zero.mp hi).resolve_left (ne_of_gt (hyp r i))
  linarith

theorem positive_tensor_maximizer_weighted_margins (A : RealTensor) (hA : ∀ e, 0 < A e)
    (p : Potential) (hp : p∈unitDomain) (he : evaluate A p=norm A) :
    ∀ r i, margin (weightedTensor A p) r i=norm A*(p r i)^3 := by
  intro r i
  rw [← slope_weighted_margin,positive_tensor_maximizer_stationarity A hA p hp he]
  ring

theorem positive_tensor_spectral_certificate (A : RealTensor) (hA : ∀ e, 0 < A e) :
    ∃ p, p∈unitDomain ∧ (∀ r i, 0 < p r i) ∧
      evaluate A p=norm A ∧ ∀ r i, margin (weightedTensor A p) r i=norm A*(p r i)^3 := by
  obtain ⟨p,hp,_,he⟩ := norm_maximizer A
  exact ⟨p,hp,positive_tensor_maximizer_positive A hA p hp he.symm,he.symm,
    positive_tensor_maximizer_weighted_margins A hA p hp he.symm⟩

end DegreeSix.Tensor
