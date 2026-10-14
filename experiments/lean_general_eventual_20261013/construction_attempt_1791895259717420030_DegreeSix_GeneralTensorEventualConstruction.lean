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

/-- Refine the mixed binary schedule to individual labels.  The degree
table may vary with both mode and label; no separate layer degrees are
assumed. -/
theorem mixed_typed_schedule_exists {m T k R₀ R₁ : ℕ}
    (side : Fin T → Fin m → Fin 2) (d : Fin T → Fin m → ℕ)
    (hrow : ∀ t, (∑ i, d t i) = R₀ + R₁)
    (hMoment : (∑ t, ∑ i, if side t i = 1 then d t i else 0) =
      k * R₀ + (k + 1) * R₁) :
    ∃ (v : Fin (R₀ + R₁) → Fin T → Fin m)
      (layer : Fin (R₀ + R₁) → Fin 2),
      (∀ x, (∑ t, (side t (v x t)).val) + (layer x).val = k + 1) ∧
      (∀ t i, fiberCount (fun x => v x t) i = d t i) ∧
      fiberCount layer 1 = R₀ := by
  classical
  let H : Fin T → ℕ := fun t => ∑ i, if side t i = 1 then d t i else 0
  have hH (t : Fin T) : H t ≤ R₀ + R₁ := by
    rw [← hrow t]
    apply Finset.sum_le_sum
    intro i _
    split <;> omega
  obtain ⟨b, layer, hb, hbc, hlayer⟩ :=
    mixed_binary_schedule_exists H hH hMoment
  have hex (t : Fin T) : ∃ f : Fin (R₀ + R₁) → Fin m,
      (∀ x, side t (f x) = b x t) ∧
      ∀ i, fiberCount f i = d t i := by
    apply exists_refined_assignment (fun x => b x t) (side t) (d t)
    intro a
    fin_cases a
    · change fiberCount (fun x => b x t) 0 =
        (∑ i, if side t i = 0 then d t i else 0)
      have ht := binary_fiber_total (fun x => b x t)
      have hw := binary_weight_total (side t) (d t)
      rw [hrow t] at hw
      rw [Fintype.card_fin, hbc] at ht
      change _ + H t = R₀ + R₁ at hw
      omega
    · exact hbc t
  choose f hf hfc using hex
  refine ⟨(fun x t => f t x), layer, ?_, hfc, hlayer⟩
  intro x
  simp only [hf]
  exact hb x

/-- The mixed typed schedule is a genuine natural tensor, with the
prescribed margins and support in exactly the two allowed layers. -/
theorem mixed_two_layer_tensor_exists {m T k R₀ R₁ : ℕ}
    (side : Fin T → Fin m → Fin 2) (d : Fin T → Fin m → ℕ)
    (hrow : ∀ t, (∑ i, d t i) = R₀ + R₁)
    (hMoment : (∑ t, ∑ i, if side t i = 1 then d t i else 0) =
      k * R₀ + (k + 1) * R₁) :
    ∃ D : IntegerTensor m T,
      DegreeSix.GeneralCP.tensorMass D = R₀ + R₁ ∧
      DegreeSix.GeneralCP.tensorMargin D = d ∧
      (∀ e, DegreeSix.GeneralCP.highWeight side e ≠ k →
        DegreeSix.GeneralCP.highWeight side e ≠ k + 1 → D e = 0) := by
  classical
  obtain ⟨v, layer, hweight, hdegree, _⟩ :=
    mixed_typed_schedule_exists side d hrow hMoment
  let D : IntegerTensor m T := DegreeSix.GeneralCP.scheduleTensor v
  refine ⟨D, ?_, ?_, ?_⟩
  · exact DegreeSix.GeneralCP.schedule_tensor_mass v
  · funext t i
    exact (DegreeSix.GeneralCP.schedule_tensor_margin v t i).trans (hdegree t i)
  · intro e hk hk1
    unfold D DegreeSix.GeneralCP.scheduleTensor fiberCount
    apply Finset.sum_eq_zero
    intro x _
    have hx : DegreeSix.GeneralCP.highWeight side (v x) = k ∨
        DegreeSix.GeneralCP.highWeight side (v x) = k + 1 := by
      have hw := hweight x
      change DegreeSix.GeneralCP.highWeight side (v x) + (layer x).val = k + 1 at hw
      fin_cases h : layer x <;> simp only [h, Fin.val_zero, Fin.val_one] at hw <;> omega
    have hne : v x ≠ e := by
      intro he
      rcases hx with hx | hx
      · exact hk (he ▸ hx)
      · exact hk1 (he ▸ hx)
    simp [hne]

end DegreeSix.GeneralTensor
