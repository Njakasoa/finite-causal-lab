import DegreeSix.GeneralTensorScalarReference
import DegreeSix.GeneralTensorRelaxedDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

def layerChordAt (z : ℝ) (k j : ℕ) : ℝ :=
  z^k + ((j : ℝ)-(k : ℝ)) * (z^(k+1)-z^k)

theorem power_backward_bound {z : ℝ} (hz : 1 ≤ z) (j n : ℕ) :
    z^(j+n)-z^j ≤ (n : ℝ)*z^(j+n)*(z-1) := by
  induction n with
  | zero => simp
  | succ n hn =>
    have hp : z^(j+n) ≤ z^(j+n+1) :=
      pow_le_pow_right₀ hz (by omega)
    have hm := mul_le_mul_of_nonneg_right hp
      (mul_nonneg (show 0 ≤ (n : ℝ)+1 by positivity) (sub_nonneg.mpr hz))
    have he : z^(j+(n+1)) = z^(j+n)*z := by
      rw [show j+(n+1) = (j+n)+1 by omega, pow_succ]
    have he' : z^(j+n+1) = z^(j+n)*z := by rw [pow_succ]
    simp only [Nat.cast_add, Nat.cast_one] at *
    rw [he]
    rw [he'] at hm
    nlinarith only [hn, hm]

/-- The chord through consecutive integer layers lies below every integer
    layer, including layers on both sides of the chord. -/
theorem power_chord_lower {z : ℝ} (hz : 1 ≤ z) (k j : ℕ) :
    layerChordAt z k j ≤ z^j := by
  have hz0 : 0 ≤ z := by linarith
  have he : z^(k+1)-z^k = z^k*(z-1) := by rw [pow_succ]; ring
  unfold layerChordAt
  rw [he]
  by_cases h : k ≤ j
  · have hb := one_add_mul_sub_le_pow (show -1 ≤ z by linarith) (j-k)
    have hm := mul_le_mul_of_nonneg_left hb (pow_nonneg hz0 k)
    rw [← pow_add, Nat.add_sub_of_le h] at hm
    rw [Nat.cast_sub h] at hm
    nlinarith only [hm]
  · have hj : j ≤ k := by omega
    have hb := power_backward_bound hz j (k-j)
    rw [Nat.add_sub_of_le hj, Nat.cast_sub hj] at hb
    nlinarith only [hb]

/-- An integral row of total mass mq+r has r entries carrying at least
    r(q+1) mass in total. No balance hypothesis is imposed. -/
theorem exists_high_subset {m q r : ℕ} (hrm : r ≤ m)
    (d : Fin m → ℕ) (hsum : (∑ i, d i) = m*q+r) :
    ∃ s : Finset (Fin m), s.card = r ∧ r*(q+1) ≤ ∑ i ∈ s, d i := by
  classical
  let big : Finset (Fin m) := Finset.univ.filter (fun i => q+1 ≤ d i)
  by_cases hb : r ≤ big.card
  · obtain ⟨s, hsub, hc⟩ := Finset.exists_subset_card_eq hb
    refine ⟨s, hc, ?_⟩
    calc
      r*(q+1) = ∑ _i ∈ s, (q+1) := by simp [hc]
      _ ≤ ∑ i ∈ s, d i := Finset.sum_le_sum (fun i hi =>
        (Finset.mem_filter.mp (hsub hi)).2)
  · have hbr : big.card ≤ r := by omega
    obtain ⟨s, hbs, hsu, hc⟩ := Finset.exists_subsuperset_card_eq
      (Finset.subset_univ big) hbr (by simpa using hrm)
    refine ⟨s, hc, ?_⟩
    have hout : ∀ i ∈ (Finset.univ \ s), d i ≤ q := by
      intro i hi
      by_contra hn
      have hiB : i ∈ big := Finset.mem_filter.mpr ⟨Finset.mem_univ i, by omega⟩
      exact (Finset.mem_sdiff.mp hi).2 (hbs hiB)
    have houtsum : (∑ i ∈ (Finset.univ \ s), d i) ≤ (m-r)*q := by
      calc
        _ ≤ ∑ _i ∈ (Finset.univ \ s), q := Finset.sum_le_sum hout
        _ = (m-r)*q := by simp [Finset.card_sdiff_of_subset hsu, hc]
    have htotal := Finset.sum_sdiff hsu (f := d)
    rw [hsum] at htotal
    have hmr : m = (m-r)+r := by omega
    have hmq := congrArg (fun x : ℕ => x*q) hmr
    nlinarith only [houtsum, htotal, hmq]

def rowHighCount {m T : ℕ} (high : Fin T → Fin m → Bool) (e : Cell m T) : ℕ :=
  ∑ t, if high t (e t) = true then 1 else 0

def rowScalarPotential {m T : ℕ} (high : Fin T → Fin m → Bool) (z : ℝ) :
    Potential m T := fun t i => scalarPotential (high t) z t i

theorem row_scalar_mem {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (high : Fin T → Fin m → Bool) {z : ℝ} (hz : 0 < z) :
    rowScalarPotential high z ∈ unitDomain m T := by
  exact ⟨fun t i => (scalar_potential_mem hm hT (high t) hz).1 t i,
    fun t => (scalar_potential_mem hm hT (high t) hz).2 t⟩

theorem row_scalar_denominator {m T r : ℕ} (hrm : r ≤ m)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t) = r)
    (z : ℝ) (t : Fin T) :
    scalarDenominator (T := T) (high t) z = ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T := by
  have hl : lowSize (high t) = m-r := by
    have hs := low_high_sizes (high t)
    rw [hh t] at hs
    omega
  rw [scalar_denominator_counts, hl, hh t]

theorem row_scalar_product {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) {z : ℝ} (hz : 0 < z) (e : Cell m T) :
    (∏ t, rowScalarPotential high z t (e t)) =
      z^(rowHighCount high e) / (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) := by
  let D : ℝ := ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T
  have hD : 0 < D := by
    rw [show D = scalarDenominator (T := T) (high ⟨0,hT⟩) z from
      (row_scalar_denominator hrm high hh z ⟨0,hT⟩).symm]
    exact scalar_denominator_pos hm _ hz
  have hnum : (∏ t : Fin T, if high t (e t) = true then z else 1) =
      z^(rowHighCount high e) := by
    calc
      _ = ∏ t : Fin T, z^(if high t (e t) = true then (1 : ℕ) else 0) := by
        apply Finset.prod_congr rfl
        intro t _
        split_ifs <;> simp
      _ = _ := Finset.prod_pow_eq_pow_sum _ _ _
  have hroot : (D^((T : ℝ)⁻¹))^T = D := power_root hT hD.le
  unfold rowScalarPotential scalarPotential scalarRoot
  simp_rw [row_scalar_denominator hrm high hh z]
  rw [Finset.prod_div_distrib, hnum]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  exact congrArg (fun x : ℝ => z^(rowHighCount high e)/x) hroot

theorem row_scalar_test_le_norm {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hrm : r ≤ m) (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) {z : ℝ} (hz : 0 < z) :
    (∑ e, A e*z^(rowHighCount high e)) /
      (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) ≤ norm A := by
  have he : evaluate A (rowScalarPotential high z) =
      (∑ e, A e*z^(rowHighCount high e)) /
        (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) := by
    unfold evaluate
    simp_rw [row_scalar_product hm hT hrm high hh hz, ← mul_div_assoc]
    exact (Finset.sum_div ..).symm
  rw [← he]
  exact evaluate_le_norm hm hT A (row_scalar_mem hm hT high hz)

theorem row_high_moment {m T : ℕ} (hT : 0 < T) (A : RealTensor m T)
    (high : Fin T → Fin m → Bool) :
    (∑ e, A e*(rowHighCount high e : ℝ)) =
      ∑ t, ∑ i, if high t i = true then margin A t i else 0 := by
  have h := margin_power_test A (fun t i => if high t i = true then 1 else 0)
  simpa only [rowHighCount, Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero,
    ite_pow, one_pow, zero_pow (Nat.ne_of_gt hT), mul_ite, mul_one, mul_zero] using h.symm

theorem weighted_chord_lower {α : Type*} [Fintype α] (A : α → ℝ)
    (hA : ∀ e, 0 ≤ A e) (j : α → ℕ) (k : ℕ) (a b : ℝ)
    (hmass : (∑ e, A e) = a+b)
    (hmoment : (k : ℝ)*a+((k : ℝ)+1)*b ≤ ∑ e, A e*(j e : ℝ))
    {z : ℝ} (hz : 1 ≤ z) :
    a*z^k+b*z^(k+1) ≤ ∑ e, A e*z^(j e) := by
  have hs := Finset.sum_le_sum (s := (Finset.univ : Finset α))
    (fun e _ => mul_le_mul_of_nonneg_left (power_chord_lower hz k (j e)) (hA e))
  have hid : (∑ e, A e*layerChordAt z k (j e)) =
      (a+b)*z^k+((∑ e, A e*(j e : ℝ))-(k : ℝ)*(a+b))*(z^(k+1)-z^k) := by
    calc
      _ = ∑ e, (A e*z^k+(A e*(j e : ℝ)-(k : ℝ)*A e)*(z^(k+1)-z^k)) := by
        apply Finset.sum_congr rfl
        intro e _
        unfold layerChordAt
        ring
      _ = (∑ e, A e)*z^k+(∑ e, (A e*(j e : ℝ)-(k : ℝ)*A e))*(z^(k+1)-z^k) := by
        rw [Finset.sum_add_distrib, ← Finset.sum_mul, ← Finset.sum_mul]
      _ = _ := by rw [Finset.sum_sub_distrib, ← Finset.mul_sum, hmass]
  have hgap : 0 ≤ z^(k+1)-z^k := sub_nonneg.mpr (pow_le_pow_right₀ hz (by omega))
  have hm := mul_le_mul_of_nonneg_right hmoment hgap
  rw [hid] at hs
  nlinarith only [hs, hm]

/-- Every real nonnegative tensor with integral margins has the GH scalar
    lower bound. The high groups are selected independently in each mode;
    no symmetry, balance, support or connectivity is assumed. -/
theorem integral_margins_scalar_lower {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (hints : ∀ t i, ∃ d : ℕ, margin A t i = (d : ℝ))
    (hmass : mass A = ((m*q+r : ℕ) : ℝ))
    (k : ℕ) (a b : ℝ) (hab : a+b = ((m*q+r : ℕ) : ℝ))
    (hinc : (k : ℝ)*a+((k : ℝ)+1)*b = (T*r*(q+1) : ℕ))
    {z : ℝ} (hz : 1 ≤ z) :
    (a*z^k+b*z^(k+1)) / (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) ≤ norm A := by
  classical
  choose d hd using hints
  have hdsum (t : Fin T) : (∑ i, d t i) = m*q+r := by
    have hs := sum_margins A t
    simp_rw [hd] at hs
    rw [hmass] at hs
    exact_mod_cast hs
  choose s hsCard hsMass using (fun t => exists_high_subset hrm (d t) (hdsum t))
  let high : Fin T → Fin m → Bool := fun t i => decide (i ∈ s t)
  have hh : ∀ t, highSize (high t) = r := by
    intro t
    have hf : Finset.univ.filter (fun i : Fin m => high t i = true) = s t := by
      ext i
      simp [high]
    simpa only [highSize, hf] using hsCard t
  have hrow (t : Fin T) : ((r*(q+1) : ℕ) : ℝ) ≤
      ∑ i, if high t i = true then margin A t i else 0 := by
    have he : (∑ i, if high t i = true then margin A t i else 0) =
        ∑ i ∈ s t, (d t i : ℝ) := by
      simp_rw [hd]
      simp [high]
    rw [he]
    exact_mod_cast hsMass t
  have hmoment : (k : ℝ)*a+((k : ℝ)+1)*b ≤
      ∑ e, A e*(rowHighCount high e : ℝ) := by
    rw [row_high_moment hT A high, hinc]
    have hs := Finset.sum_le_sum (s := (Finset.univ : Finset (Fin T))) (fun t _ => hrow t)
    simpa only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
      Nat.cast_mul, Nat.cast_add, Nat.cast_one, mul_assoc] using hs
  have hD : 0 < ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T := by
    rw [← row_scalar_denominator hrm high hh z ⟨0,hT⟩]
    exact scalar_denominator_pos hm _ (by linarith)
  exact (div_le_div_of_nonneg_right
    (weighted_chord_lower A hA (rowHighCount high) k a b
      (hmass.trans hab.symm) hmoment hz) hD.le).trans
    (row_scalar_test_le_norm hm hT hrm A high hh (by linarith))

end DegreeSix.GeneralTensor
