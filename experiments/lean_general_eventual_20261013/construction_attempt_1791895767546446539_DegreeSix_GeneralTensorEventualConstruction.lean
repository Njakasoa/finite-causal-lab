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
  · simpa [D] using DegreeSix.GeneralCP.schedule_tensor_mass v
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
      have hlt := (layer x).isLt
      omega
    have hne : v x ≠ e := by
      intro he
      rcases hx with hx | hx
      · exact hk (he ▸ hx)
      · exact hk1 (he ▸ hx)
    simp [hne]

/-- A bounded floor tensor is completed by a single mixed residual
schedule.  The residual hypotheses refer to the *combined* two-layer
moment, so no GH.5 divisibility is hidden in this interface. -/
theorem complete_mixed_residual {m T k R₀ R₁ q r : ℕ}
    (high : Fin T → Fin m → Fin 2)
    (B : IntegerTensor m T) (C : RealTensor m T)
    (d : Fin T → Fin m → ℕ)
    (hBsupport : ∀ e, DegreeSix.GeneralCP.highWeight high e ≠ k →
      DegreeSix.GeneralCP.highWeight high e ≠ k + 1 → B e = 0)
    (hrow : ∀ t, (∑ i, d t i) = R₀ + R₁)
    (hMoment : (∑ t, ∑ i, if high t i = 1 then d t i else 0) =
      k * R₀ + (k + 1) * R₁)
    (hmass : DegreeSix.GeneralCP.tensorMass B + (R₀ + R₁) = m * q + r)
    (hmargin : ∀ t i, DegreeSix.GeneralCP.tensorMargin B t i + d t i =
      if high t i = 1 then q + 1 else q)
    (hfloor : ∀ e, (B e : ℝ) ≤ C e ∧ C e < (B e : ℝ) + 1) :
    ∃ A : IntegerTensor m T,
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high t i = 1 then q + 1 else q) ∧
      (∀ e, DegreeSix.GeneralCP.highWeight high e ≠ k →
        DegreeSix.GeneralCP.highWeight high e ≠ k + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤ (R₀ + R₁ + 1 : ℕ)) := by
  classical
  obtain ⟨D, hDmass, hDdegree, hDsupport⟩ :=
    mixed_two_layer_tensor_exists high d hrow hMoment
  let A : IntegerTensor m T := B + D
  refine ⟨A, ?_, ?_, ?_, ?_⟩
  · change DegreeSix.GeneralCP.tensorMass A = m * q + r
    have hadd : DegreeSix.GeneralCP.tensorMass A =
        DegreeSix.GeneralCP.tensorMass B + DegreeSix.GeneralCP.tensorMass D := by
      simp [DegreeSix.GeneralCP.tensorMass, A, Finset.sum_add_distrib]
    rw [hadd, hDmass]
    exact hmass
  · intro t i
    change DegreeSix.GeneralCP.tensorMargin A t i = _
    rw [show DegreeSix.GeneralCP.tensorMargin A t i =
        DegreeSix.GeneralCP.tensorMargin B t i +
          DegreeSix.GeneralCP.tensorMargin D t i from
      DegreeSix.GeneralCP.tensor_margin_add B D t i]
    rw [congrFun (congrFun hDdegree t) i]
    exact hmargin t i
  · intro e hk hk1
    have hb := hBsupport e hk hk1
    have hd := hDsupport e hk hk1
    simp [A, hb, hd]
  · intro e
    have hDle : D e ≤ R₀ + R₁ := by
      rw [← hDmass]
      exact Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_univ e)
    have hC := hfloor e
    have hAlow : -((R₀ + R₁ + 1 : ℕ) : ℝ) ≤ (A e : ℝ) - C e := by
      change -((R₀ + R₁ + 1 : ℕ) : ℝ) ≤ ((B e + D e : ℕ) : ℝ) - C e
      push_cast
      linarith
    have hAhigh : (A e : ℝ) - C e ≤ ((R₀ + R₁ + 1 : ℕ) : ℝ) := by
      change ((B e + D e : ℕ) : ℝ) - C e ≤ ((R₀ + R₁ + 1 : ℕ) : ℝ)
      push_cast
      have hDleR : (D e : ℝ) ≤ (R₀ : ℝ) + (R₁ : ℝ) := by
        exact_mod_cast hDle
      linarith [hC.1]
    exact abs_le.mpr ⟨hAlow, hAhigh⟩

/-- Natural mass of one high-count layer. -/
def naturalLayerMass {m T : ℕ} (B : IntegerTensor m T)
    (high : Fin m → Bool) (j : ℕ) : ℕ :=
  ∑ e, if highCount high e = j then B e else 0

/-- The natural mass and high incidence split exactly over adjacent
supported layers, including an empty upper layer. -/
theorem natural_two_layer_accounting {m T k : ℕ}
    (B : IntegerTensor m T) (high : Fin m → Bool)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → B e = 0) :
    DegreeSix.GeneralCP.tensorMass B =
      naturalLayerMass B high k + naturalLayerMass B high (k + 1) ∧
    DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (DegreeSix.GeneralCP.tensorMargin B) =
      k * naturalLayerMass B high k +
        (k + 1) * naturalLayerMass B high (k + 1) := by
  classical
  have hsplit (e : Cell m T) : B e =
      (if highCount high e = k then B e else 0) +
        (if highCount high e = k + 1 then B e else 0) := by
    by_cases hk : highCount high e = k
    · have hk1 : highCount high e ≠ k + 1 := by omega
      simp [hk]
    · by_cases hk1 : highCount high e = k + 1
      · simp [hk1]
      · simp [hk, hk1, hsupport e hk hk1]
  constructor
  · unfold DegreeSix.GeneralCP.tensorMass naturalLayerMass
    rw [← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun e _ => hsplit e)
  · rw [DegreeSix.GeneralCP.tensor_high_moment]
    simp only [high_weight_eq_count]
    unfold naturalLayerMass
    rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro e _
    by_cases hk : highCount high e = k
    · have hk1 : highCount high e ≠ k + 1 := by omega
      simp [hk, Nat.mul_comm]
    · by_cases hk1 : highCount high e = k + 1
      · simp [hk1, Nat.mul_comm]
      · simp [hk, hk1, hsupport e hk hk1]

/-- Take the natural floor independently in each cell. -/
def floorTensor {m T : ℕ} (C : RealTensor m T) : IntegerTensor m T :=
  fun e => ⌊C e⌋₊

theorem floor_tensor_bounds {m T : ℕ} (C : RealTensor m T)
    (hC : ∀ e, 0 ≤ C e) (e : Cell m T) :
    ((floorTensor C e : ℕ) : ℝ) ≤ C e ∧
      C e < ((floorTensor C e : ℕ) : ℝ) + 1 := by
  exact ⟨Nat.floor_le (hC e), Nat.lt_floor_add_one (C e)⟩

private theorem natural_margin_le_of_pointwise {m T : ℕ}
    (B : IntegerTensor m T) (C : RealTensor m T)
    (hBC : ∀ e, (B e : ℝ) ≤ C e) (t : Fin T) (i : Fin m) :
    (DegreeSix.GeneralCP.tensorMargin B t i : ℝ) ≤ margin C t i := by
  change (naturalMargin B t i : ℝ) ≤ margin C t i
  rw [← integer_to_real_margin]
  unfold margin
  apply Finset.sum_le_sum
  intro e _
  by_cases he : e t = i <;> simp [he, integerToReal, hBC e]

private theorem natural_layer_mass_le_of_pointwise {m T : ℕ}
    (B : IntegerTensor m T) (C : RealTensor m T)
    (hBC : ∀ e, (B e : ℝ) ≤ C e)
    (high : Fin m → Bool) (j : ℕ) :
    (naturalLayerMass B high j : ℝ) ≤ layerMass C high j := by
  simp only [naturalLayerMass, Nat.cast_sum, Nat.cast_ite, Nat.cast_zero,
    layerMass, Finset.sum_filter]
  apply Finset.sum_le_sum
  intro e _
  by_cases he : highCount high e = j <;> simp [he, hBC e]

private theorem target_margin_sum {m r q : ℕ}
    (high : Fin m → Bool) (hh : highSize high = r) :
    (∑ i : Fin m, if high i = true then q + 1 else q) = m * q + r := by
  rw [sum_high_low, hh]
  have hs := low_high_sizes high
  rw [hh] at hs
  have hl : lowSize high = m - r := by omega
  rw [hl]
  have hsub : (m - r) + r = m := Nat.sub_add_cancel (by omega)
  calc
    r * (q + 1) + (m - r) * q = ((m - r) + r) * q + r := by ring
    _ = m * q + r := by rw [hsub]

end DegreeSix.GeneralTensor
