import DegreeSix.GeneralCanonicalCounts

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Canonical
open scoped BigOperators

/-- The high marked total is exactly J after coercion to the real numbers. -/
theorem high_mark_real_sum {T : ℕ} (hT : 0 < T) (J : ℕ) :
    (∑ t : Fin T, (highMark T J t : ℝ)) = (J : ℝ) := by
  exact_mod_cast high_mark_sum hT J

/-- Exact per-mode second moment, before imposing the fractional-part
identities or summing over the modes. -/
theorem canonical_row_quadratic_sum {T l r K J : ℕ} (fL fH : ℝ) (t : Fin T)
    (hr : highMark T J t ≤ r) (hK : highMark T J t ≤ K)
    (hl : K - highMark T J t ≤ l) :
    (∑ c : Fin 4, (categoryCount T l r K J t c : ℝ) *
      (categoryCharge fL fH c) ^ 2) =
      (l : ℝ) * fL ^ 2 + (r : ℝ) * fH ^ 2 +
        ((K : ℝ) - (highMark T J t : ℝ)) * (1 - 2 * fL) +
        (highMark T J t : ℝ) * (1 - 2 * fH) := by
  rw [Fin.sum_univ_four]
  dsimp only [categoryCount, categoryCharge, Matrix.cons_val]
  simp only [Nat.cast_sub hl, Nat.cast_sub hr, Nat.cast_sub hK]
  ring

/-- The genuine quadratic sum of the canonical profile. The notation is
an explicit sum of weighted charge squares; no square root is introduced. -/
theorem canonical_quadratic_sum {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    (∑ t : Fin T, ∑ c : Fin 4, (categoryCount T l r K J t c : ℝ) *
      (categoryCharge fL fH c) ^ 2) =
      (T : ℝ) * ((l : ℝ) * fL * (1 - fL) + (r : ℝ) * fH * (1 - fH)) := by
  have hrow : ∀ t : Fin T,
      (∑ c : Fin 4, (categoryCount T l r K J t c : ℝ) *
        (categoryCharge fL fH c) ^ 2) =
        ((l : ℝ) * fL ^ 2 + (r : ℝ) * fH ^ 2 + (K : ℝ) * (1 - 2 * fL)) +
          (2 * (fL - fH)) * (highMark T J t : ℝ) := by
    intro t
    have hb := fractional_count_bounds hT hfL hfH hK hJ t
    rw [canonical_row_quadratic_sum fL fH t hb.1 hb.2.1 hb.2.2]
    ring
  calc
    _ = ∑ t : Fin T,
        (((l : ℝ) * fL ^ 2 + (r : ℝ) * fH ^ 2 + (K : ℝ) * (1 - 2 * fL)) +
          (2 * (fL - fH)) * (highMark T J t : ℝ)) :=
      Finset.sum_congr rfl (fun t _ => hrow t)
    _ = (T : ℝ) * ((l : ℝ) * fL ^ 2 + (r : ℝ) * fH ^ 2 +
        (K : ℝ) * (1 - 2 * fL)) + (2 * (fL - fH)) * (J : ℝ) := by
      rw [Finset.sum_add_distrib]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
        ← Finset.mul_sum, high_mark_real_sum hT J]
    _ = _ := by rw [hK, hJ]; ring

/-- The canonical category counts are realized on the original finite
label set, including zero-size category fibers and a zero total size. -/
theorem exists_canonical_partition {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    ∃ g : Fin T → Fin (l + r) → Fin 4,
      ∀ t c, Partitions.count (g t) c = (categoryCount T l r K J t c : ℝ) := by
  classical
  let e (t : Fin T) : (Σ c : Fin 4, Fin (categoryCount T l r K J t c)) ≃
      Fin (l + r) := Fintype.equivFinOfCardEq (by
        simpa only [Fintype.card_sigma, Fintype.card_fin] using
          (fractional_category_totals hT hfL hfH hK hJ t).2.2)
  refine ⟨fun t i => ((e t).symm i).1, ?_⟩
  intro t c
  exact (Partitions.count_equiv (e t).symm
    (fun i : Σ c : Fin 4, Fin (categoryCount T l r K J t c) => i.1) c).trans
      (Partitions.count_sigma_fin (categoryCount T l r K J t) c)

/-- Every labeled realization of the canonical counts has the same exact
quadratic sum. The result concerns the original l+r labels. -/
theorem labeled_canonical_quadratic_sum {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH)
    (g : Fin T → Fin (l + r) → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c = (categoryCount T l r K J t c : ℝ)) :
    (∑ t : Fin T, ∑ i : Fin (l + r), (categoryCharge fL fH (g t i)) ^ 2) =
      (T : ℝ) * ((l : ℝ) * fL * (1 - fL) + (r : ℝ) * fH * (1 - fH)) := by
  calc
    _ = ∑ t : Fin T, ∑ c : Fin 4,
        Partitions.count (g t) c * (categoryCharge fL fH c) ^ 2 := by
      apply Finset.sum_congr rfl
      intro t _
      exact (Partitions.sum_counts (g t) (fun c => (categoryCharge fL fH c) ^ 2)).symm
    _ = _ := by
      simp only [hg]
      exact canonical_quadratic_sum hT hfL hfH hK hJ

/-- A genuine centered canonical profile with the exact quadratic sum is
constructed on the original label set. Zero-size categories are permitted. -/
theorem exists_canonical_profile {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH) :
    ∃ g : Fin T → Fin (l + r) → Fin 4,
      (∀ t c, Partitions.count (g t) c = (categoryCount T l r K J t c : ℝ)) ∧
      (∀ t, (∑ i : Fin (l + r), categoryCharge fL fH (g t i)) = 0) ∧
      (∑ t : Fin T, ∑ i : Fin (l + r), (categoryCharge fL fH (g t i)) ^ 2) =
        (T : ℝ) * ((l : ℝ) * fL * (1 - fL) + (r : ℝ) * fH * (1 - fH)) := by
  obtain ⟨g, hg⟩ := exists_canonical_partition hT hfL hfH hK hJ
  refine ⟨g, hg, ?_, labeled_canonical_quadratic_sum hT hfL hfH hK hJ g hg⟩
  intro t
  rw [← Partitions.sum_counts (g t) (categoryCharge fL fH)]
  simp only [hg]
  exact fractional_charge_centered hT hfL hfH hK hJ t

end DegreeSix.GeneralPopulation.Canonical
