import DegreeSix.CausalD6NormalForm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L : Type*} [Fintype L]

def calendarCell (f : Calendar L D6State) (i : L) : DegreeSix.Tensor.Cell :=
  (f 0 i,f 1 i,f 2 i)

/-- Labels remain distinct even when all three of their blocks coincide. -/
def calendarTensor (f : Calendar L D6State) : DegreeSix.Tensor.IntegerTensor :=
  fun e => ∑ i, if calendarCell f i=e then 1 else 0

theorem calendar_tensor_mass (f : Calendar L D6State) :
    (∑ e, calendarTensor f e)=Fintype.card L := by
  unfold calendarTensor
  rw [Finset.sum_comm]
  simp

theorem calendar_tensor_sum (f : Calendar L D6State) (w : DegreeSix.Tensor.Cell → ℝ) :
    (∑ e, (calendarTensor f e : ℝ)*w e)=∑ i, w (calendarCell f i) := by
  simp only [calendarTensor,Nat.cast_sum,Nat.cast_ite,Nat.cast_one,Nat.cast_zero,Finset.sum_mul]
  rw [Finset.sum_comm]
  simp

theorem d6_calendar_tensor_mem (q : ℕ) (f : Calendar (D6Label q) D6State) :
    calendarTensor f∈DegreeSix.Tensor.integerDomain q := by
  change (∑ e, calendarTensor f e)=16*q+10
  rw [calendar_tensor_mass]
  exact Fintype.card_fin _

end DegreeSix.Causal
