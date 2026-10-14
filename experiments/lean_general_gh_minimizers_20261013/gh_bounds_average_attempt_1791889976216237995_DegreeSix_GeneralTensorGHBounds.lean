import DegreeSix.GeneralTensorGHMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- AM–GM on the actual independent-mode multilinear test, rewritten as a
sum of one-index margins. -/
theorem evaluate_le_average_margin_powers {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x : Potential m T) (hx : ∀ t i, 0 ≤ x t i) :
    (T : ℝ) * evaluate A x ≤
      ∑ t, ∑ i, margin A t i * (x t i)^T := by
  rw [margin_power_test]
  unfold evaluate
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro e _
  have h := product_le_average_powers hT (fun t => x t (e t))
    (fun t => hx t (e t))
  have hm := mul_le_mul_of_nonneg_left h (hA e)
  nlinarith only [hm]

/-- Any balanced-margin tensor whose norm is attained at a strictly positive
potential has norm strictly below the upper integer margin. -/
theorem norm_lt_q_succ_of_balanced_positive_maximizer {m T q : ℕ}
    (hT : 0 < T) (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin m → Bool) (hlow : 0 < lowSize high)
    (hmargin : ∀ t i,
      margin A t i = if high i = true then (q : ℝ) + 1 else (q : ℝ))
    (x : Potential m T) (hxunit : x ∈ unitDomain m T)
    (hxpos : ∀ t i, 0 < x t i)
    (hvalue : norm A = evaluate A x) :
    norm A < (q : ℝ) + 1 := by
  have hlowmem : ∃ i : Fin m, high i ≠ true := by
    obtain ⟨i, hi⟩ := Finset.card_pos.mp hlow
    exact ⟨i, (Finset.mem_filter.mp hi).2⟩
  obtain ⟨i₀, hi₀⟩ := hlowmem
  have hrow (t : Fin T) :
      (∑ i, margin A t i * (x t i)^T) < (q : ℝ) + 1 := by
    calc
      _ < ∑ i : Fin m, ((q : ℝ) + 1) * (x t i)^T := by
        apply Finset.sum_lt_sum
        · intro i _
          rw [hmargin t i]
          by_cases hi : high i = true
          · simp [hi]
          · simp only [hi, ite_false]
            have hp : 0 ≤ (x t i)^T := pow_nonneg (hxpos t i).le _
            nlinarith
        · refine ⟨i₀, Finset.mem_univ _, ?_⟩
          rw [hmargin t i₀]
          simp only [hi₀, ite_false]
          have hp : 0 < (x t i₀)^T := pow_pos (hxpos t i₀) _
          nlinarith
      _ = (q : ℝ) + 1 := by
        rw [← Finset.mul_sum, hxunit.2 t, mul_one]
  have hTreal : (0 : ℝ) < (T : ℝ) := by exact_mod_cast hT
  have hrows : (∑ t : Fin T, ∑ i, margin A t i * (x t i)^T) <
      (T : ℝ) * ((q : ℝ) + 1) := by
    have h := Finset.sum_lt_sum_of_nonempty
      (s := (Finset.univ : Finset (Fin T)))
      (by exact ⟨⟨0, hT⟩, Finset.mem_univ _⟩)
      (fun t _ => hrow t)
    simpa only [Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul] using h
  have hamgm := evaluate_le_average_margin_powers hT A hA x
    (fun t i => (hxpos t i).le)
  rw [← hvalue] at hamgm
  nlinarith only [hTreal, hamgm, hrows]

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
