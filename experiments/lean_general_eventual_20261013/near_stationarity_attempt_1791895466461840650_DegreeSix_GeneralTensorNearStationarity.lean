import DegreeSix.GeneralTensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- A deliberately generous second-order bound for a positive increment of
an ordinary natural power on the unit interval. -/
private theorem power_increment_quadratic (n : ℕ) {x δ : ℝ}
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1) :
    (x + δ) ^ n ≤ x ^ n + (n : ℝ) * x ^ (n - 1) * δ +
      (4 : ℝ) ^ (n + 1) * δ ^ 2 := by
  induction n with
  | zero =>
      simp only [pow_zero, Nat.cast_zero, zero_mul, zero_add]
      positivity
  | succ n ih =>
      cases n with
      | zero =>
          simp only [pow_one, Nat.cast_one, Nat.add_sub_cancel_left, pow_zero,
            one_mul, pow_succ]
          nlinarith [sq_nonneg δ]
      | succ k =>
          have hxp0 : 0 ≤ x ^ k := pow_nonneg hx0 _
          have hxp1 : x ^ k ≤ 1 := pow_le_one₀ hx0 hx1
          have hC0 : 0 ≤ (4 : ℝ) ^ (k + 3) := by positivity
          have hC1 : 0 ≤ (4 : ℝ) ^ (k + 2) := by positivity
          have hbase : 1 ≤ (4 : ℝ) ^ (k + 2) := one_le_pow₀ (by norm_num)
          have hkC : ((k + 2 : ℕ) : ℝ) ≤ (4 : ℝ) ^ (k + 2) := by
            induction k with
            | zero => norm_num
            | succ j ihj =>
                have hp : 1 ≤ (4 : ℝ) ^ (j + 2) := one_le_pow₀ (by norm_num)
                rw [show j + 1 + 2 = (j + 2) + 1 by omega, pow_succ]
                push_cast at *
                nlinarith
          have hmul := mul_le_mul_of_nonneg_right ih (add_nonneg hx0 hδ0)
          have hδsq : 0 ≤ δ ^ 2 := sq_nonneg δ
          have hδcube : δ ^ 3 ≤ δ ^ 2 := by
            calc
              δ ^ 3 = δ ^ 2 * δ := by ring
              _ ≤ δ ^ 2 * 1 := mul_le_mul_of_nonneg_left hδ1 hδsq
              _ = δ ^ 2 := by ring
          have hrem1 : ((k + 2 : ℕ) : ℝ) * x ^ (k + 1) * δ ^ 2 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            have hx : x ^ (k + 1) ≤ 1 := pow_le_one₀ hx0 hx1
            have hh : ((k + 2 : ℕ) : ℝ) * x ^ (k + 1) ≤
                (4 : ℝ) ^ (k + 2) := by
              nlinarith [mul_le_mul_of_nonneg_left hx (by exact_mod_cast Nat.zero_le (k+2) : (0:ℝ) ≤ (k+2:ℕ))]
            exact mul_le_mul_of_nonneg_right hh hδsq
          have hrem2 : (4 : ℝ) ^ (k + 2) * x * δ ^ 2 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            nlinarith [mul_le_mul_of_nonneg_left hx1 hC1, hδsq]
          have hrem3 : (4 : ℝ) ^ (k + 2) * δ ^ 3 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 :=
            mul_le_mul_of_nonneg_left hδcube hC1
          simp only [Nat.succ_eq_add_one, Nat.add_sub_cancel_left] at *
          rw [pow_succ]
          nlinarith [hrem1, hrem2, hrem3]

end DegreeSix.GeneralTensor
