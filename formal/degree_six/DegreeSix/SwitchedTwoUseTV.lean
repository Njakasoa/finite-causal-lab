import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity

/-! Global four-mode pooling of the bounds on the three conditional
agreement masses, and arithmetic of the attaining crossed-mode protocol. -/

set_option autoImplicit false
noncomputable section

namespace DegreeSix.SwitchedTwoUseTV

open scoped BigOperators

abbrev Row := Fin 3 → ℝ
abbrev Table := Fin 4 → Row

def score (v : Row) : ℝ := ∑ i, v i
def column (d : Table) (i : Fin 3) : ℝ := ∑ m, d m i
def overlapUnits (d : Table) : ℝ := ∑ i, min (4/3 : ℝ) (column d i)
def error (d : Table) : ℝ := 1 - overlapUnits d / 4

private theorem sum3 (f : Fin 3 → ℝ) : ∑ i, f i = f 0 + (f 1 + f 2) := by
  rw [show (Finset.univ : Finset (Fin 3)) = {0,1,2} by decide]
  simp

private theorem sum4 (f : Fin 4 → ℝ) : ∑ i, f i = f 0 + (f 1 + (f 2 + f 3)) := by
  rw [show (Finset.univ : Finset (Fin 4)) = {0,1,2,3} by decide]
  simp

/-- Independent endpoints force a label with mean marginal greater than
one half in every mode whose total diagonal mass exceeds one half. -/
theorem dominant_of_score {v x y : Row} (hx : ∀ i, 0 ≤ x i) (hy : ∀ i, 0 ≤ y i)
    (hsx : score x = 1) (hsy : score y = 1)
    (hprod : ∀ i, v i ≤ x i * y i) (hh : 1/2 < score v) :
    ∃ i, 1 < x i + y i := by
  by_contra! hall
  have h (i : Fin 3) : v i ≤ (x i + y i) / 4 := by
    nlinarith [hprod i, sq_nonneg (x i - y i),
      mul_nonneg (add_nonneg (hx i) (hy i)) (sub_nonneg.mpr (hall i))]
  simp only [score, sum3] at hsx hsy hh
  linarith [h 0, h 1, h 2]

private theorem weak_sum (f : Fin 4 → ℝ) (k : Fin 4)
    (hu : ∀ m, f m ≤ 1) (hk : f k ≤ 73/144) :
    ∑ m, f m ≤ 505/144 := by
  have cases4 (i : Fin 4) : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by decide +revert
  rcases cases4 k with rfl | rfl | rfl | rfl <;> simp only [sum4] <;>
    linarith [hu 0, hu 1, hu 2, hu 3]

private theorem paired_sum (f : Fin 4 → ℝ) (k l : Fin 4) (hne : k ≠ l)
    (hu : ∀ m, f m ≤ 1) (hk : f k ≤ 25/96) (hl : f l ≤ 25/96) :
    ∑ m, f m ≤ 2 + 2*(25/96) := by
  have cases4 (i : Fin 4) : i = 0 ∨ i = 1 ∨ i = 2 ∨ i = 3 := by decide +revert
  rcases cases4 k with rfl | rfl | rfl | rfl <;>
    rcases cases4 l with rfl | rfl | rfl | rfl <;> first
    | exact (hne rfl).elim
    | simp only [sum4]; linarith [hu 0, hu 1, hu 2, hu 3]

private theorem pooling_cost (d : Table) (i : Fin 3) :
    overlapUnits d ≤ 71/96*(4/3) +
      ∑ m, (score (d m) - 71/96*d m i) := by
  have h0 : overlapUnits d ≤ ∑ j, column d j :=
    Finset.sum_le_sum fun j _ => min_le_right _ _
  have he := Finset.sum_le_sum (s := Finset.univ.erase i)
    (fun j _ => min_le_right (4/3 : ℝ) (column d j))
  have h1 : overlapUnits d ≤ 4/3 + (∑ j, column d j) - column d i := by
    have hs := Finset.sum_erase_add (s := Finset.univ)
      (f := fun j => min (4/3 : ℝ) (column d j)) (Finset.mem_univ i)
    have hc := Finset.sum_erase_add (s := Finset.univ)
      (f := column d) (Finset.mem_univ i)
    unfold overlapUnits
    linarith [min_le_left (4/3 : ℝ) (column d i)]
  have htotal : (∑ m, score (d m)) = ∑ j, column d j := Finset.sum_comm
  rw [Finset.sum_sub_distrib, ← Finset.mul_sum, htotal]
  change overlapUnits d ≤ _ + _ - _ at h1
  change overlapUnits d ≤ _ + ((∑ j, column d j) - 71/96 * column d i)
  linarith

/-- Local summary: a mode is weak, or it has one label satisfying the
conditional secondary-mass estimate for every other agreement label together. -/
theorem error_lower_bound (d : Table) (hn : ∀ m i, 0 ≤ d m i)
    (hu : ∀ m, score (d m) ≤ 1)
    (hloc : ∀ m, score (d m) ≤ 73/144 ∨
      ∃ i, 96*(score (d m) - d m i) ≤ 25*(1 - d m i)) :
    71/576 ≤ error d := by
  suffices h : overlapUnits d ≤ 505/144 by unfold error; linarith
  by_cases hw : ∃ m, score (d m) ≤ 73/144
  · obtain ⟨m, hm⟩ := hw
    calc overlapUnits d ≤ ∑ j, column d j :=
           Finset.sum_le_sum fun j _ => min_le_right _ _
      _ = ∑ k, score (d k) := Finset.sum_comm
      _ ≤ _ := weak_sum _ m hu hm
  · have hs (m : Fin 4) : ∃ i, 96*(score (d m) - d m i) ≤ 25*(1 - d m i) :=
      (hloc m).resolve_left (fun h => hw ⟨m, h⟩)
    choose primary hprimary using hs
    have hdup : ¬ Function.Injective primary := by
      intro hi
      have hcard := Fintype.card_le_of_injective primary hi
      norm_num at hcard
    simp only [Function.Injective, not_forall] at hdup
    obtain ⟨k, l, heq, hne⟩ := hdup
    let f (m : Fin 4) := score (d m) - 71/96*d m (primary k)
    have hf (m : Fin 4) : f m ≤ 1 := by
      dsimp [f]; linarith [hu m, hn m (primary k)]
    have hk : f k ≤ 25/96 := by dsimp [f]; linarith [hprimary k]
    have hl : f l ≤ 25/96 := by dsimp [f]; rw [heq]; linarith [hprimary l]
    have hp := paired_sum f k l hne hf hk hl
    have hb := pooling_cost d (primary k)
    change overlapUnits d ≤ 71/96*(4/3) + ∑ m, f m at hb
    linarith

theorem bound_from_endpoint_marginals (d x y : Table)
    (hn : ∀ m i, 0 ≤ d m i) (hu : ∀ m, score (d m) ≤ 1)
    (hx : ∀ m i, 0 ≤ x m i) (hy : ∀ m i, 0 ≤ y m i)
    (hsx : ∀ m, score (x m) = 1) (hsy : ∀ m, score (y m) = 1)
    (hprod : ∀ m i, d m i ≤ x m i * y m i)
    (hlocal : ∀ m i, 73/144 < score (d m) → 1 < x m i + y m i →
      96*(score (d m)-d m i) ≤ 25*(1-d m i)) :
    71/576 ≤ error d := by
  apply error_lower_bound d hn hu
  intro m
  by_cases h : score (d m) ≤ 73/144
  · exact Or.inl h
  · have hh := lt_of_not_ge h
    obtain ⟨i, hi⟩ := dominant_of_score (hx m) (hy m) (hsx m) (hsy m) (hprod m) (by linarith)
    exact Or.inr ⟨i, hlocal m i hh hi⟩

/-- Three modes return a constant label. In the fourth, an endpoint seeing
bit 0 returns the primary, and on bit 1 returns the primary with probability
1/6. The center returns the secondary exactly on the bit pair (1,1). -/
def protocolDiagonal (m : Fin 4) (i : Fin 3) : ℝ :=
  if m = 0 then (if i = 0 then 1 else 0)
  else if m = 1 then (if i = 0 then (1 + 1/6 + 1/6)/4 else if i = 1 then (1-1/6)^2/4 else 0)
  else if m = 2 then (if i = 2 then 1 else 0)
  else (if i = 1 then 1 else 0)

theorem protocol_error : error protocolDiagonal = 71/576 := by
  norm_num [error, overlapUnits, column, protocolDiagonal, sum3, sum4]

end DegreeSix.SwitchedTwoUseTV
