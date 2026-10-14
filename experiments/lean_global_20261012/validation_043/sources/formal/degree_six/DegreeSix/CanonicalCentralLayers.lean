import DegreeSix.CanonicalGroupAlignment

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling DegreeSix.Balancing

def splitCentralTensor (A : RealTensor) : Weights :=
  fun l i j k => if allowed l i j k then A (i,j,k) else 0

def splitCentralNatural (A : IntegerTensor) (l : Fin 2) : IntegerTensor :=
  fun e => if allowed l e.1 e.2.1 e.2.2 then A e else 0

theorem split_central_nonnegative (A : RealTensor) (hA : ∀ e, 0 ≤ A e) :
    ∀ l i j k, 0 ≤ splitCentralTensor A l i j k := by
  intro l i j k
  unfold splitCentralTensor
  split <;> simp_all only [le_refl]

theorem split_central_supported (A : RealTensor) :
    ∀ l i j k, ¬allowed l i j k → splitCentralTensor A l i j k=0 := by
  intro l i j k h
  simp only [splitCentralTensor,h,ite_false]

theorem merged_split_central (A : RealTensor) (hc : ∀ e, ¬centralCell e → A e=0) :
    mergedTensor (splitCentralTensor A)=A := by
  funext e
  have hd : ¬(allowed 0 e.1 e.2.1 e.2.2 ∧ allowed 1 e.1 e.2.1 e.2.2) := by
    rw [allowed_high_iff,allowed_high_iff]
    norm_num
    omega
  have hh := central_cell_iff e
  by_cases h0 : allowed 0 e.1 e.2.1 e.2.2
  · have h1 : ¬allowed 1 e.1 e.2.1 e.2.2 := fun h => hd ⟨h0,h⟩
    simp only [mergedTensor,Fin.sum_univ_two,splitCentralTensor,h0,h1,ite_true,ite_false,add_zero]
  · by_cases h1 : allowed 1 e.1 e.2.1 e.2.2
    · simp only [mergedTensor,Fin.sum_univ_two,splitCentralTensor,h0,h1,ite_true,ite_false,zero_add]
    · have hz := hc e (by rw [hh]; exact not_or.mpr ⟨h0,h1⟩)
      simp only [mergedTensor,Fin.sum_univ_two,splitCentralTensor,h0,h1,ite_false,zero_add,hz]

theorem split_central_total_margins (q : ℝ) (A : RealTensor)
    (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, margin A r i=q+highIndicator r i) :
    ∀ r i, Coupling.margin (splitCentralTensor A) 0 r i+Coupling.margin (splitCentralTensor A) 1 r i=
      q+highIndicator r i := by
  intro r i
  rw [← merged_tensor_margin,merged_split_central A hc]
  exact hd r i

theorem split_central_margin_cast (A : IntegerTensor) (l : Fin 2) (r : Fin 3) (i : Labels) :
    Coupling.margin (splitCentralTensor (castTensor A)) l r i=
      (naturalMargin (splitCentralNatural A l) r i : ℝ) := by
  rw [← cast_tensor_margin,margin_as_three_sums]
  fin_cases r <;> simp [Coupling.margin,splitCentralTensor,castTensor,splitCentralNatural]

theorem canonical_type_high_moment (q : ℝ) (A : RealTensor)
    (hd : ∀ r i, margin A r i=q+highIndicator r i) :
    (∑ e, A e*(cellHigh highIndicator e : ℝ))=30*(q+1) := by
  apply cell_high_moment_from_margins
  intro r
  have hi (i : Labels) : margin A r i*(highIndicator r i : ℝ)=(q+1)*(highIndicator r i : ℝ) := by
    rw [hd]
    have hb := high_indicator_binary r i
    have hs : highIndicator r i=0 ∨ highIndicator r i=1 := by omega
    rcases hs with hs | hs <;> simp only [hs,Nat.cast_zero,Nat.cast_one,add_zero,mul_zero,mul_one]
  simp only [hi,← Finset.mul_sum,high_indicator_real_sum]
  ring

/-- This identity is used only after individual balancing has been proved.
    It converts the generic derivative residual into the first-layer error. -/
theorem canonical_stationary_residual (q : ℕ) (hq : 6 ≤ q) (B : Weights)
    (hB : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hd : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    (r : Fin 3) (i : Labels) :
    modeResidual (mergedTensor B) (normalizedReference (scalarParameter q)) (relaxedMinimum q) r i=
      (scalarParameter q-(scalarParameter q)^2)*(Coupling.margin B 0 r i-relaxedDegree q r i)/
        (scalarParameter q)^(3*highIndicator r i) := by
  have ht := scalar_parameter_small_bounds q hq
  have htp : 0 < scalarParameter q := by linarith
  have hS := (scalar_parameter_spec q hq).2.2
  unfold modeResidual
  rw [stationary_central_margin q B hB hd (by linarith : 0 ≤ scalarParameter q) hS,
    relaxed_minimum_eq_scalar q hq]
  change _= (scalarParameter q-(scalarParameter q)^2)*(Coupling.margin B 0 r i-relaxedDegree q r i)/_
  unfold normalizedReference twoLevelProfile scalarReference
  simp only [mul_pow,cube_normalizer_cube (by linarith : 0 ≤ scalarParameter q),← pow_mul,Nat.mul_comm]
  field_simp [ne_of_gt (scalar_denominator_positive htp.le),ne_of_gt htp]
  ring

end DegreeSix.Tensor
