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

/-- At horizon two with equally many high and low states, the genuine
natural-cell minimum always equals the relaxed GH value. -/
theorem finite_gh_matrix_integer_minimum_eq {r q : ℕ}
    (hr : 0 < r) (hq : 1 ≤ q) :
    integerMinimum (2 * r) 2 q r = relaxedMinimum (2 * r) 2 q r := by
  have hm : 2 ≤ 2 * r := by omega
  have hrm : r < 2 * r := by omega
  exact (finite_gh_integer_minimum_eq_iff hm (by norm_num) hq hr hrm).2
    (finite_gh_matrix_integer_criterion hr hq)

/-- An actual natural matrix attains the common minimum and carries the
complete row-layer profile, including exact margins and support. The
existence follows from the compiled CP realization theorem. -/
theorem finite_gh_matrix_integer_minimizer_profile {r q : ℕ}
    (hr : 0 < r) (hq : 1 ≤ q) :
    ∃ A : IntegerTensor (2 * r) 2,
      A ∈ integerDomain (2 * r) 2 q r ∧
      norm (integerToReal A) = integerMinimum (2 * r) 2 q r ∧
      finiteGHRowLayerProfile (2 * r) 2 r q (integerToReal A) := by
  have hm : 2 ≤ 2 * r := by omega
  have hrm : r < 2 * r := by omega
  obtain ⟨hhigh, hlow⟩ := finite_gh_matrix_integer_criterion hr hq
  obtain ⟨A, hmem, hprofile⟩ :=
    finite_gh_integer_construct_profile hm (by norm_num) hq hr hrm
      hhigh hlow
  have hnorm : norm (integerToReal A) = relaxedMinimum (2 * r) 2 q r :=
    (finite_gh_row_layer_profile_sufficient hm (by norm_num) hq hr hrm
      (integerToReal A) hprofile).2
  exact ⟨A, hmem,
    hnorm.trans (finite_gh_matrix_integer_minimum_eq hr hq).symm,
    hprofile⟩

/-- The same natural matrix attains the relaxed value itself. -/
theorem finite_gh_matrix_integer_attainment {r q : ℕ}
    (hr : 0 < r) (hq : 1 ≤ q) :
    ∃ A : IntegerTensor (2 * r) 2,
      A ∈ integerDomain (2 * r) 2 q r ∧
      norm (integerToReal A) = relaxedMinimum (2 * r) 2 q r ∧
      finiteGHRowLayerProfile (2 * r) 2 r q (integerToReal A) := by
  obtain ⟨A, hmem, hnorm, hprofile⟩ :=
    finite_gh_matrix_integer_minimizer_profile hr hq
  exact ⟨A, hmem, hnorm.trans (finite_gh_matrix_integer_minimum_eq hr hq),
    hprofile⟩

end DegreeSix.GeneralTensor
