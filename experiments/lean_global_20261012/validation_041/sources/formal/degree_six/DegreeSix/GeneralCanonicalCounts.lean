import DegreeSix.GeneralBlockQuotient

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Canonical
open scoped BigOperators

/-- Canonical marked high count. The first remainder-many modes receive the
upper integer count, including the case of a zero remainder. -/
def highMark (T J : ℕ) (t : Fin T) : ℕ :=
  J / T + if t.val < J % T then 1 else 0

theorem high_mark_eq_quotient (T J : ℕ) :
    highMark T J = BlockQuotient.quotientDegree T J := rfl

theorem high_mark_levels (T J : ℕ) (t : Fin T) :
    J / T ≤ highMark T J t ∧ highMark T J t ≤ J / T + 1 :=
  BlockQuotient.quotient_degree_levels T J t

theorem high_mark_balanced (T J : ℕ) (s t : Fin T) :
    highMark T J s ≤ highMark T J t + 1 :=
  BlockQuotient.quotient_degree_balanced T J s t

theorem high_mark_sum {T : ℕ} (hT : 0 < T) (J : ℕ) :
    (∑ t : Fin T, highMark T J t) = J :=
  BlockQuotient.quotient_degree_sum T J (fun h => by omega)

theorem high_mark_upper_group_card {T : ℕ} (hT : 0 < T) (J : ℕ) :
    ((Finset.univ : Finset (Fin T)).filter
      (fun t => highMark T J t = J / T + 1)).card = J % T :=
  BlockQuotient.quotient_upper_count T J (fun h => by omega)

theorem high_mark_zero (T : ℕ) (t : Fin T) : highMark T 0 t = 0 := by
  simp [highMark]

theorem high_mark_of_divisible {T : ℕ} (hT : 0 < T) (K : ℕ) (t : Fin T) :
    highMark T (T * K) t = K := by
  simp [highMark, Nat.mul_div_cancel_left K hT]

/-- The high count never exceeds an integer upper bound for its average.
A nonzero remainder forces the stronger ceiling inequality. -/
theorem high_mark_le_of_total_le {T J K : ℕ} (hT : 0 < T)
    (hJK : J ≤ T * K) (t : Fin T) : highMark T J t ≤ K := by
  have hm := Nat.div_add_mod J T
  have hbase : J / T ≤ K := by
    by_contra hn
    have hb : K + 1 ≤ J / T := by omega
    have hp := (Nat.mul_le_mul_left T hb).trans (Nat.mul_div_le J T)
    have hp' : T * K + T ≤ J := by simpa only [Nat.mul_add, Nat.mul_one] using hp
    omega
  unfold highMark
  split_ifs with ht
  · have hrem : 0 < J % T := by omega
    by_contra hn
    have hb : K ≤ J / T := by omega
    have hp := Nat.mul_le_mul_left T hb
    nlinarith
  · exact hbase

theorem high_mark_le_of_total_lt {T J r : ℕ} (hT : 0 < T)
    (hJ : J < T * r) (t : Fin T) : highMark T J t ≤ r := by
  have hbase : J / T < r := (Nat.div_lt_iff_lt_mul hT).mpr
    (by simpa only [Nat.mul_comm] using hJ)
  have hj := high_mark_levels T J t
  omega

/-- The low-side bound follows from a strict upper bound on its real
average; no bound on the marked count itself is assumed. -/
theorem low_mark_le_of_total_lt {T J K l : ℕ} (hT : 0 < T)
    (hK : T * K < T * l + J) (t : Fin T) : K - highMark T J t ≤ l := by
  have hm := Nat.div_add_mod J T
  have hr := Nat.mod_lt J hT
  have hbase : K ≤ l + J / T := by
    by_contra hn
    have hb : l + J / T + 1 ≤ K := by omega
    have hp := Nat.mul_le_mul_left T hb
    nlinarith
  have hj := high_mark_levels T J t
  omega

/-- A wholly integral interface to the canonical count bounds. The zero
side cases are separate alternatives because their strict inequalities
would be false. -/
theorem natural_count_bounds {T l r K J : ℕ} (hT : 0 < T)
    (hJupper : (r = 0 ∧ J = 0) ∨ J < T * r)
    (hJK : J ≤ T * K)
    (hKupper : (l = 0 ∧ J = T * K) ∨ T * K < T * l + J)
    (t : Fin T) :
    highMark T J t ≤ r ∧ highMark T J t ≤ K ∧ K - highMark T J t ≤ l := by
  have hjr : highMark T J t ≤ r := by
    rcases hJupper with ⟨hr, hJ⟩ | hJ
    · simp [hr, hJ, high_mark_zero]
    · exact high_mark_le_of_total_lt hT hJ t
  refine ⟨hjr, high_mark_le_of_total_le hT hJK t, ?_⟩
  rcases hKupper with ⟨hl, hJ⟩ | hK
  · simp [hl, hJ, high_mark_of_divisible hT K t]
  · exact low_mark_le_of_total_lt hT hK t

/-- Fractional relaxed degrees imply the required integral constraints.
Neither the high nor low count bounds are hypotheses. -/
theorem fractional_integral_constraints {T l r K J : ℕ}
    {fL fH : ℝ} (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1)
    (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    ((r = 0 ∧ J = 0) ∨ J < T * r) ∧ J ≤ T * K ∧
      ((l = 0 ∧ J = T * K) ∨ T * K < T * l + J) := by
  have hT' : 0 < (T : ℝ) := by exact_mod_cast hT
  have hJupper : (r = 0 ∧ J = 0) ∨ J < T * r := by
    by_cases hr : r = 0
    · left
      refine ⟨hr, ?_⟩
      have hz : (J : ℝ) = 0 := by simpa only [hr, Nat.cast_zero, mul_zero, zero_mul] using hJ
      exact_mod_cast hz
    · right
      have hr' : 0 < (r : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hr
      have h := mul_lt_mul_of_pos_left hfH.2 (mul_pos hT' hr')
      have h' : (J : ℝ) < ((T * r : ℕ) : ℝ) := by
        push_cast
        nlinarith [hJ]
      exact_mod_cast h'
  have hJK : J ≤ T * K := by
    have hnon : 0 ≤ (l : ℝ) * fL := mul_nonneg (Nat.cast_nonneg l) hfL.1
    have hbase : (r : ℝ) * fH ≤ (K : ℝ) := by linarith
    have h := mul_le_mul_of_nonneg_left hbase (le_of_lt hT')
    have h' : (J : ℝ) ≤ ((T * K : ℕ) : ℝ) := by
      push_cast
      nlinarith [hJ]
    exact_mod_cast h'
  refine ⟨hJupper, hJK, ?_⟩
  by_cases hl : l = 0
  · left
    refine ⟨hl, ?_⟩
    have hbase : (K : ℝ) = (r : ℝ) * fH := by simpa [hl] using hK
    have h' : (J : ℝ) = ((T * K : ℕ) : ℝ) := by
      push_cast
      rw [hbase, hJ]
      ring
    exact_mod_cast h'
  · right
    have hl' : 0 < (l : ℝ) := by exact_mod_cast Nat.pos_of_ne_zero hl
    have hlfrac := mul_lt_mul_of_pos_left hfL.2 hl'
    have hbase : (K : ℝ) < (l : ℝ) + (r : ℝ) * fH := by linarith
    have h := mul_lt_mul_of_pos_left hbase hT'
    have h' : ((T * K : ℕ) : ℝ) < ((T * l + J : ℕ) : ℝ) := by
      push_cast
      nlinarith [hJ]
    exact_mod_cast h'

/-- Both marked populations are valid from the relaxed fractional parts,
for every horizon and for empty high or low sides. -/
theorem fractional_count_bounds {T l r K J : ℕ}
    {fL fH : ℝ} (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1)
    (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) (t : Fin T) :
    highMark T J t ≤ r ∧ highMark T J t ≤ K ∧ K - highMark T J t ≤ l := by
  obtain ⟨hJupper, hJK, hKupper⟩ :=
    fractional_integral_constraints hT hfL hfH hK hJ
  exact natural_count_bounds hT hJupper hJK hKupper t

/-- Four canonical category populations: unmarked/marked low, then
unmarked/marked high. Each entry is a natural number. -/
def categoryCount (T l r K J : ℕ) (t : Fin T) : Fin 4 → ℕ :=
  ![l - (K - highMark T J t), K - highMark T J t,
    r - highMark T J t, highMark T J t]

theorem category_side_totals {T l r K J : ℕ} (t : Fin T)
    (hr : highMark T J t ≤ r) (hl : K - highMark T J t ≤ l) :
    categoryCount T l r K J t 0 + categoryCount T l r K J t 1 = l ∧
      categoryCount T l r K J t 2 + categoryCount T l r K J t 3 = r := by
  dsimp only [categoryCount, Matrix.cons_val]
  omega

theorem category_row_total {T l r K J : ℕ} (t : Fin T)
    (hr : highMark T J t ≤ r) (hl : K - highMark T J t ≤ l) :
    (∑ c : Fin 4, categoryCount T l r K J t c) = l + r := by
  have h := category_side_totals t hr hl
  rw [Fin.sum_univ_four]
  omega

theorem fractional_category_totals {T l r K J : ℕ}
    {fL fH : ℝ} (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1)
    (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) (t : Fin T) :
    (categoryCount T l r K J t 0 + categoryCount T l r K J t 1 = l) ∧
      (categoryCount T l r K J t 2 + categoryCount T l r K J t 3 = r) ∧
      (∑ c : Fin 4, categoryCount T l r K J t c) = l + r := by
  have hb := fractional_count_bounds hT hfL hfH hK hJ t
  exact ⟨(category_side_totals t hb.1 hb.2.2).1,
    (category_side_totals t hb.1 hb.2.2).2, category_row_total t hb.1 hb.2.2⟩

/-- Vanishing high fractional part gives no high marks, even if r > 0. -/
theorem high_fraction_zero {T r J : ℕ} {fH : ℝ} (hfH : fH = 0)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    J = 0 ∧ ∀ t : Fin T, highMark T J t = 0 := by
  have hz : (J : ℝ) = 0 := by simp only [hfH, mul_zero] at hJ; exact hJ
  have hJ' : J = 0 := by exact_mod_cast hz
  exact ⟨hJ', fun t => by rw [hJ']; exact high_mark_zero T t⟩

/-- Vanishing low fractional part makes every mode have exactly K high
marks, and no low marks. The upper mode group is empty. -/
theorem low_fraction_zero {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : fL = 0)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    J = T * K ∧ J % T = 0 ∧
      ∀ t : Fin T, highMark T J t = K ∧ K - highMark T J t = 0 := by
  have hbase : (K : ℝ) = (r : ℝ) * fH := by simpa [hfL] using hK
  have h' : (J : ℝ) = ((T * K : ℕ) : ℝ) := by
    push_cast
    rw [hbase, hJ]
    ring
  have hJ' : J = T * K := by exact_mod_cast h'
  refine ⟨hJ', by simp [hJ'], ?_⟩
  intro t
  rw [hJ', high_mark_of_divisible hT K t]
  simp

/-- There are exactly J%T upper modes and T-J%T lower modes. -/
theorem high_mark_group_counts {T : ℕ} (hT : 0 < T) (J : ℕ) :
    ((Finset.univ : Finset (Fin T)).filter
      (fun t => highMark T J t = J / T + 1)).card = J % T ∧
      ((Finset.univ : Finset (Fin T)).filter
        (fun t => highMark T J t = J / T)).card = T - J % T := by
  have h := BlockQuotient.balanced_clone_level_counts
    (Finset.univ : Finset (Fin T)) (highMark T J) 1 T J (by omega)
    (fun i _ j _ => high_mark_balanced T J i j)
    (by simp) (by simpa using high_mark_sum hT J)
  simpa only [one_mul] using h

/-- A divisible high total has no artificial second mode group. -/
theorem upper_group_empty {T : ℕ} (hT : 0 < T) (J : ℕ) (hmod : J % T = 0) :
    (Finset.univ : Finset (Fin T)).filter
      (fun t => highMark T J t = J / T + 1) = ∅ := by
  apply Finset.card_eq_zero.mp
  rw [high_mark_upper_group_card hT J, hmod]

/-- If the high side is empty, both high categories are empty. The
fractional high part need not be zero: it multiplies a zero cardinality. -/
theorem empty_high_side {T l r K J : ℕ} {fH : ℝ} (hr : r = 0)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    J = 0 ∧ ∀ t : Fin T, highMark T J t = 0 ∧
      categoryCount T l r K J t 2 = 0 ∧ categoryCount T l r K J t 3 = 0 := by
  have hz : (J : ℝ) = 0 := by simp only [hr, Nat.cast_zero, mul_zero, zero_mul] at hJ; exact hJ
  have hJ' : J = 0 := by exact_mod_cast hz
  refine ⟨hJ', ?_⟩
  intro t
  simp [hJ', hr, categoryCount, highMark]

/-- If the low side is empty, both low categories are empty. The
fractional low part is irrelevant because its coefficient is zero. -/
theorem empty_low_side {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hl : l = 0)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    J = T * K ∧ ∀ t : Fin T, highMark T J t = K ∧
      categoryCount T l r K J t 0 = 0 ∧ categoryCount T l r K J t 1 = 0 := by
  have hbase : (K : ℝ) = (r : ℝ) * fH := by simpa [hl] using hK
  have h' : (J : ℝ) = ((T * K : ℕ) : ℝ) := by
    push_cast
    rw [hbase, hJ]
    ring
  have hJ' : J = T * K := by exact_mod_cast h'
  refine ⟨hJ', ?_⟩
  intro t
  have hj : highMark T J t = K := by rw [hJ']; exact high_mark_of_divisible hT K t
  simp [hj, hl, categoryCount]

theorem low_mark_sum {T J K : ℕ} (hT : 0 < T) (hJK : J ≤ T * K) :
    (∑ t : Fin T, (K - highMark T J t)) = T * K - J := by
  rw [Finset.sum_tsub_distrib Finset.univ
    (fun t _ => high_mark_le_of_total_le hT hJK t)]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    Nat.cast_id, high_mark_sum hT J]

/-- The four fixed charges corresponding to the canonical populations. -/
def categoryCharge (fL fH : ℝ) : Fin 4 → ℝ := ![-fL, 1 - fL, -fH, 1 - fH]

/-- Canonical populations satisfy the original per-mode centering identity,
not merely the cardinality constraints. -/
theorem fractional_charge_centered {T l r K J : ℕ}
    {fL fH : ℝ} (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1)
    (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) (t : Fin T) :
    (∑ c : Fin 4, (categoryCount T l r K J t c : ℝ) * categoryCharge fL fH c) = 0 := by
  have hb := fractional_count_bounds hT hfL hfH hK hJ t
  rw [Fin.sum_univ_four]
  dsimp only [categoryCount, categoryCharge, Matrix.cons_val]
  simp only [Nat.cast_sub hb.2.2, Nat.cast_sub hb.1, Nat.cast_sub hb.2.1]
  nlinarith [hK]

end DegreeSix.GeneralPopulation.Canonical
