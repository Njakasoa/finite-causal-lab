import DegreeSix.GeneralTensorGHMinimizers
import DegreeSix.GeneralTensorNearStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- A weighted marginal error cannot exceed the corresponding actual
normalized-coordinate tangent error on the nonnegative unit domain. -/
theorem weighted_margin_gap_le_tangent {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (x : Potential m T) (hx : x ∈ unitDomain m T)
    (R : ℝ) (t : Fin T) (i : Fin m) :
    |margin (weightedTensor A x) t i - R*(x t i)^T| ≤
      |modeSlope A x t i - R*(x t i)^(T-1)| := by
  have hpow : x t i * (x t i)^(T-1) = (x t i)^T := by
    rw [← pow_succ', Nat.sub_add_cancel hT]
  have heq : margin (weightedTensor A x) t i - R*(x t i)^T =
      x t i * (modeSlope A x t i - R*(x t i)^(T-1)) := by
    rw [weighted_margin_eq_mul_modeSlope, ← hpow]
    ring
  rw [heq, abs_mul, abs_of_nonneg (hx.1 t i)]
  have hx1 := (unit_coordinate_bounds hT hx t i).2
  nlinarith [abs_nonneg (modeSlope A x t i - R*(x t i)^(T-1))]

/-- On the two central layers a wrong low or high margin creates a fixed
tangent error. The scalar test need not maximize the tensor; only its
evaluation being separated from both adjacent integer margins is used. -/
theorem wrong_margin_tangent_gap {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t)=r)
    (k : ℕ) (hk : k < T)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 → A e=0)
    {z q ε B : ℝ} (hz : 1 < z) (hε : 0 < ε)
    (hden : ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T ≤ B)
    (hRlow : q+ε ≤ evaluate A (rowScalarPotential high z))
    (hRhigh : evaluate A (rowScalarPotential high z) ≤ q+1-ε)
    (t : Fin T) (i : Fin m)
    (hwrong : (high t i ≠ true ∧ q+1 ≤ margin A t i) ∨
      (high t i=true ∧ margin A t i ≤ q)) :
    ε/B ≤ |modeSlope A (rowScalarPotential high z) t i -
      evaluate A (rowScalarPotential high z) *
        (rowScalarPotential high z t i)^(T-1)| := by
  let D : ℝ := ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T
  let R : ℝ := evaluate A (rowScalarPotential high z)
  let U : ℝ := rowLayerMargin A high k t i*z^k +
    rowLayerMargin A high (k+1) t i*z^(k+1)
  have hz0 : 0 < z := by linarith
  have hD : 0 < D := by
    dsimp [D]
    rw [← row_scalar_denominator hrm high hh z ⟨0,hT⟩]
    exact scalar_denominator_pos hm _ hz0
  have hB : 0 < B := lt_of_lt_of_le hD hden
  have hεdiv : ε/B ≤ ε/D := by
    apply (div_le_div_iff₀ hB hD).2
    nlinarith [mul_le_mul_of_nonneg_left hden hε.le]
  have h0 := row_layer_margin_nonneg A hA high k t i
  have h1 := row_layer_margin_nonneg A hA high (k+1) t i
  have hsum := row_two_layer_margin A high k hsupport t i
  have hweighted := row_weighted_margin_two_layers hm hT hrm A high hh
    k hsupport hz0 t i
  have hpower := row_scalar_potential_pow hm hT hrm high hh hz0 t i
  have hgap := weighted_margin_gap_le_tangent hT A (rowScalarPotential high z)
    (row_scalar_mem hm hT high hz0) R t i
  have hsmall : ε/D ≤ |margin (weightedTensor A (rowScalarPotential high z)) t i -
      R*(rowScalarPotential high z t i)^T| := by
    rw [hweighted, hpower]
    change ε/D ≤ |U/D - R*((if high t i=true then z^T else 1)/D)|
    rcases hwrong with ⟨hi, hw⟩ | ⟨hi, hw⟩
    · rw [ite_eq_right hi]
      have hpk : 1 ≤ z^k := one_le_pow₀ hz.le
      have hpk1 : 1 ≤ z^(k+1) := one_le_pow₀ hz.le
      have hU : margin A t i ≤ U := by
        dsimp [U]
        nlinarith [mul_le_mul_of_nonneg_left hpk h0,
          mul_le_mul_of_nonneg_left hpk1 h1]
      have hεU : ε ≤ U-R := by dsimp [R]; linarith
      have heq : U/D-R*(1/D)=(U-R)/D := by ring
      rw [heq]
      have hpos : 0 ≤ (U-R)/D := div_nonneg (by linarith) hD.le
      rw [abs_of_nonneg hpos]
      exact div_le_div_of_nonneg_right hεU hD.le
    · rw [ite_eq_left hi]
      have hpk : z^k ≤ z^T := pow_le_pow_right₀ hz.le hk.le
      have hpk1 : z^(k+1) ≤ z^T := pow_le_pow_right₀ hz.le (by omega)
      have hU : U ≤ margin A t i*z^T := by
        rw [hsum, add_mul]
        exact add_le_add (mul_le_mul_of_nonneg_left hpk h0)
          (mul_le_mul_of_nonneg_left hpk1 h1)
      have hp : 1 ≤ z^T := one_le_pow₀ hz.le
      have hεU : ε ≤ R*z^T-U := by
        have hR : q+ε ≤ R := hRlow
        nlinarith [mul_nonneg (by linarith : 0 ≤ R-q-ε) (pow_nonneg hz0.le T),
          mul_nonneg (sub_nonneg.mpr hp) hε.le,
          mul_le_mul_of_nonneg_right hw (pow_nonneg hz0.le T)]
      have heq : U/D-R*(z^T/D)= -((R*z^T-U)/D) := by ring
      rw [heq, abs_neg]
      have hpos : 0 ≤ (R*z^T-U)/D := div_nonneg (by linarith) hD.le
      rw [abs_of_nonneg hpos]
      exact div_le_div_of_nonneg_right hεU hD.le
  exact hεdiv.trans (hsmall.trans hgap)

end DegreeSix.GeneralTensor
