import DegreeSix.GeneralCausalCalendarTensor
import DegreeSix.GeneralTensorRelaxedDomain
import Mathlib.Data.Fintype.EquivFin

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
open DegreeSix.GeneralTensor
variable {m T : ℕ} {L : Type*} [Fintype L]

/-- The original labels are bijectively allocated to all tensor cells,
with exactly the prescribed multiplicity and no balance restriction. -/
def calendarAllocation (A : IntegerTensor m T) (hA : (∑ e, A e) = Fintype.card L) :
    L ≃ (e : Cell m T) × Fin (A e) :=
  Fintype.equivOfCardEq (by simpa [Fintype.card_sigma] using hA.symm)

def realizedCalendar (A : IntegerTensor m T) (hA : (∑ e, A e) = Fintype.card L) :
    Calendar T L (Fin m) :=
  fun t i => (calendarAllocation A hA i).1 t

theorem realized_calendar_cell (A : IntegerTensor m T)
    (hA : (∑ e, A e) = Fintype.card L) (i : L) :
    calendarCell (realizedCalendar A hA) i = (calendarAllocation A hA i).1 := rfl

theorem realized_calendar_tensorNat (A : IntegerTensor m T)
    (hA : (∑ e, A e) = Fintype.card L) :
    tensorNat (realizedCalendar A hA) = A := by
  funext e
  change (Finset.univ.filter (fun i : L => (calendarAllocation A hA i).1 = e)).card = A e
  rw [Finset.card_filter]
  rw [Equiv.sum_comp (calendarAllocation A hA)
    (fun x : (e : Cell m T) × Fin (A e) => if x.1 = e then (1 : ℕ) else 0)]
  rw [Fintype.sum_sigma]
  trans ∑ j : Cell m T, if j = e then A j else 0
  · apply Finset.sum_congr rfl
    intro j _
    by_cases hj : j = e
    · simp only [hj, ite_true, Finset.sum_const, Finset.card_univ, Fintype.card_fin,
        nsmul_eq_mul, mul_one, Nat.cast_id]
    · simp only [hj, ite_false, Finset.sum_const_zero]
  · simp

theorem realized_calendar_tensor (A : IntegerTensor m T)
    (hA : (∑ e, A e) = Fintype.card L) :
    tensor (realizedCalendar A hA) = integerToReal A := by
  unfold tensor
  rw [realized_calendar_tensorNat]

/-- All natural tensors of the displayed mass, including unbalanced
ones, are precisely the multiplicity tensors of calendars on `L`. -/
theorem tensor_iff_calendar (A : IntegerTensor m T) :
    (∑ e, A e) = Fintype.card L ↔
      ∃ f : Calendar T L (Fin m), tensorNat f = A := by
  constructor
  · intro hA
    exact ⟨realizedCalendar A hA, realized_calendar_tensorNat A hA⟩
  · rintro ⟨f, rfl⟩
    exact tensor_mass f

theorem tensor_mass_n_iff_calendar (n : ℕ) (A : IntegerTensor m T) :
    (∑ e, A e) = n ↔ ∃ f : Calendar T (Fin n) (Fin m), tensorNat f = A := by
  simpa only [Fintype.card_fin] using (tensor_iff_calendar (L := Fin n) A)

theorem calendar_tensor_mem_integerDomain {q r : ℕ} (f : Calendar T L (Fin m))
    (hcard : Fintype.card L = m * q + r) :
    tensorNat f ∈ integerDomain m T q r :=
  (tensor_mass f).trans hcard

theorem integer_domain_iff_calendar {q r : ℕ} (A : IntegerTensor m T)
    (hcard : Fintype.card L = m * q + r) :
    A ∈ integerDomain m T q r ↔ ∃ f : Calendar T L (Fin m), tensorNat f = A := by
  change (∑ e, A e) = m * q + r ↔ _
  rw [← hcard]
  exact tensor_iff_calendar A

end DegreeSix.GeneralCausal
