import Mathlib.Order.Filter.AtTopBot.Archimedean
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Arithmetic
open Filter

/-- A bounded affine observable along any diverging natural sequence has
    zero slope. No arithmetic progression or eventual monotonicity is needed. -/
theorem bounded_affine_slope_zero (a b C : ℝ) (q : ℕ → ℕ)
    (hq : Tendsto q atTop atTop)
    (hbound : ∀ᶠ n in atTop, |a * (q n : ℝ) + b| ≤ C) : a = 0 := by
  by_contra ha
  have hapos : 0 < |a| := abs_pos.mpr ha
  obtain ⟨N, hN⟩ := exists_nat_gt ((C + |b|) / |a|)
  obtain ⟨n, hn, hqn⟩ := (hbound.and (hq.eventually (eventually_ge_atTop N))).exists
  have hlarge : C + |b| < |a| * (N : ℝ) := by
    have h := (div_lt_iff₀ hapos).mp hN
    simpa only [mul_comm] using h
  have hqnR : (N : ℝ) ≤ (q n : ℝ) := by exact_mod_cast hqn
  have hsmall : |a| * (q n : ℝ) ≤ C + |b| := by
    have h := abs_sub_le (a * (q n : ℝ) + b) 0 b
    simp only [sub_zero, zero_sub, abs_neg] at h
    have he : (a * (q n : ℝ) + b) - b = a * (q n : ℝ) := by ring
    rw [he, abs_mul,
      show |(q n : ℝ)| = (q n : ℝ) from abs_of_nonneg (Nat.cast_nonneg (q n))] at h
    linarith
  have hm := mul_le_mul_of_nonneg_left hqnR hapos.le
  linarith

/-- An affine cell which vanishes along an unbounded subsequence is
    identically zero, including its fixed intercept. -/
theorem affine_zero_rigid (a b : ℝ) (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hz : ∀ᶠ n in atTop, a * (q n : ℝ) + b = 0) : a = 0 ∧ b = 0 := by
  have ha := bounded_affine_slope_zero a b 0 q hq (hz.mono (fun n hn => by rw [hn]; norm_num))
  obtain ⟨n, hn⟩ := hz.exists
  rw [ha, zero_mul, zero_add] at hn
  exact ⟨ha, hn⟩

/-- If an original vertex has degree q or q+1 along an unbounded
    subsequence, its affine slope and its orientation are fixed exactly. -/
theorem affine_unit_window_rigid (a b : ℝ) (q : ℕ → ℕ)
    (hq : Tendsto q atTop atTop)
    (hwindow : ∀ᶠ n in atTop,
      a * (q n : ℝ) + b = (q n : ℝ) ∨
        a * (q n : ℝ) + b = (q n : ℝ) + 1) :
    a = 1 ∧ (b = 0 ∨ b = 1) := by
  have hb : ∀ᶠ n in atTop, |(a - 1) * (q n : ℝ) + b| ≤ 1 := by
    filter_upwards [hwindow] with n hn
    rcases hn with hn | hn
    · have he : (a - 1) * (q n : ℝ) + b = 0 := by linarith
      rw [he]; norm_num
    · have he : (a - 1) * (q n : ℝ) + b = 1 := by linarith
      rw [he]; norm_num
  have ha0 := bounded_affine_slope_zero (a - 1) b 1 q hq hb
  have ha : a = 1 := by linarith
  obtain ⟨n, hn⟩ := hwindow.exists
  refine ⟨ha, ?_⟩
  rcases hn with hn | hn
  · left; rw [ha, one_mul] at hn; linarith
  · right; rw [ha, one_mul] at hn; linarith

/-- Eventual nonnegative affine cells have nonnegative limiting slopes.
    This supplies genuine nonnegative rational ray couplings. -/
theorem affine_nonnegative_slope (a b : ℝ) (q : ℕ → ℕ)
    (hq : Tendsto q atTop atTop)
    (hnonneg : ∀ᶠ n in atTop, 0 ≤ a * (q n : ℝ) + b) : 0 ≤ a := by
  by_contra ha
  have haneg : a < 0 := lt_of_not_ge ha
  have hapos : 0 < -a := neg_pos.mpr haneg
  obtain ⟨N, hN⟩ := exists_nat_gt (b / (-a))
  obtain ⟨n, hn, hqn⟩ := (hnonneg.and (hq.eventually (eventually_ge_atTop N))).exists
  have hlarge : b < (N : ℝ) * (-a) := (div_lt_iff₀ hapos).mp hN
  have hqnR : (N : ℝ) ≤ (q n : ℝ) := by exact_mod_cast hqn
  have hm := mul_le_mul_of_nonpos_left hqnR haneg.le
  linarith

end DegreeSix.Arithmetic
