import DegreeSix.GeneralPBReturnBlocks
import DegreeSix.GeneralPopulationFirstPhase

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBReturn
open scoped BigOperators
open Labeled

variable {Mode Label Category Side Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Side] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category]
variable [DecidableEq Side] [DecidableEq Layer]

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
/-- Aggregating category counts by side gives the cardinality of the actual
    side block, including empty categories. -/
theorem category_side_count (g : Mode → Label → Category)
    (side : Category → Side) (t : Mode) (c : Side) :
    (∑ d, counts g t d * (if side d=c then (1 : ℝ) else 0)) =
      ((block (fun t i => side (g t i)) t c).card : ℝ) := by
  simp only [counts]
  rw [Partitions.sum_counts (g t) (fun d => if side d=c then (1 : ℝ) else 0)]
  simp [block, Finset.sum_ite]

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
/-- The analogous weighted aggregation is the exact integer degree sum of
    one side block. -/
theorem category_side_degree (g : Mode → Label → Category)
    (side : Category → Side) (degree : Category → ℕ) (t : Mode) (c : Side) :
    (∑ d, counts g t d * (if side d=c then (degree d : ℝ) else 0)) =
      ∑ i ∈ block (fun t i => side (g t i)) t c, (degree (g t i) : ℝ) := by
  simp only [counts]
  rw [Partitions.sum_counts (g t)
    (fun d => if side d=c then (degree d : ℝ) else 0)]
  simp [block, Finset.sum_ite]

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem category_total_count (g : Mode → Label → Category) (t : Mode) :
    (∑ c, counts g t c) = (Fintype.card Label : ℝ) := by
  have h := Partitions.sum_counts (g t) (fun _ => (1 : ℝ))
  simpa only [counts, mul_one, Finset.sum_const, Finset.card_univ, nsmul_eq_mul,
    mul_one] using h

omit [Fintype Mode] [Fintype Side] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem category_total_degree (g : Mode → Label → Category)
    (degree : Category → ℕ) (t : Mode) :
    (∑ c, counts g t c * (degree c : ℝ)) =
      ∑ i, (degree (g t i) : ℝ) :=
  Partitions.sum_counts (g t) (fun c => (degree c : ℝ))

end DegreeSix.GeneralPopulation.PBReturn
