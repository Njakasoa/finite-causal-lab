import DegreeSix.GeneralTensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

private theorem nat_le_four_pow (n : ℕ) : (n : ℝ) ≤ (4 : ℝ) ^ n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
      have hp : 1 ≤ (4 : ℝ) ^ n := one_le_pow₀ (by norm_num)
      rw [pow_succ]
      push_cast
      nlinarith

/-- A deliberately generous second-order bound for a positive increment of
an ordinary natural power on the unit interval. -/
private theorem power_increment_quadratic (n : ℕ) {x δ : ℝ}
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1) (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1) :
    (x + δ) ^ n ≤ x ^ n + (n : ℝ) * x ^ (n - 1) * δ +
      (4 : ℝ) ^ (n + 1) * δ ^ 2 := by
  induction n with
  | zero =>
      simp only [pow_zero, Nat.cast_zero, zero_mul, zero_add]
      nlinarith [sq_nonneg δ]
  | succ n ih =>
      cases n with
      | zero =>
          norm_num
          nlinarith [sq_nonneg δ]
      | succ k =>
          have hxp0 : 0 ≤ x ^ k := pow_nonneg hx0 _
          have hxp1 : x ^ k ≤ 1 := pow_le_one₀ hx0 hx1
          have hC1 : 0 ≤ (4 : ℝ) ^ (k + 2) := by positivity
          have hkC : ((k + 2 : ℕ) : ℝ) ≤ (4 : ℝ) ^ (k + 2) := by
            exact nat_le_four_pow (k + 2)
          have ih' : (x + δ) ^ (k + 1) ≤
              x ^ (k + 1) + ((k + 1 : ℕ) : ℝ) * x ^ k * δ +
                (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            simpa only [show k + 1 - 1 = k by omega,
              show k + 1 + 1 = k + 2 by omega] using ih
          have hmul := mul_le_mul_of_nonneg_right ih' (add_nonneg hx0 hδ0)
          have hδsq : 0 ≤ δ ^ 2 := sq_nonneg δ
          have hδcube : δ ^ 3 ≤ δ ^ 2 := by
            calc
              δ ^ 3 = δ ^ 2 * δ := by ring
              _ ≤ δ ^ 2 * 1 := mul_le_mul_of_nonneg_left hδ1 hδsq
              _ = δ ^ 2 := by ring
          have hrem1 : ((k + 1 : ℕ) : ℝ) * x ^ k * δ ^ 2 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            have hh : ((k + 1 : ℕ) : ℝ) * x ^ k ≤
                (4 : ℝ) ^ (k + 2) := by
              have hknonneg : (0 : ℝ) ≤ (k + 1 : ℕ) := by positivity
              have hkn : ((k + 1 : ℕ) : ℝ) ≤ ((k + 2 : ℕ) : ℝ) := by
                exact_mod_cast Nat.le_succ (k + 1)
              nlinarith [mul_le_mul_of_nonneg_left hxp1 hknonneg, hkC]
            exact mul_le_mul_of_nonneg_right hh hδsq
          have hrem2 : (4 : ℝ) ^ (k + 2) * x * δ ^ 2 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            nlinarith [mul_le_mul_of_nonneg_left hx1 hC1, hδsq]
          have hrem3 : (4 : ℝ) ^ (k + 2) * δ ^ 3 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 :=
            mul_le_mul_of_nonneg_left hδcube hC1
          change (x + δ) ^ (k + 2) ≤
            x ^ (k + 2) + ((k + 2 : ℕ) : ℝ) * x ^ (k + 1) * δ +
              (4 : ℝ) ^ (k + 3) * δ ^ 2
          calc
            (x + δ) ^ (k + 2) = (x + δ) ^ (k + 1) * (x + δ) := by
              rw [show k + 2 = (k + 1) + 1 by omega, pow_succ]
            _ ≤ (x ^ (k + 1) + ((k + 1 : ℕ) : ℝ) * x ^ k * δ +
                  (4 : ℝ) ^ (k + 2) * δ ^ 2) * (x + δ) := hmul
            _ ≤ x ^ (k + 2) + ((k + 2 : ℕ) : ℝ) * x ^ (k + 1) * δ +
                  (4 : ℝ) ^ (k + 3) * δ ^ 2 := by
              have hxpow : x ^ (k + 2) = x ^ (k + 1) * x := by
                rw [show k + 2 = (k + 1) + 1 by omega, pow_succ]
              have hxpow' : x ^ (k + 1) = x ^ k * x := by rw [pow_succ]
              have hCpow : (4 : ℝ) ^ (k + 3) =
                  (4 : ℝ) ^ (k + 2) * 4 := by
                rw [show k + 3 = (k + 2) + 1 by omega, pow_succ]
              have hcast : ((k + 2 : ℕ) : ℝ) = ((k + 1 : ℕ) : ℝ) + 1 := by
                norm_cast
              rw [hxpow, hxpow', hCpow]
              calc
                (x ^ k * x + ((k + 1 : ℕ) : ℝ) * x ^ k * δ +
                    (4 : ℝ) ^ (k + 2) * δ ^ 2) * (x + δ) =
                    x ^ k * x * x + ((k + 2 : ℕ) : ℝ) * x ^ k * x * δ +
                      ((k + 1 : ℕ) : ℝ) * x ^ k * δ ^ 2 +
                      (4 : ℝ) ^ (k + 2) * x * δ ^ 2 +
                      (4 : ℝ) ^ (k + 2) * δ ^ 3 := by rw [hcast]; ring
                _ ≤ x ^ k * x * x + ((k + 2 : ℕ) : ℝ) * x ^ k * x * δ +
                      (4 : ℝ) ^ (k + 2) * 4 * δ ^ 2 := by
                  nlinarith [hrem1, hrem2, hrem3, mul_nonneg hC1 hδsq]
                _ = x ^ k * x * x + ((k + 2 : ℕ) : ℝ) * (x ^ k * x) * δ +
                      (4 : ℝ) ^ (k + 2) * 4 * δ ^ 2 := by ring

/-- Uniform second-order control of the true one-mode normalization. The
coordinate may be small; positivity is used only to keep the varied mode
inside the admissible unit domain. -/
theorem variation_root_quadratic {m T : ℕ} (hT : 0 < T)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) (hxi : 0 < x t i)
    {δ : ℝ} (hδ0 : 0 ≤ δ) (hδ1 : δ ≤ 1) :
    variationRoot x t i δ ≤
      1 + (x t i) ^ (T - 1) * δ + (4 : ℝ) ^ (T + 1) * δ ^ 2 := by
  let α : ℝ := (x t i) ^ (T - 1)
  let C : ℝ := (4 : ℝ) ^ (T + 1)
  have hxb := unit_coordinate_bounds hT hx t i
  have hpow := power_increment_quadratic T hxb.1 hxb.2 hδ0 hδ1
  have hmass : variationMass x t i δ ≤
      1 + (T : ℝ) * α * δ + C * δ ^ 2 := by
    dsimp [variationMass, α, C]
    linarith [hpow]
  have hα : 0 ≤ α := pow_nonneg hxb.1 _
  have hC : 0 ≤ C := by positivity
  let v : ℝ := α * δ + C * δ ^ 2
  have hv : 0 ≤ v := by dsimp [v]; positivity
  have hTv : 1 + (T : ℝ) * α * δ + C * δ ^ 2 ≤ 1 + (T : ℝ) * v := by
    have hTreal : 1 ≤ (T : ℝ) := by exact_mod_cast hT
    dsimp [v]
    nlinarith [mul_nonneg (sub_nonneg.mpr hTreal) (mul_nonneg hC (sq_nonneg δ))]
  have hber : 1 + (T : ℝ) * v ≤ (1 + v) ^ T :=
    one_add_mul_le_pow (by linarith : -2 ≤ v) T
  have hδpos : 0 < x t i + δ := by linarith
  have hrootpos := variation_root_pos hT x hx t i hδpos
  have hp : (variationRoot x t i δ) ^ T ≤ (1 + v) ^ T := by
    rw [variation_root_pow hT x hx t i hδpos]
    exact hmass.trans (hTv.trans hber)
  have hle : variationRoot x t i δ ≤ 1 + v :=
    (pow_le_pow_iff_left₀ hrootpos.le (by linarith : 0 ≤ 1 + v)
      (Nat.ne_of_gt hT)).mp hp
  dsimp [v, α, C] at hle
  linarith

end DegreeSix.GeneralTensor
