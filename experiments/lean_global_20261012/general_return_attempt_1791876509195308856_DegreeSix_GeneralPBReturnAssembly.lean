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
  simp [block]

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

omit [Fintype Category] [Fintype Side] [Fintype Layer] [DecidableEq Category]
  [DecidableEq Label] [DecidableEq Layer] in
theorem block_degree_sum_eq_weighted (g : Mode → Label → Side)
    (D : Mode × Label → ℕ) (t : Mode) (c : Side) :
    (∑ i ∈ block g t c, (D (t,i) : ℝ)) =
      ∑ z : Mode × Label, (D z : ℝ) *
        (if BlockBalancing.blockKey g z=(t,c) then (1 : ℝ) else 0) := by
  classical
  calc
    _ = ∑ i : Label, if g t i=c then (D (t,i) : ℝ) else 0 := by
      simp only [block]
      rw [Finset.sum_ite]
      simp
    _ = ∑ z : Mode × Label, if z.1=t ∧ g z.1 z.2=c then (D z : ℝ) else 0 := by
      symm
      rw [Fintype.sum_prod_type]
      calc
        _ = ∑ x : Mode, if x=t then
              (∑ i : Label, if g x i=c then (D (x,i) : ℝ) else 0) else 0 := by
          apply Finset.sum_congr rfl
          intro x _
          by_cases hx : x=t
          · subst x; simp
          · simp [hx]
        _ = _ := by simp
    _ = _ := by simp [BlockBalancing.blockKey]

/-- Every integer balancing step preserves the degree sum separately in
    each mode/side block. -/
theorem block_degree_sum_moves (g : Mode → Label → Side)
    {D E : Mode × Label → ℕ}
    (h : Blocks.Moves (BlockBalancing.blockKey g) D E) (t : Mode) (c : Side) :
    (∑ i ∈ block g t c, D (t,i))=(∑ i ∈ block g t c, E (t,i)) := by
  classical
  have hm := Blocks.moves_block_moment h
    (fun z : Mode × Side => if z=(t,c) then (1 : ℝ) else 0)
  have hD := block_degree_sum_eq_weighted g D t c
  have hE := block_degree_sum_eq_weighted g E t c
  have hcast : (∑ i ∈ block g t c, (D (t,i) : ℝ)) =
      ∑ i ∈ block g t c, (E (t,i) : ℝ) := hD.trans (hm.symm.trans hE.symm)
  exact_mod_cast hcast

end DegreeSix.GeneralPopulation.PBReturn
