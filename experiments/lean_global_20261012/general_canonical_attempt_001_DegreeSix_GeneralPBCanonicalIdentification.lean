import DegreeSix.GeneralCanonicalNorm
import Mathlib.Algebra.Order.Floor.Semifield

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBCanonical
open scoped BigOperators

/-- Natural lower degree and its genuine fractional remainder. Nonnegativity
of the relaxed degree is required in the theorems using this definition. -/
def degreeFloor (d : ℝ) : ℕ := ⌊d⌋₊

def degreeFraction (d : ℝ) : ℝ := d - (degreeFloor d : ℝ)

def totalMark (l r a pL pH : ℕ) : ℕ := a - (l * pL + r * pH)

def highTotalMark (T r N pH : ℕ) : ℕ := N - T * r * pH

def modeMark {T : ℕ} (r pH : ℕ) (H : Fin T → ℕ) (t : Fin T) : ℕ :=
  H t - r * pH

theorem degree_fraction_bounds {d : ℝ} (hd : 0 ≤ d) :
    0 ≤ degreeFraction d ∧ degreeFraction d < 1 := by
  have hl := Nat.floor_le hd
  have hu := Nat.lt_floor_add_one d
  dsimp [degreeFraction, degreeFloor]
  constructor <;> linarith

theorem degree_decomposition (d : ℝ) :
    d = (degreeFloor d : ℝ) + degreeFraction d := by
  dsimp [degreeFraction]
  ring

/-- Both integral marked totals are derived from the original integer totals
and the two relaxed conservation identities. They are not extra assumptions. -/
theorem integral_mark_data {T l r a N pL pH : ℕ} {fL fH : ℝ}
    (hfL : 0 ≤ fL) (hfH : 0 ≤ fH)
    (ha : (a : ℝ) = (l : ℝ) * ((pL : ℝ) + fL) +
      (r : ℝ) * ((pH : ℝ) + fH))
    (hN : (N : ℝ) = (T : ℝ) * (r : ℝ) * ((pH : ℝ) + fH)) :
    l * pL + r * pH ≤ a ∧ T * r * pH ≤ N ∧
      a = l * pL + r * pH + totalMark l r a pL pH ∧
      N = T * r * pH + highTotalMark T r N pH ∧
      (totalMark l r a pL pH : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH ∧
      (highTotalMark T r N pH : ℝ) = (T : ℝ) * (r : ℝ) * fH := by
  have hb : l * pL + r * pH ≤ a := by
    have hnL := mul_nonneg (Nat.cast_nonneg l) hfL
    have hnH := mul_nonneg (Nat.cast_nonneg r) hfH
    have h : ((l * pL + r * pH : ℕ) : ℝ) ≤ (a : ℝ) := by
      push_cast
      nlinarith [ha]
    exact_mod_cast h
  have hc : T * r * pH ≤ N := by
    have hn := mul_nonneg (mul_nonneg (Nat.cast_nonneg T) (Nat.cast_nonneg r)) hfH
    have h : ((T * r * pH : ℕ) : ℝ) ≤ (N : ℝ) := by
      push_cast
      nlinarith [hN]
    exact_mod_cast h
  refine ⟨hb, hc, by dsimp [totalMark]; omega,
    by dsimp [highTotalMark]; omega, ?_, ?_⟩
  · rw [totalMark, Nat.cast_sub hb]
    push_cast
    nlinarith [ha]
  · rw [highTotalMark, Nat.cast_sub hc]
    push_cast
    nlinarith [hN]

/-- Version directly tied to the floors of the two actual relaxed degrees. -/
theorem relaxed_integral_mark_data {T l r a N : ℕ} {dL dH : ℝ}
    (hdL : 0 ≤ dL) (hdH : 0 ≤ dH)
    (ha : (a : ℝ) = (l : ℝ) * dL + (r : ℝ) * dH)
    (hN : (N : ℝ) = (T : ℝ) * (r : ℝ) * dH) :
    l * degreeFloor dL + r * degreeFloor dH ≤ a ∧
      T * r * degreeFloor dH ≤ N ∧
      a = l * degreeFloor dL + r * degreeFloor dH +
        totalMark l r a (degreeFloor dL) (degreeFloor dH) ∧
      N = T * r * degreeFloor dH + highTotalMark T r N (degreeFloor dH) ∧
      (totalMark l r a (degreeFloor dL) (degreeFloor dH) : ℝ) =
        (l : ℝ) * degreeFraction dL + (r : ℝ) * degreeFraction dH ∧
      (highTotalMark T r N (degreeFloor dH) : ℝ) =
        (T : ℝ) * (r : ℝ) * degreeFraction dH := by
  apply integral_mark_data (degree_fraction_bounds hdL).1 (degree_fraction_bounds hdH).1
  · simpa only [← degree_decomposition] using ha
  · simpa only [← degree_decomposition] using hN

/-- Every balanced collection of integer high totals lies above any integer
lower bound for its average. This applies to the output of the PB descent. -/
theorem balanced_total_lower {T N B : ℕ} (hT : 0 < T) (H : Fin T → ℕ)
    (hbal : ∀ s t, H s ≤ H t + 1) (hsum : (∑ t, H t) = N)
    (hB : T * B ≤ N) (t : Fin T) : B ≤ H t := by
  have hlevels := BlockQuotient.balanced_floor_levels
    (Finset.univ : Finset (Fin T)) H 1 T N (by omega) hT
    (fun s _ t _ => hbal s t) (by simp) (by simpa using hsum)
  have hdiv : B ≤ N / T := (Nat.le_div_iff_mul_le hT).mpr
    (by simpa only [Nat.mul_comm] using hB)
  exact hdiv.trans (hlevels t (Finset.mem_univ t)).1

/-- Subtracting the true lower high degree gives balanced nonnegative marked
counts, with exactly the derived total J. -/
theorem balanced_mark_data {T r N pH : ℕ} (hT : 0 < T) (H : Fin T → ℕ)
    (hbal : ∀ s t, H s ≤ H t + 1) (hsum : (∑ t, H t) = N)
    (hbase : T * r * pH ≤ N) :
    (∀ t, r * pH ≤ H t) ∧
      (∀ s t, modeMark r pH H s ≤ modeMark r pH H t + 1) ∧
      (∑ t, modeMark r pH H t) = highTotalMark T r N pH := by
  have hlow : ∀ t, r * pH ≤ H t := fun t => balanced_total_lower hT H hbal hsum
    (by simpa only [Nat.mul_assoc] using hbase) t
  refine ⟨hlow, ?_, ?_⟩
  · intro s t
    have hb := hbal s t
    dsimp [modeMark]
    omega
  · unfold modeMark
    rw [Finset.sum_tsub_distrib Finset.univ (fun t _ => hlow t)]
    simp only [hsum, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
      nsmul_eq_mul, Nat.cast_id, highTotalMark, Nat.mul_assoc]

/-- Arbitrary balanced marked counts are genuinely identified with the
canonical ordering by a permutation of all modes. Zero groups are retained. -/
theorem balanced_mode_permutation {T J : ℕ} (hT : 0 < T) (j : Fin T → ℕ)
    (hbal : ∀ s t, j s ≤ j t + 1) (hsum : (∑ t, j t) = J) :
    ∃ π : Equiv.Perm (Fin T), ∀ t, Canonical.highMark T J (π t) = j t := by
  classical
  have hc : ∀ d : ℕ, Fintype.card {t : Fin T // j t = d} =
      Fintype.card {t : Fin T // Canonical.highMark T J t = d} := by
    intro d
    rw [Fintype.card_subtype, Fintype.card_subtype]
    have h := BlockQuotient.balanced_clone_histogram
      (Finset.univ : Finset (Fin T)) j 1 T J (by omega)
      (fun s _ t _ => hbal s t) (by simp) (by simpa using hsum) d
    simpa only [one_mul, Canonical.high_mark_eq_quotient] using h
  let e : ∀ d, {t : Fin T // j t = d} ≃
      {t : Fin T // Canonical.highMark T J t = d} :=
    fun d => Fintype.equivOfCardEq (hc d)
  exact ⟨Equiv.ofFiberEquiv e, fun t => Equiv.ofFiberEquiv_map e t⟩

/-- The number of upper modes is derived for the arbitrary balanced profile,
not only for an already ordered canonical table. -/
theorem balanced_mark_group_counts {T J : ℕ} (hT : 0 < T) (j : Fin T → ℕ)
    (hbal : ∀ s t, j s ≤ j t + 1) (hsum : (∑ t, j t) = J) :
    ((Finset.univ : Finset (Fin T)).filter (fun t => j t = J / T + 1)).card = J % T ∧
      ((Finset.univ : Finset (Fin T)).filter (fun t => j t = J / T)).card = T - J % T := by
  have h := BlockQuotient.balanced_clone_level_counts
    (Finset.univ : Finset (Fin T)) j 1 T J (by omega)
    (fun s _ t _ => hbal s t) (by simp) (by simpa using hsum)
  simpa only [one_mul] using h

/-- A natural quotient with a prescribed remainder uses the desired marked
vertices even when all vertices are marked (j=n). -/
theorem quotient_degree_marked (n p j : ℕ) (hj : j ≤ n) (i : Fin n) :
    BlockQuotient.quotientDegree n (n * p + j) i =
      p + if i.val < j then 1 else 0 := by
  have hn : 0 < n := Nat.zero_lt_of_lt i.isLt
  by_cases he : j = n
  · subst j
    have ht : i.val < n := i.isLt
    have hnum : n * p + n = n * (p + 1) := by ring
    simp [BlockQuotient.quotientDegree, hnum, Nat.mul_div_cancel_left _ hn, ht]
  · have hjlt : j < n := by omega
    have hdiv : (n * p + j) / n = p := by
      rw [Nat.add_div, Nat.mul_div_cancel_left _ hn, Nat.div_eq_of_lt hjlt]
      simp
    have hmod : (n * p + j) % n = j := by
      simp only [Nat.add_mod, Nat.mul_mod_right, zero_add, Nat.mod_eq_of_lt hjlt]
    simp only [BlockQuotient.quotientDegree, hdiv, hmod]

end DegreeSix.GeneralPopulation.PBCanonical
