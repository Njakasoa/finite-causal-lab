import DegreeSix.GeneralTensorScalarReference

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

end DegreeSix.GeneralTensor
