import DegreeSix.GeneralTensorGHMinimizerEquality
import DegreeSix.GeneralTensorGHIntegerDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Every noncentral integer layer has a uniform quadratic secant defect.
The statement includes the two extreme central indices and all natural j. -/
theorem power_chord_defect_ge_square {z : ℝ} (hz : 1 < z)
    (k j : ℕ) (hj : j ≠ k) (hj1 : j ≠ k + 1) :
    (z - 1)^2 ≤ layerChordDefectAt z k j := by
  have hz0 : 0 ≤ z - 1 := by linarith
  by_cases hlo : j < k
  · have hstep := chord_defect_succ z k j
    have hnext := chord_defect_nonnegative hz.le k (j+1)
    have hpj : 1 ≤ z^j := by
      simpa using (pow_le_pow_right₀ hz.le (by omega : 0 ≤ j))
    have hpk : z^(j+1) ≤ z^k := pow_le_pow_right₀ hz.le (by omega)
    rw [pow_succ] at hpk
    have hdiff : z-1 ≤ z^k-z^j := by
      nlinarith [mul_nonneg (by linarith : 0 ≤ z^j-1) hz0]
    have hprod := mul_le_mul_of_nonneg_right hdiff hz0
    nlinarith [hprod]
  · cases j with
    | zero => omega
    | succ d =>
      have hd : k+1 ≤ d := by omega
      have hstep := chord_defect_succ z k d
      have hprev := chord_defect_nonnegative hz.le k d
      have hpk : 1 ≤ z^k := by
        simpa using (pow_le_pow_right₀ hz.le (by omega : 0 ≤ k))
      have hpd : z^(k+1) ≤ z^d := pow_le_pow_right₀ hz.le hd
      rw [pow_succ] at hpd
      have hdiff : z-1 ≤ z^d-z^k := by
        nlinarith [mul_nonneg (by linarith : 0 ≤ z^k-1) hz0]
      have hprod := mul_le_mul_of_nonneg_right hdiff hz0
      simpa only [Nat.succ_eq_add_one] using
        (show (z-1)^2 ≤ layerChordDefectAt z k (d+1) by nlinarith [hprod])

/-- A single positive natural cell outside the two layers already consumes
at least the square defect. No margin or support condition is assumed. -/
theorem natural_off_layer_defect_lower {m T : ℕ}
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    {z : ℝ} (hz : 1 < z) (k : ℕ) (e : Cell m T)
    (he : 0 < A e) (hk : rowHighCount high e ≠ k)
    (hk1 : rowHighCount high e ≠ k+1) :
    (z-1)^2 ≤ ∑ f, (A f : ℝ) * layerChordDefectAt z k (rowHighCount high f) := by
  have hcell : (1 : ℝ) ≤ (A e : ℝ) := by exact_mod_cast he
  have hdef := power_chord_defect_ge_square hz k (rowHighCount high e) hk hk1
  have hnonneg := chord_defect_nonnegative hz.le k (rowHighCount high e)
  have hmul := mul_le_mul_of_nonneg_right hcell hnonneg
  simp only [one_mul] at hmul
  have hsum : (A e : ℝ) * layerChordDefectAt z k (rowHighCount high e) ≤
      ∑ f, (A f : ℝ) * layerChordDefectAt z k (rowHighCount high f) := by
    exact Finset.single_le_sum (fun f _ => mul_nonneg (Nat.cast_nonneg _)
      (chord_defect_nonnegative hz.le k (rowHighCount high f))) (Finset.mem_univ e)
  simpa only [one_mul] using le_trans hdef (le_trans hmul hsum)

/-- Exact defect accounting for the actual scalar test. This inequality
holds before any balance or central support has been inferred. -/
theorem row_scalar_defect_budget {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (k : ℕ) (a b H : ℝ) (hab : mass A = a+b)
    (hinc : (k : ℝ)*a+((k : ℝ)+1)*b=(T : ℝ)*H)
    {z : ℝ} (hz : 1 < z) :
    (∑ e, A e * layerChordDefectAt z k (rowHighCount high e)) +
      ((∑ e, A e*(rowHighCount high e : ℝ))-(T : ℝ)*H) *
        (z^(k+1)-z^k) ≤
      (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) *
        (norm A-(a*z^k+b*z^(k+1))/
          (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T)) := by
  let M : ℝ := ∑ e, A e*(rowHighCount high e : ℝ)
  let N : ℝ := a*z^k+b*z^(k+1)
  let D : ℝ := ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T
  let G : ℝ := z^(k+1)-z^k
  have hD : 0 < D := by
    rw [show D=scalarDenominator (T := T) (high ⟨0,hT⟩) z from
      (row_scalar_denominator hrm high hh z ⟨0,hT⟩).symm]
    exact scalar_denominator_pos hm _ (by linarith)
  have hChord : (∑ e, A e*layerChordAt z k (rowHighCount high e)) =
      N+(M-(T : ℝ)*H)*G := by
    rw [chord_sum_exact, ← mass, hab]
    change (a+b)*z^k+(M-(k : ℝ)*(a+b))*G=N+(M-(T : ℝ)*H)*G
    rw [← hinc]
    dsimp [N, G]
    ring
  have hDef : (∑ e, A e*layerChordDefectAt z k (rowHighCount high e)) =
      (∑ e, A e*z^(rowHighCount high e)) -
        (∑ e, A e*layerChordAt z k (rowHighCount high e)) := by
    simp only [layerChordDefectAt, mul_sub, Finset.sum_sub_distrib]
  have htest : (∑ e, A e*z^(rowHighCount high e)) ≤ norm A*D := by
    exact (div_le_iff₀ hD).mp
      (row_scalar_test_le_norm hm hT hrm A high hh (by linarith))
  have hND : (N/D)*D=N := div_mul_cancel₀ N (ne_of_gt hD)
  change (∑ e, A e*layerChordDefectAt z k (rowHighCount high e)) +
    (M-(T : ℝ)*H)*G ≤ D*(norm A-N/D)
  nlinarith only [hDef, hChord, htest, hND]

/-- High-group sums of a natural tensor are themselves natural, before
any balance assertion. -/
theorem integer_row_high_group_mass {m T : ℕ} (A : IntegerTensor m T)
    (high : Fin T → Fin m → Bool) (t : Fin T) :
    rowHighGroupMass (integerToReal A) high t =
      ((∑ i, if high t i = true then naturalMargin A t i else 0 : ℕ) : ℝ) := by
  simp only [rowHighGroupMass, integer_to_real_margin, Nat.cast_sum,
    Nat.cast_ite, Nat.cast_zero]

/-- Two explicit small-defect inequalities force exact high-group sums
and central support for a natural tensor. The selected groups may differ
between modes; balance and support are conclusions. -/
theorem integer_small_scalar_defect_structure {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (k H : ℕ) (a b : ℝ) (hab : mass (integerToReal A) = a+b)
    (hinc : (k : ℝ)*a+((k : ℝ)+1)*b=(T : ℝ)*(H : ℝ))
    (hrows : ∀ t, (H : ℝ) ≤ rowHighGroupMass (integerToReal A) high t)
    {z : ℝ} (hz : 1 < z)
    (hsmallGroup :
      (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) *
        (norm (integerToReal A)-(a*z^k+b*z^(k+1))/
          (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T)) < z^(k+1)-z^k)
    (hsmallLayer :
      (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) *
        (norm (integerToReal A)-(a*z^k+b*z^(k+1))/
          (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T)) < (z-1)^2) :
    (∀ t, rowHighGroupMass (integerToReal A) high t=(H : ℝ)) ∧
      (∀ e, rowHighCount high e ≠ k → rowHighCount high e ≠ k+1 → A e=0) := by
  let M : ℝ := ∑ e, (A e : ℝ)*(rowHighCount high e : ℝ)
  let G : ℝ := z^(k+1)-z^k
  let V : ℝ := (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) *
    (norm (integerToReal A)-(a*z^k+b*z^(k+1))/
      (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T))
  let E : ℝ := ∑ e, (A e : ℝ)*layerChordDefectAt z k (rowHighCount high e)
  have hG : 0 < G := sub_pos.mpr (pow_lt_pow_right₀ hz (by omega))
  have hE : 0 ≤ E := Finset.sum_nonneg (fun e _ =>
    mul_nonneg (Nat.cast_nonneg _) (chord_defect_nonnegative hz.le k _))
  have hbudget : E+(M-(T : ℝ)*(H : ℝ))*G ≤ V := by
    exact row_scalar_defect_budget hm hT hrm (integerToReal A) high hh
      k a b (H : ℝ) hab hinc hz
  have hsumrows : (∑ t, rowHighGroupMass (integerToReal A) high t)=M := by
    exact (row_high_moment hT (integerToReal A) high).symm
  have hmoment : M-(T : ℝ)*(H : ℝ) =
      ∑ t, (rowHighGroupMass (integerToReal A) high t-(H : ℝ)) := by
    rw [Finset.sum_sub_distrib, hsumrows]
    simp
  have hM : 0 ≤ M-(T : ℝ)*(H : ℝ) := by
    rw [hmoment]
    exact Finset.sum_nonneg (fun t _ => sub_nonneg.mpr (hrows t))
  constructor
  · intro t
    by_contra hne
    let d : ℕ := ∑ i, if high t i=true then naturalMargin A t i else 0
    have hd : rowHighGroupMass (integerToReal A) high t=(d : ℝ) :=
      integer_row_high_group_mass A high t
    have hdge : H ≤ d := by
      have he := hrows t
      rw [hd] at he
      exact_mod_cast he
    have hdne : d ≠ H := by
      intro he
      exact hne (hd.trans (by rw [he]))
    have hdplus : H+1 ≤ d := by omega
    have hplus : (H : ℝ)+1 ≤ rowHighGroupMass (integerToReal A) high t := by
      rw [hd]
      exact_mod_cast hdplus
    have hpoint : 1 ≤ rowHighGroupMass (integerToReal A) high t-(H : ℝ) := by
      linarith
    have hsum : rowHighGroupMass (integerToReal A) high t-(H : ℝ) ≤
        ∑ s, (rowHighGroupMass (integerToReal A) high s-(H : ℝ)) :=
      Finset.single_le_sum (fun s _ => sub_nonneg.mpr (hrows s)) (Finset.mem_univ t)
    rw [← hmoment] at hsum
    have hprod := mul_le_mul_of_nonneg_right (le_trans hpoint hsum) hG.le
    change V < G at hsmallGroup
    nlinarith only [hbudget, hE, hprod, hsmallGroup]
  · intro e hk hk1
    by_contra hne
    have hpos : 0 < A e := Nat.pos_of_ne_zero hne
    have hdef : (z-1)^2 ≤ E := natural_off_layer_defect_lower A high hz k e hpos hk hk1
    have hprod := mul_nonneg hM hG.le
    change V < (z-1)^2 at hsmallLayer
    linarith only [hbudget, hdef, hprod, hsmallLayer]

end DegreeSix.GeneralTensor
