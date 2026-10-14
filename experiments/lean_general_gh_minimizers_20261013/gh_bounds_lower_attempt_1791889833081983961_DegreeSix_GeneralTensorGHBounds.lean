import DegreeSix.GeneralTensorGHMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The exact all-`q` relaxed GH minimum is strictly above the lower integer
margin. The value at scalar amplitude one already gives the strict gap. -/
theorem finite_gh_relaxed_minimum_gt_q {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    (q : ℝ) < relaxedMinimum m T q r := by
  obtain ⟨z, A, _, _, heq, _, _, hnorm, hmax⟩ :=
    finite_gh_relaxed_minimum hm hT hq hr hrm
  have hm0 : 0 < m := by omega
  have hq0 : 0 < q := by omega
  have hsum := finite_gh_mass_sum (T := T) (r := r) hm0 hq0
  have hlr : m - r + r = m := Nat.sub_add_cancel hrm.le
  have hcast : finiteGHScalar m T r q 1 =
      ((m * q + r : ℕ) : ℝ) / (m : ℝ) := by
    simp only [finiteGHScalar, one_pow, mul_one]
    rw [← Nat.cast_add, hsum, finiteGHN, ← Nat.cast_add, hlr]
  have hpos : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm0
  have hfrac : (q : ℝ) < ((m * q + r : ℕ) : ℝ) / (m : ℝ) := by
    apply (lt_div_iff₀ hpos).2
    have hrpos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast hr
    push_cast
    nlinarith
  calc
    (q : ℝ) < finiteGHScalar m T r q 1 := by rw [hcast]; exact hfrac
    _ ≤ norm A := hmax 1 (by norm_num)
    _ = relaxedMinimum m T q r := heq.symm

end DegreeSix.GeneralTensor
