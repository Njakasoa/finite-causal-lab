import Mathlib.Topology.Order.IntermediateValue
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.FunProp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Exact scalar optimization and attaining probabilities for the switched-path protocol. -/

set_option autoImplicit false

namespace DegreeSix.SwitchedTernaryTVOptimum

def critical (t : ℝ) : ℝ := 1 + 4*t - 6*t^2 - 3*t^4
def numerator (t : ℝ) : ℝ := (1-t)^2 * (3*t^2-1)
noncomputable def gain (t : ℝ) : ℝ := numerator t / (6*(1+t^2))
noncomputable def isolatedPrimary (t : ℝ) : ℝ := 4 / (3*(1+t^2))

theorem root_exists : ∃ r ∈ Set.Icc (7/10 : ℝ) (18/25), critical r = 0 := by
  have hc : ContinuousOn critical (Set.Icc (7/10) (18/25)) := by
    unfold critical
    fun_prop
  have hz : (0 : ℝ) ∈ Set.Icc (critical (18/25)) (critical (7/10)) := by
    constructor <;> norm_num [critical]
  exact intermediate_value_Icc' (by norm_num : (7/10 : ℝ) ≤ 18/25) hc hz

theorem critical_strict_anti {x y : ℝ} (hx : 1/2 ≤ x) (hxy : x < y) :
    critical y < critical x := by
  have hbase : 0 < 6*(x+y)-4 := by linarith
  have hsum : 0 ≤ x+y := by linarith
  have hfactor : 0 < (6*(x+y)-4) + 3*(x+y)*(x^2+y^2) :=
    add_pos_of_pos_of_nonneg hbase (mul_nonneg (by linarith) (by positivity))
  have he : critical x - critical y =
      (y-x)*((6*(x+y)-4) + 3*(x+y)*(x^2+y^2)) := by unfold critical; ring
  exact sub_pos.mp (he ▸ mul_pos (sub_pos.mpr hxy) hfactor)

theorem root_unique {r t : ℝ} (hr : 1/2 ≤ r) (ht : 1/2 ≤ t)
    (hroot : critical r = 0) (htroot : critical t = 0) : t = r := by
  rcases lt_trichotomy t r with h | h | h
  · linarith [critical_strict_anti ht h]
  · exact h
  · linarith [critical_strict_anti hr h]

private def factor (r t : ℝ) : ℝ :=
  numerator r + (1+r^2)*((1+6*r-9*r^2) + 3*t*(1-t) + (6*r-3)*(1-t))

private theorem comparison (r t : ℝ) :
    numerator r*(1+t^2) - numerator t*(1+r^2) =
    (t-r)^2 * factor r t - 2*(1-r)*critical r*(t-r) := by
  unfold factor numerator critical
  ring

private theorem root_square_bounds {r : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25)) :
    (7/10 : ℝ)^2 ≤ r^2 ∧ r^2 ≤ (18/25 : ℝ)^2 := by
  obtain ⟨hlo, hhi⟩ := hr
  constructor
  · nlinarith [mul_nonneg (sub_nonneg.mpr hlo) (show 0 ≤ r+7/10 by linarith)]
  · nlinarith [mul_nonneg (sub_nonneg.mpr hhi) (show 0 ≤ 18/25+r by linarith)]

private theorem factor_pos {r t : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25))
    (ht : t ∈ Set.Icc 0 1) : 0 < factor r t := by
  obtain ⟨hlo2, hhi2⟩ := root_square_bounds hr
  obtain ⟨hlo, _⟩ := hr
  obtain ⟨ht0, ht1⟩ := ht
  have hnum : 0 ≤ numerator r := mul_nonneg (sq_nonneg _) (by linarith)
  have hbase : 0 < 1+6*r-9*r^2 := by linarith
  have h1 : 0 ≤ 1-t := sub_nonneg.mpr ht1
  have h2 : 0 ≤ 6*r-3 := by linarith
  unfold factor
  positivity

/-- On the whole unit interval each other choice of t gives strictly smaller gain. -/
theorem strict_maximum {r t : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25))
    (hroot : critical r = 0) (ht : t ∈ Set.Icc 0 1) (hne : t ≠ r) :
    gain t < gain r := by
  have hcross := comparison r t
  rw [hroot] at hcross
  have hpos := mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)) (factor_pos hr ht)
  unfold gain
  apply (div_lt_div_iff₀ (by positivity) (by positivity)).mpr
  linarith

theorem global_maximum {r t : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25))
    (hroot : critical r = 0) (ht : t ∈ Set.Icc 0 1) : gain t ≤ gain r := by
  rcases eq_or_ne t r with rfl | h
  · exact le_rfl
  · exact (strict_maximum hr hroot ht h).le

theorem isolatedPrimary_probability {r : ℝ} (hr : r ∈ Set.Icc (7/10 : ℝ) (18/25)) :
    isolatedPrimary r ∈ Set.Icc 0 1 := by
  have hlo := (root_square_bounds hr).1
  unfold isolatedPrimary
  constructor
  · positivity
  · apply (div_le_one (by positivity)).mpr
    linarith

/-- Conditional on either switch mode, these are the two diagonal atom masses. -/
theorem protocol_masses (r : ℝ) :
    ((1+r^2)/2) * isolatedPrimary r = 2/3 ∧
    ((1-r)^2/2) * (1-isolatedPrimary r) = gain r := by
  have hd : 1+r^2 ≠ 0 := ne_of_gt (by positivity)
  unfold isolatedPrimary gain numerator
  constructor <;> field_simp <;> ring

end DegreeSix.SwitchedTernaryTVOptimum
