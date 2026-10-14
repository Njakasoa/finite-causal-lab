import DegreeSix.GeneralTensorGHIntegerMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- Exact finite GH masses for the two-mode, equally split matrix case. -/
theorem finite_gh_matrix_masses {r q : ℕ} (hr : 0 < r) (hq : 1 ≤ q) :
    finiteGHK (2 * r) 2 r q = 1 ∧
      finiteGHB (2 * r) 2 r q = r ∧
      finiteGHA (2 * r) 2 r q = 2 * r * q := by
  have hN : finiteGHN (2 * r) r q = r * (2 * q + 1) := by
    unfold finiteGHN
    ring
  have hH : 2 * finiteGHH r q = finiteGHN (2 * r) r q + r := by
    unfold finiteGHH finiteGHN
    ring
  have hrN : r < finiteGHN (2 * r) r q := by
    rw [hN]
    nlinarith [Nat.mul_pos hr (by omega : 0 < q)]
  have hk : finiteGHK (2 * r) 2 r q = 1 := by
    unfold finiteGHK
    apply Nat.div_eq_of_lt_le
    · omega
    · omega
  have hb : finiteGHB (2 * r) 2 r q = r := by
    unfold finiteGHB
    rw [hH]
    simp [Nat.mod_eq_of_lt hrN]
  have ha : finiteGHA (2 * r) 2 r q = 2 * r * q := by
    unfold finiteGHA
    rw [hb, hN]
    have hid : r * (2 * q + 1) = 2 * r * q + r := by ring
    rw [hid]
    omega
  exact ⟨hk, hb, ha⟩

/-- Both GH.5 divisibilities follow from the exact matrix masses, without
assuming divisibility or realizability as an input. -/
theorem finite_gh_matrix_integer_criterion {r q : ℕ}
    (hr : 0 < r) (hq : 1 ≤ q) :
    finiteGHIntegerCriterion (2 * r) 2 r q := by
  obtain ⟨hk, _, ha⟩ := finite_gh_matrix_masses hr hq
  change 2 * r ∣ finiteGHK (2 * r) 2 r q *
      finiteGHA (2 * r) 2 r q ∧
    2 * (2 * r - r) ∣
      (2 - finiteGHK (2 * r) 2 r q) *
        finiteGHA (2 * r) 2 r q
  rw [hk, ha]
  constructor
  · simpa only [one_mul] using (dvd_mul_right (2 * r) q)
  · have hsub : 2 * r - r = r := by omega
    rw [hsub]
    simpa only [Nat.reduceSub, one_mul] using (dvd_mul_right (2 * r) q)

end DegreeSix.GeneralTensor
