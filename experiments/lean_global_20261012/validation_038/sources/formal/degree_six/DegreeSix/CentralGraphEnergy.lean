import DegreeSix.QuantitativeAMGM
import DegreeSix.CentralIntegerConstruction
import DegreeSix.TensorTwoLevelTest

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling DegreeSix.Balancing

def centralCell (e : Cell) : Prop := 1 ≤ cellHigh highIndicator e ∧ cellHigh highIndicator e ≤ 2

def edgeEnergy (v : Potential) (e : Cell) : ℝ :=
  (v 0 e.1-v 1 e.2.1)^2+(v 1 e.2.1-v 2 e.2.2)^2+(v 2 e.2.2-v 0 e.1)^2

def centralGraphEnergy (v : Potential) : ℝ := ∑ e, if centralCell e then edgeEnergy v e else 0

theorem high_indicator_binary (r : Fin 3) (i : Labels) : highIndicator r i ≤ 1 := by
  unfold highIndicator
  split <;> omega

theorem high_indicator_low_zero (r : Fin 3) : highIndicator r 0=0 := by
  fin_cases r <;> decide

theorem high_indicator_high_six (r : Fin 3) : highIndicator r 6=1 := by
  fin_cases r <;> decide

theorem allowed_high_iff (l : Fin 2) (e : Cell) :
    allowed l e.1 e.2.1 e.2.2 ↔ cellHigh highIndicator e=l.val+1 := by
  have h := physical_allowed_iff l ![e.1,e.2.1,e.2.2]
  simpa [Fin.sum_univ_three,physical_side_indicator,cellHigh] using h

theorem central_cell_iff (e : Cell) :
    centralCell e ↔ allowed 0 e.1 e.2.1 e.2.2 ∨ allowed 1 e.1 e.2.1 e.2.2 := by
  rw [allowed_high_iff,allowed_high_iff]
  change (1 ≤ cellHigh highIndicator e ∧ cellHigh highIndicator e ≤ 2) ↔
    cellHigh highIndicator e=1 ∨ cellHigh highIndicator e=2
  omega

theorem binary_pair_completion (a b : ℕ) (ha : a ≤ 1) (hb : b ≤ 1) (r : Fin 3) :
    ∃ k : Labels, 1 ≤ a+b+highIndicator r k ∧ a+b+highIndicator r k ≤ 2 := by
  by_cases h : a+b=0
  · exact ⟨6,by rw [h,high_indicator_high_six]; omega⟩
  · exact ⟨0,by rw [high_indicator_low_zero]; omega⟩

theorem edge_energy_nonnegative (v : Potential) (e : Cell) : 0 ≤ edgeEnergy v e := by
  unfold edgeEnergy
  positivity

theorem central_graph_energy_nonnegative (v : Potential) : 0 ≤ centralGraphEnergy v := by
  apply Finset.sum_nonneg
  intro e _
  split
  · exact edge_energy_nonnegative v e
  · rfl

theorem edge_energy_le_graph (v : Potential) (e : Cell) (he : centralCell e) :
    edgeEnergy v e ≤ centralGraphEnergy v := by
  have h := Finset.single_le_sum (s := Finset.univ)
    (f := fun e => if centralCell e then edgeEnergy v e else 0)
    (fun e _ => by split; exact edge_energy_nonnegative v e; rfl) (Finset.mem_univ e)
  simpa only [he,ite_true,centralGraphEnergy] using h

theorem pair01_le_graph (v : Potential) (i j : Labels) :
    (v 0 i-v 1 j)^2 ≤ centralGraphEnergy v := by
  obtain ⟨k,hk⟩ := binary_pair_completion _ _ (high_indicator_binary 0 i)
    (high_indicator_binary 1 j) 2
  have h := edge_energy_le_graph v (i,j,k) hk
  dsimp [edgeEnergy] at h
  nlinarith [sq_nonneg (v 1 j-v 2 k),sq_nonneg (v 2 k-v 0 i)]

theorem pair12_le_graph (v : Potential) (j k : Labels) :
    (v 1 j-v 2 k)^2 ≤ centralGraphEnergy v := by
  obtain ⟨i,hi⟩ := binary_pair_completion _ _ (high_indicator_binary 1 j)
    (high_indicator_binary 2 k) 0
  have hc : centralCell (i,j,k) := by
    dsimp [centralCell,cellHigh]
    constructor <;> omega
  have h := edge_energy_le_graph v (i,j,k) hc
  dsimp [edgeEnergy] at h
  nlinarith [sq_nonneg (v 0 i-v 1 j),sq_nonneg (v 2 k-v 0 i)]

theorem pair20_le_graph (v : Potential) (k i : Labels) :
    (v 2 k-v 0 i)^2 ≤ centralGraphEnergy v := by
  obtain ⟨j,hj⟩ := binary_pair_completion _ _ (high_indicator_binary 2 k)
    (high_indicator_binary 0 i) 1
  have hc : centralCell (i,j,k) := by
    dsimp [centralCell,cellHigh]
    constructor <;> omega
  have h := edge_energy_le_graph v (i,j,k) hc
  dsimp [edgeEnergy] at h
  nlinarith [sq_nonneg (v 0 i-v 1 j),sq_nonneg (v 1 j-v 2 k)]

theorem cross_pair_le_graph (v : Potential) (r s : Fin 3) (hrs : r ≠ s) (i j : Labels) :
    (v r i-v s j)^2 ≤ centralGraphEnergy v := by
  fin_cases r <;> fin_cases s
  · exact (hrs rfl).elim
  · exact pair01_le_graph v i j
  · change (v 0 i-v 2 j)^2 ≤ centralGraphEnergy v
    calc
      _ = (v 2 j-v 0 i)^2 := by ring
      _ ≤ _ := pair20_le_graph v j i
  · change (v 1 i-v 0 j)^2 ≤ centralGraphEnergy v
    calc
      _ = (v 0 j-v 1 i)^2 := by ring
      _ ≤ _ := pair01_le_graph v j i
  · exact (hrs rfl).elim
  · exact pair12_le_graph v i j
  · exact pair20_le_graph v i j
  · change (v 2 i-v 1 j)^2 ≤ centralGraphEnergy v
    calc
      _ = (v 1 j-v 2 i)^2 := by ring
      _ ≤ _ := pair12_le_graph v j i
  · exact (hrs rfl).elim

/-- Every pair of the 48 vertices is connected through at most two central
    cells. The support completion is proved, rather than assumed connected. -/
theorem any_pair_le_graph (v : Potential) (r s : Fin 3) (i j : Labels) :
    (v r i-v s j)^2 ≤ 4*centralGraphEnergy v := by
  by_cases hrs : r=s
  · subst s
    let k : Fin 3 := if r=0 then 1 else 0
    have hk : r ≠ k := by dsimp [k]; split <;> simp_all
    have h1 := cross_pair_le_graph v r k hk i 0
    have h2 := cross_pair_le_graph v r k hk j 0
    nlinarith [sq_nonneg ((v r i-v k 0)+(v r j-v k 0))]
  · have h := cross_pair_le_graph v r s hrs i j
    nlinarith [central_graph_energy_nonnegative v]

end DegreeSix.Tensor
