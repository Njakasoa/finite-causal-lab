import DegreeSix.GeneralTensorGHIntegerMinimum
import DegreeSix.GeneralCPBinary

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.FiniteAssignment

/-- A common binary schedule for two adjacent layers.  The auxiliary mode
records which rows are in the lower layer; its total is prescribed, but
there is no separate divisibility assumption for either layer. -/
theorem mixed_binary_schedule_exists {T k R₀ R₁ : ℕ}
    (H : Fin T → ℕ)
    (hH : ∀ t, H t ≤ R₀ + R₁)
    (hMoment : (∑ t, H t) = k * R₀ + (k + 1) * R₁) :
    ∃ (b : Fin (R₀ + R₁) → Fin T → Fin 2)
      (layer : Fin (R₀ + R₁) → Fin 2),
      (∀ x, (∑ t, (b x t).val) + (layer x).val = k + 1) ∧
      (∀ t, fiberCount (fun x => b x t) 1 = H t) ∧
      fiberCount layer 1 = R₀ := by
  classical
  let H' : Option (Fin T) → ℕ := fun t => match t with
    | none => R₀
    | some t => H t
  have hH' (t : Option (Fin T)) : H' t ≤ R₀ + R₁ := by
    cases t with
    | none => simp [H']
    | some t => exact hH t
  have hs : (∑ t, H' t) = (k + 1) * (R₀ + R₁) := by
    rw [Fintype.sum_option]
    dsimp [H']
    rw [hMoment]
    ring
  obtain ⟨b, hb, hbc⟩ :=
    DegreeSix.GeneralCP.exists_binary_schedule (R₀ + R₁) (k + 1) H' hH' hs
  refine ⟨(fun x t => b x (some t)), (fun x => b x none), ?_, ?_, ?_⟩
  · intro x
    have hx := hb x
    simp only [Fintype.sum_option] at hx
    change (∑ t, (b x (some t)).val) + (b x none).val = k + 1
    rw [add_comm]
    exact hx
  · intro t
    exact hbc (some t)
  · exact hbc none

end DegreeSix.GeneralTensor
