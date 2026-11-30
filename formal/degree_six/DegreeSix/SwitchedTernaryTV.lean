import DegreeSix.SwitchedTernaryTVBound
import DegreeSix.SwitchedTernaryTVOptimum

/-! Optimal overlap with the uniform ternary diagonal for two equally likely
switch modes. Each mode has two active sites sharing a fair bit, one isolated
site, and conditionally independent private outputs. -/

set_option autoImplicit false
noncomputable section

namespace DegreeSix.SwitchedTernaryTV

open SwitchedTernaryTVBound SwitchedTernaryTVOptimum
open scoped BigOperators

abbrev ProbabilityRow := {x : Row // IsRow x}

structure Mode where
  firstZero : ProbabilityRow
  secondZero : ProbabilityRow
  firstOne : ProbabilityRow
  secondOne : ProbabilityRow
  isolated : ProbabilityRow

def Mode.diagonal (m : Mode) : Row :=
  modeDiagonal m.firstZero m.secondZero m.firstOne m.secondOne m.isolated

def overlap (left right : Mode) : ℝ :=
  ∑ i, min (1/3 : ℝ) ((left.diagonal i + right.diagonal i) / 2)

private theorem sum_three (f : Fin 3 → ℝ) : ∑ i, f i = f 0 + f 1 + f 2 := by
  rw [show (Finset.univ : Finset (Fin 3)) = {0, 1, 2} by decide]
  simp [add_assoc]

private theorem diagonal_nonneg (m : Mode) (i : Fin 3) : 0 ≤ m.diagonal i := by
  apply mul_nonneg (m.isolated.property.1 i)
  exact div_nonneg (add_nonneg
    (mul_nonneg (m.firstZero.property.1 i) (m.secondZero.property.1 i))
    (mul_nonneg (m.firstOne.property.1 i) (m.secondOne.property.1 i))) (by norm_num)

theorem overlap_upper {r : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25))
    (hz : critical r = 0) (left right : Mode) :
    overlap left right ≤ 2/3 + gain r := by
  have hgain : 0 ≤ gain r := calc
    0 = gain 1 := by norm_num [gain, numerator]
    _ ≤ gain r := global_maximum hr hz (by constructor <;> norm_num)
  have hmode (m : Mode) : conditionalCap m.diagonal ≤ 2/3 + gain r := by
    apply mode_bound _ _ _ _ _ m.firstZero.property m.secondZero.property
      m.firstOne.property m.secondOne.property m.isolated.property _ (by linarith)
    intro t ht0 ht1 _
    have hm := (protocol_masses t).2
    dsimp only [isolatedPrimary] at hm
    rw [mul_comm (1 - 4 / (3 * (1 + t^2))), hm]
    linarith only [global_maximum hr hz (show t ∈ Set.Icc 0 1 from ⟨ht0, ht1⟩)]
  have h := mixture_overlap left.diagonal right.diagonal
    (diagonal_nonneg left) (diagonal_nonneg right)
  unfold overlap
  linarith [hmode left, hmode right]

/-- Return the primary label with probability s, and label 2 with the rest. -/
private def chooseLabel (primary : Fin 3) (s : ℝ) (hs : s ∈ Set.Icc 0 1) :
    ProbabilityRow := by
  refine ⟨fun i => (if i = primary then s else 0) + (if i = 2 then 1-s else 0), ?_⟩
  constructor
  · intro i
    apply add_nonneg
    · split <;> linarith [hs.1]
    · split <;> linarith [hs.2]
  · simp [Finset.sum_add_distrib]

/-- Explicit stochastic rows of the attaining protocol in either mode. -/
def protocol (primary : Fin 3) (r : ℝ) (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25)) : Mode :=
  let certain := chooseLabel primary 1 (by constructor <;> norm_num)
  let active := chooseLabel primary r ⟨by linarith [hr.1], by linarith [hr.2]⟩
  ⟨certain, certain, active, active, chooseLabel primary _ (isolatedPrimary_probability hr)⟩

theorem protocol_diagonal (primary : Fin 3) (hp : primary ≠ 2)
    (r : ℝ) (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25)) (i : Fin 3) :
    (protocol primary r hr).diagonal i =
      if i = primary then 2/3 else if i = 2 then gain r else 0 := by
  obtain ⟨hmain, hsecondary⟩ := protocol_masses r
  by_cases he : i = primary
  · subst i
    simp [Mode.diagonal, modeDiagonal, protocol, chooseLabel, hp]
    nlinarith only [hmain]
  · by_cases hs : i = 2
    · simp [Mode.diagonal, modeDiagonal, protocol, chooseLabel, hs, Ne.symm hp]
      nlinarith only [hsecondary]
    · simp [Mode.diagonal, modeDiagonal, protocol, chooseLabel, he, hs]

theorem protocol_overlap {r : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25)) :
    overlap (protocol 0 r hr) (protocol 1 r hr) = 2/3 + gain r := by
  have hsmall : (1-r)^2 ≤ (1/4 : ℝ) := by
    nlinarith [mul_nonneg (show 0 ≤ r-1/2 by linarith [hr.1])
      (show 0 ≤ 3/2-r by linarith [hr.2])]
  have hc := isolatedPrimary_probability hr
  have hcap : gain r ≤ 1/3 := by
    have hm := (protocol_masses r).2
    have hprod := mul_le_mul_of_nonneg_left
      (show 1 - isolatedPrimary r ≤ 1 by linarith [hc.1]) (show 0 ≤ (1-r)^2/2 by positivity)
    linarith
  have htwo : min (1/3 : ℝ) ((gain r + gain r)/2) = gain r := by
    rw [show (gain r + gain r)/2 = gain r by ring, min_eq_right hcap]
  simp only [overlap, sum_three, protocol_diagonal 0 (by decide),
    protocol_diagonal 1 (by decide)]
  norm_num [htwo]
  exact hcap

/-- One pair of stochastic kernels attains the optimal joint-TV error functional
1 minus diagonal overlap, against every other admissible pair of modes. -/
theorem attained_minimum :
    ∃ r ∈ Set.Icc (7/10 : ℝ) (18/25), critical r = 0 ∧
      (∀ left right : Mode, 1/3 - gain r ≤ 1 - overlap left right) ∧
      ∃ left right : Mode, 1 - overlap left right = 1/3 - gain r := by
  obtain ⟨r, hr, hz⟩ := root_exists
  refine ⟨r, hr, hz, ?_, protocol 0 r hr, protocol 1 r hr, ?_⟩
  · intro left right
    linarith [overlap_upper hr hz left right]
  · rw [protocol_overlap hr]
    ring

end DegreeSix.SwitchedTernaryTV
