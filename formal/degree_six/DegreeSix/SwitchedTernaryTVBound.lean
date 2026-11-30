import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-! Upper bound for one use of the switched path, with independent private
draws conditioned on the observed local registers. The scalar optimization is
an explicit hypothesis of the final theorem. -/

set_option autoImplicit false
noncomputable section
open scoped BigOperators

namespace DegreeSix.SwitchedTernaryTVBound

abbrev Row := Fin 3 → ℝ

def IsRow (x : Row) : Prop := (∀ i, 0 ≤ x i) ∧ ∑ i, x i = 1

def average (x y : Row) : Row := fun i => (x i + y i) / 2

private theorem average_isRow {x y : Row} (hx : IsRow x) (hy : IsRow y) :
    IsRow (average x y) := by
  constructor
  · intro i
    exact div_nonneg (add_nonneg (hx.1 i) (hy.1 i)) (by norm_num)
  · simp only [average, div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib, hx.2, hy.2]
    norm_num

private theorem row_entry_le_one {x : Row} (hx : IsRow x) (i : Fin 3) : x i ≤ 1 := by
  rw [← hx.2]
  exact Finset.single_le_sum (fun j _ => hx.1 j) (Finset.mem_univ i)

private theorem other_le_complement {x : Row} (hx : IsRow x) {i j : Fin 3} (hne : j ≠ i) :
    x j ≤ 1 - x i := by
  have h := Finset.single_le_sum (s := Finset.univ.erase i)
    (f := x) (fun k _ => hx.1 k) (Finset.mem_erase.mpr ⟨hne, Finset.mem_univ j⟩)
  have hsum := Finset.sum_erase_add (s := Finset.univ) (f := x) (Finset.mem_univ i)
  linarith [hx.2]

/-- Conditional probability of the all-i output in one mode. The active sites
use rows a0,b0 or a1,b1 according to their shared fair bit. -/
def modeDiagonal (a0 b0 a1 b1 c : Row) : Row :=
  fun i => c i * ((a0 i * b0 i + a1 i * b1 i) / 2)

def pairWeight (x y : Row) : Row := fun i => ((x i)^2 + (y i)^2) / 2

theorem diagonal_le_symmetrized {a0 b0 a1 b1 c : Row} (hc : IsRow c) (i : Fin 3) :
    modeDiagonal a0 b0 a1 b1 c i ≤ c i * pairWeight (average a0 b0) (average a1 b1) i := by
  apply mul_le_mul_of_nonneg_left _ (hc.1 i)
  unfold pairWeight average
  nlinarith [sq_nonneg (a0 i - b0 i), sq_nonneg (a1 i - b1 i)]

/-- Concentrating the two active rows bounds the mass of every secondary label. -/
theorem secondary_envelope {x y : Row} (hx : IsRow x) (hy : IsRow y)
    {i j : Fin 3} (hne : j ≠ i) {t : ℝ}
    (hp : 1 < (x i)^2 + (y i)^2) (htsq : t^2 = (x i)^2 + (y i)^2 - 1) :
    pairWeight x y j ≤ (1 - t)^2 / 2 := by
  have hxi := row_entry_le_one hx i
  have hyi := row_entry_le_one hy i
  have hxj := other_le_complement hx hne
  have hyj := other_le_complement hy hne
  have hxx : (x i)^2 ≤ x i := by nlinarith [mul_nonneg (hx.1 i) (sub_nonneg.mpr hxi)]
  have hyy : (y i)^2 ≤ y i := by nlinarith [mul_nonneg (hy.1 i) (sub_nonneg.mpr hyi)]
  have hsum : t ≤ x i + y i - 1 := by
    by_contra! h
    have hh := mul_pos (sub_pos.mpr h) (show 0 < t + (x i + y i - 1) by linarith)
    nlinarith [mul_nonneg (sub_nonneg.mpr hxi) (sub_nonneg.mpr hyi)]
  have hsx := mul_nonneg (sub_nonneg.mpr hxj)
    (add_nonneg (sub_nonneg.mpr hxi) (hx.1 j))
  have hsy := mul_nonneg (sub_nonneg.mpr hyj)
    (add_nonneg (sub_nonneg.mpr hyi) (hy.1 j))
  unfold pairWeight
  nlinarith

/-- For a principal weight p and a common upper bound q on the other
weights, the isolated site optimally fills the principal label to the cap k. -/
theorem saturation_bound {k p q c : ℝ} (hp : 0 < p) (hq : 0 ≤ q) (hqp : q ≤ p) :
    min k (c*p) + (1-c)*q ≤ k + (1-k/p)*q := by
  have hkp : (k/p)*p = k := by rw [div_mul_cancel₀ _ hp.ne']
  by_cases h : c ≤ k/p
  · calc
      _ ≤ c*p + (1-c)*q := add_le_add (min_le_right k (c*p)) le_rfl
      _ ≤ k + (1-k/p)*q := by nlinarith [mul_nonneg (sub_nonneg.mpr h) (sub_nonneg.mpr hqp)]
  · calc
      _ ≤ k + (1-c)*q := add_le_add (min_le_left k (c*p)) le_rfl
      _ ≤ k + (1-k/p)*q := by nlinarith [mul_nonneg (sub_nonneg.mpr (le_of_not_ge h)) hq]

def conditionalCap (d : Row) : ℝ := ∑ i, min (2/3 : ℝ) (d i)

/-- The scalar bound holds for every stochastic kernel of the three sites.
The formula for the scalar surplus is left in its factored protocol form. -/
theorem mode_bound (a0 b0 a1 b1 c : Row) (ha0 : IsRow a0) (hb0 : IsRow b0)
    (ha1 : IsRow a1) (hb1 : IsRow b1) (hc : IsRow c)
    (M : ℝ) (hbase : 2/3 ≤ M)
    (hscalar : ∀ t : ℝ, 0 ≤ t → t ≤ 1 → 1/3 ≤ t^2 →
      2/3 + (1 - 4/(3*(1+t^2))) * ((1-t)^2/2) ≤ M) :
    conditionalCap (modeDiagonal a0 b0 a1 b1 c) ≤ M := by
  let x := average a0 b0
  let y := average a1 b1
  let p := pairWeight x y
  have hx : IsRow x := average_isRow ha0 hb0
  have hy : IsRow y := average_isRow ha1 hb1
  have hdom : conditionalCap (modeDiagonal a0 b0 a1 b1 c) ≤
      ∑ i, min (2/3 : ℝ) (c i * p i) := Finset.sum_le_sum fun i _ =>
    min_le_min_left _ (diagonal_le_symmetrized (a0 := a0) (b0 := b0) (a1 := a1) (b1 := b1) hc i)
  apply hdom.trans
  by_cases small : ∀ i, p i ≤ 2/3
  · calc
      _ ≤ ∑ i, c i * (2/3 : ℝ) := Finset.sum_le_sum fun i _ =>
        (min_le_right _ _).trans (mul_le_mul_of_nonneg_left (small i) (hc.1 i))
      _ ≤ M := by rw [← Finset.sum_mul, hc.2, one_mul]; exact hbase
  push Not at small
  obtain ⟨i, hi⟩ := small
  let t := Real.sqrt (2*p i - 1)
  let q := (1-t)^2/2
  have ht : 0 ≤ t := Real.sqrt_nonneg _
  have ht2 : t^2 = 2*p i - 1 := Real.sq_sqrt (by linarith)
  have hxi := row_entry_le_one hx i
  have hyi := row_entry_le_one hy i
  have hxx := mul_nonneg (hx.1 i) (sub_nonneg.mpr hxi)
  have hyy := mul_nonneg (hy.1 i) (sub_nonneg.mpr hyi)
  have hpdef : p i = ((x i)^2+(y i)^2)/2 := rfl
  have hp1 : p i ≤ 1 := by nlinarith
  have ht1 : t ≤ 1 := by nlinarith [sq_nonneg (t-1)]
  have hq : 0 ≤ q := div_nonneg (sq_nonneg _) (by norm_num)
  have hqp : q ≤ p i := by dsimp [q]; nlinarith
  have hother : ∀ j ∈ Finset.univ.erase i, min (2/3 : ℝ) (c j*p j) ≤ c j*q := by
    intro j hj
    apply (min_le_right _ _).trans
    apply mul_le_mul_of_nonneg_left _ (hc.1 j)
    exact secondary_envelope hx hy (Finset.mem_erase.mp hj).1 (by linarith) (by linarith)
  have hrest := Finset.sum_le_sum hother
  rw [← Finset.sum_mul] at hrest
  have htot := Finset.sum_erase_add (s := Finset.univ) (f := c) (Finset.mem_univ i)
  have hsum : ∑ j ∈ Finset.univ.erase i, c j = 1 - c i := by linarith [hc.2]
  rw [hsum] at hrest
  rw [← Finset.sum_erase_add (s := Finset.univ) (f := fun j => min (2/3 : ℝ) (c j*p j))
    (Finset.mem_univ i)]
  have hr := saturation_bound (k := (2/3 : ℝ)) (p := p i) (q := q) (c := c i)
    (by linarith) hq hqp
  have heq : (2/3 : ℝ)/(p i) = 4/(3*(1+t^2)) := by
    rw [ht2]
    field_simp
    ring
  rw [heq] at hr
  have hs : 2/3 + (1 - 4/(3*(1+t^2)))*q ≤ M := hscalar t ht ht1 (by linarith)
  linarith only [hrest, hr, hs]

/-- Bound the total overlap with the ternary diagonal target by the mean of
the two conditional caps, without requiring any relation between the modes. -/
theorem mixture_overlap (u v : Row) (hu : ∀ i, 0 ≤ u i) (hv : ∀ i, 0 ≤ v i) :
    (∑ i, min (1/3 : ℝ) ((u i + v i)/2)) ≤ (conditionalCap u + conditionalCap v)/2 := by
  have h : ∀ i, min (1/3 : ℝ) ((u i+v i)/2) ≤
      (min (2/3 : ℝ) (u i) + min (2/3 : ℝ) (v i)) / 2 := by
    intro i
    by_cases h1 : 2/3 ≤ u i
    · rw [min_eq_left h1]
      have hh : 0 ≤ min (2/3 : ℝ) (v i) := le_min (by norm_num) (hv i)
      linarith [min_le_left (1/3 : ℝ) ((u i+v i)/2)]
    by_cases h2 : 2/3 ≤ v i
    · rw [min_eq_left h2]
      have hh : 0 ≤ min (2/3 : ℝ) (u i) := le_min (by norm_num) (hu i)
      linarith [min_le_left (1/3 : ℝ) ((u i+v i)/2)]
    rw [min_eq_right (le_of_not_ge h1), min_eq_right (le_of_not_ge h2)]
    exact min_le_right _ _
  have htotal := Finset.sum_le_sum (s := Finset.univ) (fun i _ => h i)
  simpa only [conditionalCap, div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib] using htotal

end DegreeSix.SwitchedTernaryTVBound
