import DegreeSix.GeneralTensorScalarRootLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- Exact quadratic Taylor remainder of an integer power at one. -/
def scalarCubicRemainder (n : ℕ) (d : ℝ) : ℝ :=
  (1 + d) ^ n - 1 - (n : ℝ) * d -
    ((n : ℝ) * ((n : ℝ) - 1) / 2) * d ^ 2

/-- The recurrence is an identity, with no sign restriction on `d`. -/
theorem scalar_cubic_remainder_succ (n : ℕ) (d : ℝ) :
    scalarCubicRemainder (n + 1) d =
      (1 + d) * scalarCubicRemainder n d +
        ((n : ℝ) * ((n : ℝ) - 1) / 2) * d ^ 3 := by
  unfold scalarCubicRemainder
  rw [pow_succ, Nat.cast_succ]
  ring

/-- A deliberately coarse two-sided cubic bound for `|d| ≤ 1`. -/
theorem scalar_cubic_remainder_bound (n : ℕ) (d : ℝ)
    (hd : |d| ≤ 1) :
    |scalarCubicRemainder n d| ≤
      (n : ℝ) ^ 3 * (2 : ℝ) ^ n * |d| ^ 3 := by
  induction n with
  | zero => simp [scalarCubicRemainder]
  | succ n ih =>
    have hn : 0 ≤ (n : ℝ) := Nat.cast_nonneg _
    have hp : 1 ≤ (2 : ℝ) ^ n := one_le_pow₀ (by norm_num)
    have hdf : |1 + d| ≤ 2 := by
      have hdl := neg_le_of_abs_le hd
      have hdr := le_of_abs_le hd
      rw [abs_le]
      constructor <;> linarith
    have hc : |(n : ℝ) * ((n : ℝ) - 1) / 2| ≤ (n : ℝ) ^ 2 := by
      by_cases hn0 : n = 0
      · simp [hn0]
      · have hn1 : (1 : ℝ) ≤ (n : ℝ) := by exact_mod_cast (Nat.one_le_iff_ne_zero.mpr hn0)
        rw [abs_of_nonneg (by positivity)]
        nlinarith
    have hstep :
        |scalarCubicRemainder (n + 1) d| ≤
          (2 * ((n : ℝ) ^ 3 * (2 : ℝ) ^ n) + (n : ℝ) ^ 2) * |d| ^ 3 := by
      rw [scalar_cubic_remainder_succ]
      calc
        _ ≤ |1 + d| * |scalarCubicRemainder n d| +
              |(n : ℝ) * ((n : ℝ) - 1) / 2| * |d| ^ 3 := by
                calc
                  _ ≤ |(1 + d) * scalarCubicRemainder n d| +
                      |((n : ℝ) * ((n : ℝ) - 1) / 2) * d ^ 3| :=
                        abs_add_le _ _
                  _ = _ := by rw [abs_mul, abs_mul, abs_mul, abs_pow]
        _ ≤ 2 * ((n : ℝ) ^ 3 * (2 : ℝ) ^ n) * |d| ^ 3 +
              (n : ℝ) ^ 2 * |d| ^ 3 := by
                have h1 := mul_le_mul hdf ih (abs_nonneg _) (by positivity : 0 ≤ (2 : ℝ))
                have h2 := mul_le_mul_of_nonneg_right hc (by positivity : 0 ≤ |d| ^ 3)
                nlinarith [h1, h2]
        _ = _ := by ring
    rw [Nat.cast_succ, pow_succ]
    have hcoeff : 2 * ((n : ℝ) ^ 3 * (2 : ℝ) ^ n) + (n : ℝ) ^ 2 ≤
        ((n : ℝ) + 1) ^ 3 * ((2 : ℝ) ^ n * 2) := by
      have haux : 0 ≤ (n : ℝ) ^ 2 * ((2 : ℝ) ^ n - 1) := by positivity
      nlinarith [haux, mul_nonneg hn (le_trans (by norm_num : (0 : ℝ) ≤ 1) hp)]
    exact hstep.trans (mul_le_mul_of_nonneg_right hcoeff (by positivity))

end DegreeSix.GeneralTensor
