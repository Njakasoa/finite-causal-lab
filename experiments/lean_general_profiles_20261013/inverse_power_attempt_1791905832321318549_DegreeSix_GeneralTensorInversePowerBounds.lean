import DegreeSix.GeneralTensorEventualUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- Bernoulli's finite-power estimate on the closed unit interval. -/
theorem one_sub_nat_power_bound (T : ℕ) {x : ℝ}
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1) :
    0 ≤ 1 - x ^ T ∧ 1 - x ^ T ≤ (T : ℝ) * (1 - x) := by
  have hp : x ^ T ≤ 1 := pow_le_one₀ hx0 hx1
  refine ⟨by linarith, ?_⟩
  induction T with
  | zero => simp
  | succ T ih =>
    have hpow : x ^ T ≤ 1 := pow_le_one₀ hx0 hx1
    have hm := mul_nonneg (sub_nonneg.mpr hpow) (sub_nonneg.mpr hx1)
    rw [pow_succ, Nat.cast_succ]
    nlinarith

/-- Exact comparison for tensor inverse powers.  No operational model or
attainment of probabilities is part of these algebraic hypotheses. -/
theorem inverse_power_deficit_bounds (T : ℕ) {q λ M C : ℝ}
    (hq : 0 < q) (hqλ : q ≤ λ) (hλM : λ ≤ M)
    (hC : 0 ≤ C) (hgap : M - λ ≤ C / q ^ 3) :
    (0 ≤ 1 - (λ / M) ^ T ∧
      1 - (λ / M) ^ T ≤ (T : ℝ) * C / q ^ 4) ∧
    (0 ≤ 1 / λ ^ T - 1 / M ^ T ∧
      1 / λ ^ T - 1 / M ^ T ≤ (T : ℝ) * C / q ^ (T + 4)) := by
  have hλ : 0 < λ := lt_of_lt_of_le hq hqλ
  have hM : 0 < M := lt_of_lt_of_le hλ hλM
  have hqM : q ≤ M := hqλ.trans hλM
  have hx0 : 0 ≤ λ / M := div_nonneg hλ.le hM.le
  have hx1 : λ / M ≤ 1 := (div_le_one hM).2 hλM
  have hpow := one_sub_nat_power_bound T hx0 hx1
  have hdiff : 0 ≤ M - λ := sub_nonneg.mpr hλM
  have hdiv : (M - λ) / M ≤ (C / q ^ 3) / q := by
    exact div_le_div₀ hdiff hgap hq hqM
  have hbase : 1 - λ / M ≤ C / q ^ 4 := by
    have heq : 1 - λ / M = (M - λ) / M := by field_simp; ring
    rw [heq]
    convert hdiv using 1 <;> field_simp <;> ring
  have hrelative : 1 - (λ / M) ^ T ≤ (T : ℝ) * C / q ^ 4 := by
    have hh := mul_le_mul_of_nonneg_left hbase (Nat.cast_nonneg T : (0 : ℝ) ≤ T)
    exact hpow.2.trans (by simpa only [mul_div_assoc] using hh)
  have hλpow : 0 < λ ^ T := pow_pos hλ T
  have hqpow : 0 < q ^ T := pow_pos hq T
  have hpowle : q ^ T ≤ λ ^ T := by gcongr
  have hinv : 1 / λ ^ T ≤ 1 / q ^ T := one_div_le_one_div_of_le hqpow hpowle
  have hid : 1 / λ ^ T - 1 / M ^ T =
      (1 / λ ^ T) * (1 - (λ / M) ^ T) := by
    rw [div_pow]
    field_simp
    <;> ring
  refine ⟨⟨hpow.1, hrelative⟩, ?_, ?_⟩
  · rw [hid]
    exact mul_nonneg (one_div_nonneg.mpr hλpow.le) hpow.1
  · rw [hid]
    calc
      _ ≤ (1 / q ^ T) * ((T : ℝ) * C / q ^ 4) :=
        mul_le_mul hinv hrelative hpow.1 (one_div_nonneg.mpr hqpow.le)
      _ = (T : ℝ) * C / q ^ (T + 4) := by
        rw [pow_add]
        field_simp

/-- A tensorial consequence of the proved integer upper bound, uniform
over all sufficiently large q for the fixed format.  Identifying these
inverse powers with robust causal success needs the general causal bridge. -/
theorem finite_gh_eventual_tensor_inverse_power_deficits {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ K : ℝ, 0 ≤ K ∧ ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      (0 ≤ 1 - (relaxedMinimum m T q r / integerMinimum m T q r) ^ T ∧
        1 - (relaxedMinimum m T q r / integerMinimum m T q r) ^ T ≤
          K / (q : ℝ) ^ 4) ∧
      (0 ≤ 1 / (relaxedMinimum m T q r) ^ T -
          1 / (integerMinimum m T q r) ^ T ∧
        1 / (relaxedMinimum m T q r) ^ T -
          1 / (integerMinimum m T q r) ^ T ≤ K / (q : ℝ) ^ (T + 4)) := by
  obtain ⟨C, hC, Q, hQ, hupper⟩ := finite_gh_eventual_integer_upper hm hT hr hrm
  refine ⟨(T : ℝ) * C, by positivity, Q, hQ, ?_⟩
  intro q hq
  have hq1 : 1 ≤ q := hQ.trans hq
  have hqpos : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hλ : (q : ℝ) ≤ relaxedMinimum m T q r :=
    (finite_gh_relaxed_minimum_gt_q hm hT hq1 hr hrm).le
  have hmin : relaxedMinimum m T q r ≤ integerMinimum m T q r := by
    have h := integer_gap_nonnegative (m := m) (T := T) (q := q) (r := r)
      (by omega) (by omega)
    linarith
  exact inverse_power_deficit_bounds T hqpos hλ hmin hC (hupper q hq)

end DegreeSix.GeneralTensor
