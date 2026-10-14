import DegreeSix.CausalCalendarTensor
import Mathlib.Data.Fintype.EquivFin

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
open DegreeSix.Tensor

/-- Every natural tensor of the required mass allocates the original
    labels bijectively to cells with their full multiplicities. -/
def calendarAllocation (q : ℕ) (A : IntegerTensor) (hA : A∈integerDomain q) :
    D6Label q ≃ (e : Cell) × Fin (A e) :=
  Fintype.equivOfCardEq (by simpa [Fintype.card_sigma] using hA.symm)

def realizedCalendar (q : ℕ) (A : IntegerTensor) (hA : A∈integerDomain q) :
    Calendar (D6Label q) D6State :=
  fun t i => coordinate (calendarAllocation q A hA i).1 t

theorem realized_calendar_cell (q : ℕ) (A : IntegerTensor) (hA : A∈integerDomain q)
    (i : D6Label q) :
    calendarCell (realizedCalendar q A hA) i=(calendarAllocation q A hA i).1 := by
  simp [calendarCell,realizedCalendar,coordinate]

theorem realized_calendar_tensor (q : ℕ) (A : IntegerTensor) (hA : A∈integerDomain q) :
    calendarTensor (realizedCalendar q A hA)=A := by
  funext e
  unfold calendarTensor
  simp only [realized_calendar_cell]
  rw [Equiv.sum_comp (calendarAllocation q A hA)
    (fun x : (e : Cell) × Fin (A e) => if x.1=e then (1 : ℕ) else 0)]
  rw [Fintype.sum_sigma]
  trans ∑ j : Cell, if j=e then A j else 0
  · apply Finset.sum_congr rfl
    intro j _
    by_cases hj : j=e
    · simp only [hj,ite_true,Finset.sum_const,Finset.card_univ,Fintype.card_fin,
        nsmul_eq_mul,mul_one,Nat.cast_id]
    · simp only [hj,ite_false,Finset.sum_const_zero]
  · simp

theorem d6_tensor_iff_calendar (q : ℕ) (A : IntegerTensor) :
    A∈integerDomain q ↔ ∃ f : Calendar (D6Label q) D6State, calendarTensor f=A := by
  constructor
  · intro hA
    exact ⟨realizedCalendar q A hA,realized_calendar_tensor q A hA⟩
  · rintro ⟨f,rfl⟩
    exact d6_calendar_tensor_mem q f

end DegreeSix.Causal
