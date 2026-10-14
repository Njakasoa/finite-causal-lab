import DegreeSix.GeneralTensorGHIntegerMinimum
import DegreeSix.GeneralCPBinary
import DegreeSix.GeneralTensorGHStabilization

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

/-- Round any balanced two-layer real reference, even when its four
individual layer degrees are fractional.  The error bound depends only
on the finite cell format, not on q. -/
theorem round_two_layer_reference {m T r q k a b : ℕ}
    (hT : 0 < T) (high : Fin m → Bool) (hh : highSize high = r)
    (C : RealTensor m T) (hC : ∀ e, 0 ≤ C e)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0)
    (hmargin : ∀ t i, margin C t i =
      (((if high i = true then q + 1 else q) : ℕ) : ℝ))
    (hmass0 : layerMass C high k = (a : ℝ))
    (hmass1 : layerMass C high (k + 1) = (b : ℝ))
    (hsum : a + b = m * q + r)
    (hinc : k * a + (k + 1) * b = T * r * (q + 1)) :
    ∃ A : IntegerTensor m T,
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ k →
        highCount high e ≠ k + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) := by
  classical
  let B : IntegerTensor m T := floorTensor C
  have hfloor (e : Cell m T) : (B e : ℝ) ≤ C e ∧ C e < (B e : ℝ) + 1 :=
    floor_tensor_bounds C hC e
  have hBsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → B e = 0 := by
    intro e hk hk1
    simp [B, floorTensor, hsupport e hk hk1]
  have hBmargin (t : Fin T) (i : Fin m) :
      DegreeSix.GeneralCP.tensorMargin B t i ≤
        (if high i = true then q + 1 else q) := by
    have h := natural_margin_le_of_pointwise B C (fun e => (hfloor e).1) t i
    rw [hmargin t i] at h
    exact_mod_cast h
  have hBmass0 : naturalLayerMass B high k ≤ a := by
    have h := natural_layer_mass_le_of_pointwise B C
      (fun e => (hfloor e).1) high k
    rw [hmass0] at h
    exact_mod_cast h
  have hBmass1 : naturalLayerMass B high (k + 1) ≤ b := by
    have h := natural_layer_mass_le_of_pointwise B C
      (fun e => (hfloor e).1) high (k + 1)
    rw [hmass1] at h
    exact_mod_cast h
  let R₀ := a - naturalLayerMass B high k
  let R₁ := b - naturalLayerMass B high (k + 1)
  have hR₀ : naturalLayerMass B high k + R₀ = a :=
    Nat.add_sub_of_le hBmass0
  have hR₁ : naturalLayerMass B high (k + 1) + R₁ = b :=
    Nat.add_sub_of_le hBmass1
  have haccount := natural_two_layer_accounting B high hBsupport
  have hBmass : DegreeSix.GeneralCP.tensorMass B + (R₀ + R₁) = m * q + r := by
    omega
  let d : Fin T → Fin m → ℕ := fun t i =>
    (if high i = true then q + 1 else q) -
      DegreeSix.GeneralCP.tensorMargin B t i
  have hdadd (t : Fin T) (i : Fin m) :
      DegreeSix.GeneralCP.tensorMargin B t i + d t i =
        (if high i = true then q + 1 else q) := by
    exact Nat.add_sub_of_le (hBmargin t i)
  have hdrow (t : Fin T) : (∑ i, d t i) = R₀ + R₁ := by
    have hsumrow : (∑ i, DegreeSix.GeneralCP.tensorMargin B t i) +
        (∑ i, d t i) = m * q + r := by
      rw [← Finset.sum_add_distrib]
      calc
        (∑ i : Fin m, (DegreeSix.GeneralCP.tensorMargin B t i + d t i)) =
            ∑ i : Fin m, if high i = true then q + 1 else q := by
              apply Finset.sum_congr rfl
              intro i _
              exact hdadd t i
        _ = m * q + r := target_margin_sum high hh
    rw [DegreeSix.GeneralCP.tensor_margin_sum] at hsumrow
    omega
  have hdmoment : (∑ t, ∑ i,
      if sideOfHigh (T := T) high t i = 1 then d t i else 0) =
      k * R₀ + (k + 1) * R₁ := by
    let target : Fin T → Fin m → ℕ := fun _ i =>
      if high i = true then q + 1 else q
    have hmomentadd :
        DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
          (DegreeSix.GeneralCP.tensorMargin B) +
        DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high) d =
        DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high) target := by
      unfold DegreeSix.GeneralCP.highMoment
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro t _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      by_cases hi : sideOfHigh (T := T) high t i = 1
      · simpa [hi] using hdadd t i
      · simp [hi]
    have htarget : DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
        target = T * r * (q + 1) := by
      change DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
        (fun _ i => if high i = true then q + 1 else q) = _
      rw [high_moment_constant, hh]
    change DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high) d = _
    rw [haccount.2, htarget] at hmomentadd
    have hmul0 := congrArg (fun x : ℕ => k * x) hR₀
    have hmul1 := congrArg (fun x : ℕ => (k + 1) * x) hR₁
    nlinarith
  have hBsupport' : ∀ e,
      DegreeSix.GeneralCP.highWeight (sideOfHigh (T := T) high) e ≠ k →
      DegreeSix.GeneralCP.highWeight (sideOfHigh (T := T) high) e ≠ k + 1 →
      B e = 0 := by
    intro e hk hk1
    apply hBsupport e
    · simpa only [high_weight_eq_count] using hk
    · simpa only [high_weight_eq_count] using hk1
  obtain ⟨A, hA, hAmargin, hAsupport, hAdist⟩ :=
    complete_mixed_residual (sideOfHigh high) B C d hBsupport'
      hdrow hdmoment hBmass
      (by intro t i; simpa [sideOfHigh] using hdadd t i) hfloor
  have hCmass : mass C = ((m * q + r : ℕ) : ℝ) := by
    let t₀ : Fin T := ⟨0, hT⟩
    rw [← sum_margins C t₀]
    calc
      (∑ i, margin C t₀ i) =
          ∑ i, (((if high i = true then q + 1 else q) : ℕ) : ℝ) := by
            apply Finset.sum_congr rfl
            intro i _
            exact hmargin t₀ i
      _ = ((m * q + r : ℕ) : ℝ) := by
        rw [← Nat.cast_sum]
        exact_mod_cast target_margin_sum high hh
  have hRbound : R₀ + R₁ ≤ Fintype.card (Cell m T) := by
    have hmassR : ((R₀ + R₁ : ℕ) : ℝ) =
        ∑ e, (C e - (B e : ℝ)) := by
      rw [Finset.sum_sub_distrib]
      have hBcast : (DegreeSix.GeneralCP.tensorMass B : ℝ) =
          ∑ e, (B e : ℝ) := by simp [DegreeSix.GeneralCP.tensorMass]
      have hmassR' : (DegreeSix.GeneralCP.tensorMass B : ℝ) +
          ((R₀ + R₁ : ℕ) : ℝ) = ((m * q + r : ℕ) : ℝ) := by
        exact_mod_cast hBmass
      unfold mass at hCmass
      linarith [hBcast, hmassR']
    have hle : ((R₀ + R₁ : ℕ) : ℝ) ≤
        (Fintype.card (Cell m T) : ℝ) := by
      rw [hmassR]
      calc
        (∑ e, (C e - (B e : ℝ))) ≤ ∑ _e : Cell m T, (1 : ℝ) := by
          apply Finset.sum_le_sum
          intro e _
          linarith [(hfloor e).2]
        _ = (Fintype.card (Cell m T) : ℝ) := by simp
    exact_mod_cast hle
  refine ⟨A, hA, ?_, ?_, ?_⟩
  · intro t i
    by_cases hi : high i = true
    · simpa [sideOfHigh, hi] using hAmargin t i
    · simpa [sideOfHigh, hi] using hAmargin t i
  · intro e hk hk1
    apply hAsupport e
    · simpa only [high_weight_eq_count] using hk
    · simpa only [high_weight_eq_count] using hk1
  · intro e
    exact (hAdist e).trans (by exact_mod_cast Nat.add_le_add_right hRbound 1)

/-- Every finite GH profile has an actual natural-cell competitor with
exact high/low margins, adjacent-layer support, and cellwise error bounded
independently of q from a balanced real GH reference.  No GH.5 divisibility
is assumed. -/
theorem finite_gh_bounded_integer_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) := by
  obtain ⟨high, z, C, hh, _, hz, _, hC, hs, ha, hb, hmargin, hnorm⟩ :=
    finite_gh_cp_reference hm hT hq hr hrm
  have hmarginNat : ∀ t i, margin C t i =
      (((if high i = true then q + 1 else q) : ℕ) : ℝ) := by
    intro t i
    rw [hmargin t i]
    by_cases hi : high i = true <;> simp [hi]
  have hsum : finiteGHA m T r q + finiteGHB m T r q = m * q + r := by
    simpa [finiteGHN] using
      (finite_gh_mass_sum (T := T) (r := r)
        (by omega : 0 < m) (by omega : 0 < q))
  have hinc : finiteGHK m T r q * finiteGHA m T r q +
      (finiteGHK m T r q + 1) * finiteGHB m T r q =
        T * r * (q + 1) := by
    simpa [finiteGHH, mul_assoc] using
      (finite_gh_high_incidence (T := T) (r := r)
        (by omega : 0 < m) (by omega : 0 < q))
  obtain ⟨A, hA, hAmargin, hAsupport, hAdist⟩ :=
    round_two_layer_reference (by omega : 0 < T) high hh C hC hs
      hmarginNat ha hb hsum hinc
  have hCmem : C ∈ relaxedDomain m T q r :=
    two_level_margins_mem_relaxed (by omega : 0 < T) hrm
      high hh C hC hmargin
  have hnorm' : norm C = finiteGHScalar m T r q z := by
    simpa only [finiteGHScalar, DegreeSix.GeneralPopulation.IG.lowSize] using hnorm
  have hsumR : (finiteGHA m T r q : ℝ) +
      (finiteGHB m T r q : ℝ) = ((m * q + r : ℕ) : ℝ) := by
    exact_mod_cast hsum
  have hincR : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        ((T * r * (q + 1) : ℕ) : ℝ) := by
    exact_mod_cast hinc
  have hminOn : IsMinOn norm (relaxedDomain m T q r) C := by
    intro D hD
    obtain ⟨hD0, hDmass, hDint⟩ :=
      (relaxed_iff_integer_margins m T q r D).mp hD
    change norm C ≤ norm D
    rw [hnorm']
    exact integral_margins_scalar_lower (by omega : 0 < m)
      (by omega : 0 < T) hrm.le D hD0 hDint hDmass
      (finiteGHK m T r q) (finiteGHA m T r q : ℝ)
      (finiteGHB m T r q : ℝ) hsumR hincR hz.le
  have hmin : norm C = relaxedMinimum m T q r := by
    obtain ⟨D, hD, _, hDvalue⟩ :=
      relaxed_minimum_attained (by omega : 0 < m) (by omega : 0 < T)
    exact le_antisymm (by rw [hDvalue]; exact hminOn hD)
      (relaxed_minimum_le (by omega : 0 < m) (by omega : 0 < T) hCmem)
  exact ⟨high, C, A, hh, hCmem, hmin, hA, hAmargin, hAsupport, hAdist⟩

/-- A prescribed cell can be forced into an otherwise arbitrary CP layer
realization by subtracting its incidences from the degree table first.
The resulting witness remains a genuine natural tensor. -/
theorem layer_realizable_with_forced_cell {m T N j L : ℕ}
    (side : Fin T → Fin m → Fin 2) (d : Fin T → Fin m → ℕ)
    (e₀ : Cell m T)
    (hrow : ∀ t, (∑ i, d t i) = N)
    (hMoment : DegreeSix.GeneralCP.highMoment side d = j * N)
    (he : DegreeSix.GeneralCP.highWeight side e₀ = j)
    (hL : L ≤ N)
    (hdegree : ∀ t, L ≤ d t (e₀ t)) :
    ∃ A : IntegerTensor m T,
      DegreeSix.GeneralCP.tensorMass A = N ∧
      DegreeSix.GeneralCP.layerSupported side j A ∧
      DegreeSix.GeneralCP.tensorMargin A = d ∧
      L ≤ A e₀ := by
  classical
  let P : IntegerTensor m T := fun e => if e = e₀ then L else 0
  have hPmass : DegreeSix.GeneralCP.tensorMass P = L := by
    simp [DegreeSix.GeneralCP.tensorMass, P]
  have hPmargin (t : Fin T) (i : Fin m) :
      DegreeSix.GeneralCP.tensorMargin P t i = if e₀ t = i then L else 0 := by
    unfold DegreeSix.GeneralCP.tensorMargin
    calc
      (∑ e : Cell m T, if e t = i then P e else 0) =
          ∑ e : Cell m T, if e = e₀ then (if e₀ t = i then L else 0) else 0 := by
            apply Finset.sum_congr rfl
            intro e _
            by_cases he : e = e₀ <;> simp [P, he]
      _ = _ := by simp
  have hPsupport : DegreeSix.GeneralCP.layerSupported side j P := by
    intro e he'
    by_cases hee : e = e₀
    · exact False.elim (he' (hee ▸ he))
    · simp [P, hee]
  have hPdegree (t : Fin T) (i : Fin m) :
      DegreeSix.GeneralCP.tensorMargin P t i ≤ d t i := by
    rw [hPmargin]
    by_cases hi : e₀ t = i
    · simpa [hi] using hdegree t
    · simp [hi]
  let d' : Fin T → Fin m → ℕ := fun t i =>
    d t i - DegreeSix.GeneralCP.tensorMargin P t i
  have hdadd (t : Fin T) (i : Fin m) :
      d' t i + DegreeSix.GeneralCP.tensorMargin P t i = d t i :=
    Nat.sub_add_cancel (hPdegree t i)
  have hrow' (t : Fin T) : (∑ i, d' t i) = N - L := by
    have hsum : (∑ i, d' t i) +
        (∑ i, DegreeSix.GeneralCP.tensorMargin P t i) = N := by
      rw [← Finset.sum_add_distrib]
      calc
        (∑ i : Fin m, (d' t i + DegreeSix.GeneralCP.tensorMargin P t i)) =
            ∑ i, d t i := by
              apply Finset.sum_congr rfl
              intro i _
              exact hdadd t i
        _ = N := hrow t
    rw [DegreeSix.GeneralCP.tensor_margin_sum, hPmass] at hsum
    omega
  have hMoment' : DegreeSix.GeneralCP.highMoment side d' = j * (N - L) := by
    have hsum : DegreeSix.GeneralCP.highMoment side d' +
        DegreeSix.GeneralCP.highMoment side (DegreeSix.GeneralCP.tensorMargin P) =
          DegreeSix.GeneralCP.highMoment side d := by
      unfold DegreeSix.GeneralCP.highMoment
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro t _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      by_cases hi : side t i = 1
      · simpa [hi] using hdadd t i
      · simp [hi]
    rw [DegreeSix.GeneralCP.supported_high_moment side j P hPsupport,
      hPmass, hMoment] at hsum
    have hNL : N - L + L = N := Nat.sub_add_cancel hL
    have hmul := congrArg (fun x : ℕ => j * x) hNL
    nlinarith [hmul]
  obtain ⟨D, hDmass, hDsupport, hDdegree⟩ :=
    (DegreeSix.GeneralCP.layer_realizable_iff (N - L) j side d').mpr
      ⟨hrow', hMoment'⟩
  let A : IntegerTensor m T := P + D
  refine ⟨A, ?_, ?_, ?_, ?_⟩
  · have hadd : DegreeSix.GeneralCP.tensorMass A =
        DegreeSix.GeneralCP.tensorMass P + DegreeSix.GeneralCP.tensorMass D := by
      simp [DegreeSix.GeneralCP.tensorMass, A, Finset.sum_add_distrib]
    rw [hadd, hPmass, hDmass]
    omega
  · intro e he'
    have hp := hPsupport e he'
    have hd := hDsupport e he'
    simp [A, hp, hd]
  · funext t i
    rw [show DegreeSix.GeneralCP.tensorMargin A t i =
        DegreeSix.GeneralCP.tensorMargin P t i +
          DegreeSix.GeneralCP.tensorMargin D t i from
        DegreeSix.GeneralCP.tensor_margin_add P D t i]
    rw [congrFun (congrFun hDdegree t) i]
    exact (Nat.add_comm _ _).trans (hdadd t i)
  · simp [A, P]

/-- Averaging over all cells of one layer yields a natural numerator with
the original degree table multiplied by the layer size, and a uniform
positive lower bound on every active cell.  This replaces a separate
closed formula for the number of cells in each GH layer. -/
theorem complete_layer_numerator_exists {m T N j L : ℕ}
    (side : Fin T → Fin m → Fin 2) (d : Fin T → Fin m → ℕ)
    (hrow : ∀ t, (∑ i, d t i) = N)
    (hMoment : DegreeSix.GeneralCP.highMoment side d = j * N)
    (hL : L ≤ N)
    (hdegree : ∀ e : Cell m T,
      DegreeSix.GeneralCP.highWeight side e = j →
        ∀ t, L ≤ d t (e t)) :
    let s : Finset (Cell m T) :=
      Finset.univ.filter (fun e => DegreeSix.GeneralCP.highWeight side e = j)
    ∃ P : IntegerTensor m T,
      DegreeSix.GeneralCP.tensorMass P = s.card * N ∧
      DegreeSix.GeneralCP.layerSupported side j P ∧
      (∀ t i, DegreeSix.GeneralCP.tensorMargin P t i = s.card * d t i) ∧
      (∀ e ∈ s, L ≤ P e) := by
  classical
  let s : Finset (Cell m T) :=
    Finset.univ.filter (fun e => DegreeSix.GeneralCP.highWeight side e = j)
  have hex (e : s) : ∃ A : IntegerTensor m T,
      DegreeSix.GeneralCP.tensorMass A = N ∧
      DegreeSix.GeneralCP.layerSupported side j A ∧
      DegreeSix.GeneralCP.tensorMargin A = d ∧ L ≤ A e.1 := by
    have he : DegreeSix.GeneralCP.highWeight side e.1 = j :=
      (Finset.mem_filter.mp e.2).2
    exact layer_realizable_with_forced_cell side d e.1 hrow hMoment
      he hL (hdegree e.1 he)
  let W : s → IntegerTensor m T := fun e => Classical.choose (hex e)
  have hW (e : s) :
      DegreeSix.GeneralCP.tensorMass (W e) = N ∧
      DegreeSix.GeneralCP.layerSupported side j (W e) ∧
      DegreeSix.GeneralCP.tensorMargin (W e) = d ∧
      L ≤ (W e) e.1 := Classical.choose_spec (hex e)
  let P : IntegerTensor m T := fun x => ∑ e : s, W e x
  refine ⟨P, ?_, ?_, ?_, ?_⟩
  · unfold DegreeSix.GeneralCP.tensorMass P
    rw [Finset.sum_comm]
    calc
      (∑ e : s, ∑ x : Cell m T, W e x) =
          ∑ e : s, DegreeSix.GeneralCP.tensorMass (W e) := by rfl
      _ = ∑ _e : s, N := by
        apply Finset.sum_congr rfl
        intro e _
        exact (hW e).1
      _ = s.card * N := by simp
  · intro x hx
    unfold P
    apply Finset.sum_eq_zero
    intro e _
    exact (hW e).2.1 x hx
  · intro t i
    unfold DegreeSix.GeneralCP.tensorMargin P
    have hterm (e : s) :
        (∑ x : Cell m T, if x t = i then W e x else 0) = d t i := by
      exact congrFun (congrFun (hW e).2.2.1 t) i
    calc
      (∑ x : Cell m T, if x t = i then (∑ e : s, W e x) else 0) =
          ∑ x : Cell m T, ∑ e : s, if x t = i then W e x else 0 := by
            apply Finset.sum_congr rfl
            intro x _
            by_cases hx : x t = i <;> simp [hx]
      _ = ∑ e : s, ∑ x : Cell m T, if x t = i then W e x else 0 := by
        rw [Finset.sum_comm]
      _ = ∑ _e : s, d t i := by
        apply Finset.sum_congr rfl
        intro e _
        exact hterm e
      _ = s.card * d t i := by simp
  · intro e he
    unfold P
    let e' : s := ⟨e, he⟩
    have hle : W e' e ≤ ∑ x : s, W x e :=
      Finset.single_le_sum (s := Finset.univ) (f := fun x : s => W x e)
        (fun _ _ => Nat.zero_le _) (Finset.mem_univ e')
    exact (hW e').2.2.2.trans hle

theorem layer_cells_card_pos_of_realizable {m T N j : ℕ}
    (side : Fin T → Fin m → Fin 2) (d : Fin T → Fin m → ℕ)
    (hN : 0 < N)
    (hrow : ∀ t, (∑ i, d t i) = N)
    (hMoment : DegreeSix.GeneralCP.highMoment side d = j * N) :
    0 < (Finset.univ.filter
      (fun e : Cell m T => DegreeSix.GeneralCP.highWeight side e = j)).card := by
  classical
  obtain ⟨A, hmass, hs, _⟩ :=
    (DegreeSix.GeneralCP.layer_realizable_iff N j side d).mpr
      ⟨hrow, hMoment⟩
  let s : Finset (Cell m T) :=
    Finset.univ.filter (fun e => DegreeSix.GeneralCP.highWeight side e = j)
  by_contra hn
  change ¬ 0 < s.card at hn
  have hzero : s = ∅ := Finset.card_eq_zero.mp (by omega : s.card = 0)
  have hAzero (e : Cell m T) : A e = 0 := by
    apply hs e
    intro he
    have hem : e ∈ s := by simp [s, he]
    simp [hzero] at hem
  have hmass0 : DegreeSix.GeneralCP.tensorMass A = 0 := by
    simp [DegreeSix.GeneralCP.tensorMass, hAzero]
  omega

/-- An averaged complete layer has exactly the original mass and degree
table after dividing by its finite cell count.  Every active cell has
the explicit positive lower bound L/M. -/
theorem complete_layer_real_reference {m T N j L : ℕ}
    (side : Fin T → Fin m → Fin 2) (d : Fin T → Fin m → ℕ)
    (hN : 0 < N)
    (hrow : ∀ t, (∑ i, d t i) = N)
    (hMoment : DegreeSix.GeneralCP.highMoment side d = j * N)
    (hL : L ≤ N)
    (hdegree : ∀ e : Cell m T,
      DegreeSix.GeneralCP.highWeight side e = j →
        ∀ t, L ≤ d t (e t)) :
    let M := (Finset.univ.filter
      (fun e : Cell m T => DegreeSix.GeneralCP.highWeight side e = j)).card
    ∃ C : RealTensor m T,
      (∀ e, 0 ≤ C e) ∧
      mass C = (N : ℝ) ∧
      (∀ t i, margin C t i = (d t i : ℝ)) ∧
      (∀ e, DegreeSix.GeneralCP.highWeight side e ≠ j → C e = 0) ∧
      (∀ e, DegreeSix.GeneralCP.highWeight side e = j →
        (L : ℝ) / (M : ℝ) ≤ C e) := by
  classical
  let s : Finset (Cell m T) :=
    Finset.univ.filter (fun e => DegreeSix.GeneralCP.highWeight side e = j)
  have hM : 0 < s.card := layer_cells_card_pos_of_realizable side d hN hrow hMoment
  have hMreal : (s.card : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hM
  obtain ⟨P, hPmass, hPsupport, hPmargin, hPcell⟩ :=
    complete_layer_numerator_exists side d hrow hMoment hL hdegree
  change DegreeSix.GeneralCP.tensorMass P = s.card * N at hPmass
  change ∀ t i, DegreeSix.GeneralCP.tensorMargin P t i =
    s.card * d t i at hPmargin
  change ∀ e, e ∈ s → L ≤ P e at hPcell
  let C : RealTensor m T := fun e => (P e : ℝ) / (s.card : ℝ)
  refine ⟨C, ?_, ?_, ?_, ?_, ?_⟩
  · intro e
    exact div_nonneg (Nat.cast_nonneg _) (by exact_mod_cast hM.le)
  · unfold mass C
    rw [← Finset.sum_div]
    have hcast : (∑ e : Cell m T, (P e : ℝ)) =
        ((DegreeSix.GeneralCP.tensorMass P : ℕ) : ℝ) := by
      simp [DegreeSix.GeneralCP.tensorMass]
    rw [hcast, hPmass]
    push_cast
    field_simp
  · intro t i
    unfold margin C
    have hsum : (∑ e : Cell m T,
        if e t = i then (P e : ℝ) / (s.card : ℝ) else 0) =
        (∑ e : Cell m T, if e t = i then (P e : ℝ) else 0) /
          (s.card : ℝ) := by
      rw [Finset.sum_div]
      apply Finset.sum_congr rfl
      intro e _
      by_cases he : e t = i <;> simp [he]
    rw [hsum]
    have hcast : (∑ e : Cell m T, if e t = i then (P e : ℝ) else 0) =
        (DegreeSix.GeneralCP.tensorMargin P t i : ℝ) := by
      simp [DegreeSix.GeneralCP.tensorMargin]
    rw [hcast, hPmargin]
    push_cast
    field_simp
  · intro e he
    simp [C, hPsupport e he]
  · intro e he
    have hem : e ∈ s := by simp [s, he]
    have hle : (L : ℝ) ≤ (P e : ℝ) := by exact_mod_cast hPcell e hem
    exact div_le_div_of_nonneg_right hle (by exact_mod_cast hM.le)

private theorem high_count_pos_at_high {m T : ℕ}
    (high : Fin m → Bool) (e : Cell m T) (t : Fin T)
    (ht : high (e t) = true) : 0 < highCount high e := by
  unfold highCount
  apply Finset.card_pos.mpr
  exact ⟨t, by simp [ht]⟩

private theorem high_count_lt_at_low {m T : ℕ}
    (high : Fin m → Bool) (e : Cell m T) (t : Fin T)
    (ht : high (e t) ≠ true) : highCount high e < T := by
  let s : Finset (Fin T) := Finset.univ.filter (fun u => high (e u) = true)
  have hs : s ⊂ Finset.univ := by
    apply Finset.ssubset_iff_subset_ne.mpr
    refine ⟨Finset.filter_subset _ _, ?_⟩
    intro heq
    have hmem : t ∈ s := heq ▸ Finset.mem_univ t
    exact ht ((Finset.mem_filter.mp hmem).2)
  have hcard := Finset.card_lt_card hs
  simpa [highCount, s] using hcard

private theorem lower_gh_degree_active {m T k a : ℕ}
    (high : Fin m → Bool) (hl : 0 < lowSize high)
    (hr : 0 < highSize high) (hk : k < T)
    (e : Cell m T) (he : highCount high e = k) (t : Fin T) :
    a ≤ lowerLayerDegrees (T := T) high k a t (e t) := by
  by_cases ht : high (e t) = true
  · have hkpos : 0 < k := by
      rw [← he]
      exact high_count_pos_at_high high e t ht
    have hfac : 0 < lowSize high * k := Nat.mul_pos hl hkpos
    simp only [lowerLayerDegrees, ite_eq_left ht]
    nlinarith [Nat.le_mul_of_pos_right a hfac]
  · have hlt := high_count_lt_at_low high e t ht
    have hrem : 0 < T - k := by omega
    have hfac : 0 < highSize high * (T - k) := Nat.mul_pos hr hrem
    simp only [lowerLayerDegrees, ite_eq_right ht]
    nlinarith [Nat.le_mul_of_pos_right a hfac]

private theorem upper_gh_degree_active {m T k b : ℕ}
    (high : Fin m → Bool) (hl : 0 < lowSize high)
    (hr : 0 < highSize high) (_hk : k < T)
    (e : Cell m T) (he : highCount high e = k + 1) (t : Fin T) :
    b ≤ upperLayerDegrees (T := T) high k b t (e t) := by
  by_cases ht : high (e t) = true
  · have hfac : 0 < lowSize high * (k + 1) :=
      Nat.mul_pos hl (by omega)
    simp only [upperLayerDegrees, ite_eq_left ht]
    nlinarith [Nat.le_mul_of_pos_right b hfac]
  · have hlt := high_count_lt_at_low high e t ht
    have hrem : 0 < T - (k + 1) := by omega
    have hfac : 0 < highSize high * (T - (k + 1)) := Nat.mul_pos hr hrem
    simp only [upperLayerDegrees, ite_eq_right ht]
    nlinarith [Nat.le_mul_of_pos_right b hfac]

/-- The lower GH layer has an exact scaled degree table and a real
realization positive in every cell of that layer.  The lower bound is
stated before division by the common CP scale. -/
theorem complete_lower_gh_layer_reference {m T k a b : ℕ}
    (high : Fin m → Bool) (hT : 0 < T)
    (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (hk : k < T) (ha : 0 < a) :
    let S := cpScale T high
    let M := (Finset.univ.filter
      (fun e : Cell m T => highCount high e = k)).card
    ∃ C : RealTensor m T,
      (∀ e, 0 ≤ C e) ∧
      mass C = ((S * a : ℕ) : ℝ) ∧
      (∀ t i, margin C t i = (lowerLayerDegrees high k a t i : ℝ)) ∧
      (∀ e, highCount high e ≠ k → C e = 0) ∧
      (∀ e, highCount high e = k → (a : ℝ) / (M : ℝ) ≤ C e) := by
  classical
  let S := cpScale T high
  have hS : 0 < S := by dsimp [S, cpScale]; positivity
  obtain ⟨A0, A1, hm0, _, hs0, _, hd0, _⟩ :=
    exists_scaled_two_layers high k hk a b
  have hrow (t : Fin T) :
      (∑ i, lowerLayerDegrees high k a t i) = S * a := by
    have h := DegreeSix.GeneralCP.tensor_margin_sum A0 t
    rw [hm0] at h
    simpa only [← congrFun (congrFun hd0 t)] using h
  have hmoment : DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (lowerLayerDegrees high k a) = k * (S * a) := by
    rw [← hd0]
    rw [DegreeSix.GeneralCP.supported_high_moment
      (sideOfHigh (T := T) high) k A0 hs0, hm0]
  have hL : a ≤ S * a := by
    calc
      a ≤ a * S := Nat.le_mul_of_pos_right a hS
      _ = S * a := Nat.mul_comm _ _
  have hdegree : ∀ e : Cell m T,
      DegreeSix.GeneralCP.highWeight (sideOfHigh high) e = k →
        ∀ t, a ≤ lowerLayerDegrees high k a t (e t) := by
    intro e he t
    apply lower_gh_degree_active high hl hr hk e
    simpa only [high_weight_eq_count] using he
  obtain ⟨C, hC, hmass, hmargin, hsupport, hcell⟩ :=
    complete_layer_real_reference (sideOfHigh high)
      (lowerLayerDegrees high k a) (Nat.mul_pos hS ha)
      hrow hmoment hL hdegree
  refine ⟨C, hC, hmass, hmargin, ?_, ?_⟩
  · intro e he
    apply hsupport e
    simpa only [high_weight_eq_count] using he
  · intro e he
    have h := hcell e (by simpa only [high_weight_eq_count] using he)
    simpa only [high_weight_eq_count] using h

/-- The upper GH layer admits the same complete-support construction
whenever its finite mass is nonzero. -/
theorem complete_upper_gh_layer_reference {m T k a b : ℕ}
    (high : Fin m → Bool) (hT : 0 < T)
    (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (hk : k < T) (hb : 0 < b) :
    let S := cpScale T high
    let M := (Finset.univ.filter
      (fun e : Cell m T => highCount high e = k + 1)).card
    ∃ C : RealTensor m T,
      (∀ e, 0 ≤ C e) ∧
      mass C = ((S * b : ℕ) : ℝ) ∧
      (∀ t i, margin C t i = (upperLayerDegrees high k b t i : ℝ)) ∧
      (∀ e, highCount high e ≠ k + 1 → C e = 0) ∧
      (∀ e, highCount high e = k + 1 → (b : ℝ) / (M : ℝ) ≤ C e) := by
  classical
  let S := cpScale T high
  have hS : 0 < S := by dsimp [S, cpScale]; positivity
  obtain ⟨_, A1, _, hm1, _, hs1, _, hd1⟩ :=
    exists_scaled_two_layers high k hk a b
  have hrow (t : Fin T) :
      (∑ i, upperLayerDegrees high k b t i) = S * b := by
    have h := DegreeSix.GeneralCP.tensor_margin_sum A1 t
    rw [hm1] at h
    simpa only [← congrFun (congrFun hd1 t)] using h
  have hmoment : DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (upperLayerDegrees high k b) = (k + 1) * (S * b) := by
    rw [← hd1]
    rw [DegreeSix.GeneralCP.supported_high_moment
      (sideOfHigh (T := T) high) (k + 1) A1 hs1, hm1]
  have hL : b ≤ S * b := by
    calc
      b ≤ b * S := Nat.le_mul_of_pos_right b hS
      _ = S * b := Nat.mul_comm _ _
  have hdegree : ∀ e : Cell m T,
      DegreeSix.GeneralCP.highWeight (sideOfHigh high) e = k + 1 →
        ∀ t, b ≤ upperLayerDegrees high k b t (e t) := by
    intro e he t
    apply upper_gh_degree_active high hl hr hk e
    simpa only [high_weight_eq_count] using he
  obtain ⟨C, hC, hmass, hmargin, hsupport, hcell⟩ :=
    complete_layer_real_reference (sideOfHigh high)
      (upperLayerDegrees high k b) (Nat.mul_pos hS hb)
      hrow hmoment hL hdegree
  refine ⟨C, hC, hmass, hmargin, ?_, ?_⟩
  · intro e he
    apply hsupport e
    simpa only [high_weight_eq_count] using he
  · intro e he
    have h := hcell e (by simpa only [high_weight_eq_count] using he)
    simpa only [high_weight_eq_count] using h

private def scaledRealLayer {m T : ℕ} (S : ℕ)
    (C : RealTensor m T) : RealTensor m T :=
  fun e => C e / (S : ℝ)

private theorem layer_mass_scaled_real {m T : ℕ}
    (high : Fin m → Bool) (j S : ℕ) (C : RealTensor m T)
    (hs : ∀ e, highCount high e ≠ j → C e = 0) :
    layerMass (scaledRealLayer S C) high j = mass C / (S : ℝ) := by
  unfold layerMass scaledRealLayer mass
  rw [Finset.sum_filter]
  have hsum : (∑ e : Cell m T,
      if highCount high e = j then C e / (S : ℝ) else 0) =
      ∑ e, C e / (S : ℝ) := by
    apply Finset.sum_congr rfl
    intro e _
    by_cases he : highCount high e = j
    · simp [he]
    · simp [he, hs e he]
  rw [hsum, Finset.sum_div]

private theorem layer_mass_scaled_real_other {m T : ℕ}
    (high : Fin m → Bool) (j j' S : ℕ) (hjj' : j ≠ j')
    (C : RealTensor m T)
    (hs : ∀ e, highCount high e ≠ j' → C e = 0) :
    layerMass (scaledRealLayer S C) high j = 0 := by
  unfold layerMass scaledRealLayer
  apply Finset.sum_eq_zero
  intro e he
  have hj : highCount high e = j := (Finset.mem_filter.mp he).2
  rw [hs e (by omega)]
  simp

private theorem layer_margin_scaled_real {m T : ℕ}
    (high : Fin m → Bool) (j S : ℕ) (C : RealTensor m T)
    (hs : ∀ e, highCount high e ≠ j → C e = 0)
    (t : Fin T) (i : Fin m) :
    layerMargin (scaledRealLayer S C) high j t i =
      margin C t i / (S : ℝ) := by
  let B : RealTensor m T := fun e => if e t = i then C e else 0
  have hB : ∀ e, highCount high e ≠ j → B e = 0 := by
    intro e he
    simp [B, hs e he]
  have hfun : (fun e : Cell m T =>
      if e t = i then scaledRealLayer S C e else 0) =
      scaledRealLayer S B := by
    funext e
    by_cases he : e t = i <;> simp [scaledRealLayer, B, he]
  unfold layerMargin
  rw [hfun]
  simpa [B, margin, mass] using layer_mass_scaled_real high j S B hB

private theorem layer_margin_scaled_real_other {m T : ℕ}
    (high : Fin m → Bool) (j j' S : ℕ) (hjj' : j ≠ j')
    (C : RealTensor m T)
    (hs : ∀ e, highCount high e ≠ j' → C e = 0)
    (t : Fin T) (i : Fin m) :
    layerMargin (scaledRealLayer S C) high j t i = 0 := by
  let B : RealTensor m T := fun e => if e t = i then C e else 0
  have hB : ∀ e, highCount high e ≠ j' → B e = 0 := by
    intro e he
    simp [B, hs e he]
  have hfun : (fun e : Cell m T =>
      if e t = i then scaledRealLayer S C e else 0) =
      scaledRealLayer S B := by
    funext e
    by_cases he : e t = i <;> simp [scaledRealLayer, B, he]
  unfold layerMargin
  rw [hfun]
  exact layer_mass_scaled_real_other high j j' S hjj' B hB

/-- Replace the lower layer of a GH reference by a complete-support
realization with the same exact degree table.  The upper layer remains a
genuine CP realization; it can have zero mass. -/
theorem complete_lower_gh_two_layer_reference {m T k a b : ℕ}
    (high : Fin m → Bool) (hT : 0 < T)
    (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (hk : k < T) (ha : 0 < a) :
    let S := cpScale T high
    let M := (Finset.univ.filter
      (fun e : Cell m T => highCount high e = k)).card
    ∃ C : RealTensor m T,
      (∀ e, 0 ≤ C e) ∧
      (∀ e, highCount high e ≠ k →
        highCount high e ≠ k + 1 → C e = 0) ∧
      layerMass C high k = (a : ℝ) ∧
      layerMass C high (k + 1) = (b : ℝ) ∧
      (∀ t i, high i ≠ true →
        layerMargin C high k t i =
          ((T : ℝ) - (k : ℝ)) * (a : ℝ) /
            ((T : ℝ) * (lowSize high : ℝ))) ∧
      (∀ t i, high i ≠ true →
        layerMargin C high (k + 1) t i =
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) /
            ((T : ℝ) * (lowSize high : ℝ))) ∧
      (∀ t i, high i = true →
        layerMargin C high k t i =
          (k : ℝ) * (a : ℝ) / ((T : ℝ) * (highSize high : ℝ))) ∧
      (∀ t i, high i = true →
        layerMargin C high (k + 1) t i =
          ((k : ℝ) + 1) * (b : ℝ) /
            ((T : ℝ) * (highSize high : ℝ))) ∧
      (∀ e, highCount high e = k →
        (a : ℝ) / ((M : ℝ) * (S : ℝ)) ≤ C e) := by
  classical
  let S := cpScale T high
  let M := (Finset.univ.filter
    (fun e : Cell m T => highCount high e = k)).card
  have hS : 0 < S := by dsimp [S, cpScale]; positivity
  have hSreal : (S : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hS
  have hTreal : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlreal : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrreal : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  obtain ⟨C0, hC0, hm0, hd0, hs0, hc0⟩ :=
    complete_lower_gh_layer_reference (b := b) high hT hl hr hk ha
  obtain ⟨_, A1, _, hm1, _, hs1, _, hd1⟩ :=
    exists_scaled_two_layers high k hk a b
  change mass C0 = ((S * a : ℕ) : ℝ) at hm0
  change DegreeSix.GeneralCP.tensorMass A1 = S * b at hm1
  have hs1' := cp_supported_high_count high (k + 1) A1 hs1
  let C : RealTensor m T := scaledRealLayer S C0 + scaledNaturalLayer S A1
  refine ⟨C, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro e
    dsimp [C, scaledRealLayer, scaledNaturalLayer]
    exact add_nonneg
      (div_nonneg (hC0 e) (Nat.cast_nonneg S))
      (div_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg S))
  · intro e hk hk1
    simp [C, scaledRealLayer, scaledNaturalLayer, hs0 e hk, hs1' e hk1]
  · change layerMass (scaledRealLayer S C0 + scaledNaturalLayer S A1) high k = _
    rw [layer_mass_add, layer_mass_scaled_real high k S C0 hs0,
      layer_mass_scaled_natural_other high k (k + 1) S (by omega) A1 hs1',
      add_zero, hm0]
    simp only [Nat.cast_mul]
    field_simp
  · change layerMass (scaledRealLayer S C0 + scaledNaturalLayer S A1) high (k + 1) = _
    rw [layer_mass_add,
      layer_mass_scaled_real_other high (k + 1) k S (by omega) C0 hs0,
      layer_mass_scaled_natural high (k + 1) S A1 hs1', zero_add, hm1]
    simp only [Nat.cast_mul]
    field_simp
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledNaturalLayer S A1) high k t i = _
    rw [layer_margin_add, layer_margin_scaled_real high k S C0 hs0 t i,
      layer_margin_scaled_natural_other high k (k + 1) S (by omega) A1 hs1' t i,
      add_zero, hd0 t i]
    simp only [lowerLayerDegrees, ite_eq_right hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul, Nat.cast_sub hk.le]
    field_simp
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledNaturalLayer S A1) high (k + 1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_real_other high (k + 1) k S (by omega) C0 hs0,
      layer_margin_scaled_natural high (k + 1) S A1 hs1' t i,
      zero_add, congrFun (congrFun hd1 t) i]
    simp only [upperLayerDegrees, ite_eq_right hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul, Nat.cast_sub (Nat.succ_le_of_lt hk), Nat.cast_succ]
    field_simp
    ring
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledNaturalLayer S A1) high k t i = _
    rw [layer_margin_add, layer_margin_scaled_real high k S C0 hs0 t i,
      layer_margin_scaled_natural_other high k (k + 1) S (by omega) A1 hs1' t i,
      add_zero, hd0 t i]
    simp only [lowerLayerDegrees, ite_eq_left hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul]
    field_simp
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledNaturalLayer S A1) high (k + 1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_real_other high (k + 1) k S (by omega) C0 hs0,
      layer_margin_scaled_natural high (k + 1) S A1 hs1' t i,
      zero_add, congrFun (congrFun hd1 t) i]
    simp only [upperLayerDegrees, ite_eq_left hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_one]
    field_simp
  · intro e he
    have hraw := hc0 e he
    have hnonneg : 0 ≤ (scaledNaturalLayer S A1 e) := by
      dsimp [scaledNaturalLayer]
      positivity
    change (a : ℝ) / ((M : ℝ) * (S : ℝ)) ≤
      C0 e / (S : ℝ) + scaledNaturalLayer S A1 e
    have hdiv : (a : ℝ) / ((M : ℝ) * (S : ℝ)) ≤ C0 e / (S : ℝ) := by
      calc
        _ = ((a : ℝ) / (M : ℝ)) / (S : ℝ) := by ring
        _ ≤ C0 e / (S : ℝ) :=
          div_le_div_of_nonneg_right hraw (by exact_mod_cast hS.le)
    linarith


/-- Both active GH layers can be made positive throughout when the upper mass is nonzero. -/
theorem complete_both_gh_two_layer_reference {m T k a b : ℕ}
    (high : Fin m → Bool) (hT : 0 < T)
    (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (hk : k < T) (ha : 0 < a) (hb : 0 < b) :
    let S := cpScale T high
    let M := (Finset.univ.filter
      (fun e : Cell m T => highCount high e = k)).card
    let M1 := (Finset.univ.filter
      (fun e : Cell m T => highCount high e = k + 1)).card
    ∃ C : RealTensor m T,
      (∀ e, 0 ≤ C e) ∧
      (∀ e, highCount high e ≠ k →
        highCount high e ≠ k + 1 → C e = 0) ∧
      layerMass C high k = (a : ℝ) ∧
      layerMass C high (k + 1) = (b : ℝ) ∧
      (∀ t i, high i ≠ true →
        layerMargin C high k t i =
          ((T : ℝ) - (k : ℝ)) * (a : ℝ) /
            ((T : ℝ) * (lowSize high : ℝ))) ∧
      (∀ t i, high i ≠ true →
        layerMargin C high (k + 1) t i =
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) /
            ((T : ℝ) * (lowSize high : ℝ))) ∧
      (∀ t i, high i = true →
        layerMargin C high k t i =
          (k : ℝ) * (a : ℝ) / ((T : ℝ) * (highSize high : ℝ))) ∧
      (∀ t i, high i = true →
        layerMargin C high (k + 1) t i =
          ((k : ℝ) + 1) * (b : ℝ) /
            ((T : ℝ) * (highSize high : ℝ))) ∧
      (∀ e, highCount high e = k →
        (a : ℝ) / ((M : ℝ) * (S : ℝ)) ≤ C e) ∧
      (∀ e, highCount high e = k + 1 →
        (b : ℝ) / ((M1 : ℝ) * (S : ℝ)) ≤ C e) := by
  classical
  let S := cpScale T high
  let M := (Finset.univ.filter
    (fun e : Cell m T => highCount high e = k)).card
  let M1 := (Finset.univ.filter
    (fun e : Cell m T => highCount high e = k + 1)).card
  have hS : 0 < S := by dsimp [S, cpScale]; positivity
  have hSreal : (S : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hS
  have hTreal : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlreal : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrreal : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  obtain ⟨C0, hC0, hm0, hd0, hs0, hc0⟩ :=
    complete_lower_gh_layer_reference (b := b) high hT hl hr hk ha
  obtain ⟨C1, hC1, hm1, hd1, hs1, hc1⟩ :=
    complete_upper_gh_layer_reference (a := a) high hT hl hr hk hb
  change mass C0 = ((S * a : ℕ) : ℝ) at hm0
  change mass C1 = ((S * b : ℕ) : ℝ) at hm1
  let C : RealTensor m T := scaledRealLayer S C0 + scaledRealLayer S C1
  refine ⟨C, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro e
    dsimp [C, scaledRealLayer]
    exact add_nonneg
      (div_nonneg (hC0 e) (Nat.cast_nonneg S))
      (div_nonneg (hC1 e) (Nat.cast_nonneg S))
  · intro e hk hk1
    simp [C, scaledRealLayer, hs0 e hk, hs1 e hk1]
  · change layerMass (scaledRealLayer S C0 + scaledRealLayer S C1) high k = _
    rw [layer_mass_add, layer_mass_scaled_real high k S C0 hs0,
      layer_mass_scaled_real_other high k (k + 1) S (by omega) C1 hs1,
      add_zero, hm0]
    simp only [Nat.cast_mul]
    field_simp
  · change layerMass (scaledRealLayer S C0 + scaledRealLayer S C1) high (k + 1) = _
    rw [layer_mass_add,
      layer_mass_scaled_real_other high (k + 1) k S (by omega) C0 hs0,
      layer_mass_scaled_real high (k + 1) S C1 hs1, zero_add, hm1]
    simp only [Nat.cast_mul]
    field_simp
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledRealLayer S C1) high k t i = _
    rw [layer_margin_add, layer_margin_scaled_real high k S C0 hs0 t i,
      layer_margin_scaled_real_other high k (k + 1) S (by omega) C1 hs1 t i,
      add_zero, hd0 t i]
    simp only [lowerLayerDegrees, ite_eq_right hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul, Nat.cast_sub hk.le]
    field_simp
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledRealLayer S C1) high (k + 1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_real_other high (k + 1) k S (by omega) C0 hs0,
      layer_margin_scaled_real high (k + 1) S C1 hs1 t i,
      zero_add, hd1 t i]
    simp only [upperLayerDegrees, ite_eq_right hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul, Nat.cast_sub (Nat.succ_le_of_lt hk), Nat.cast_succ]
    field_simp
    ring
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledRealLayer S C1) high k t i = _
    rw [layer_margin_add, layer_margin_scaled_real high k S C0 hs0 t i,
      layer_margin_scaled_real_other high k (k + 1) S (by omega) C1 hs1 t i,
      add_zero, hd0 t i]
    simp only [lowerLayerDegrees, ite_eq_left hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul]
    field_simp
  · intro t i hi
    change layerMargin (scaledRealLayer S C0 + scaledRealLayer S C1) high (k + 1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_real_other high (k + 1) k S (by omega) C0 hs0,
      layer_margin_scaled_real high (k + 1) S C1 hs1 t i,
      zero_add, hd1 t i]
    simp only [upperLayerDegrees, ite_eq_left hi]
    dsimp [S, cpScale]
    simp only [Nat.cast_mul, Nat.cast_add, Nat.cast_one]
    field_simp
  · intro e he
    have hraw := hc0 e he
    have hnonneg : 0 ≤ (scaledRealLayer S C1 e) := by
      dsimp [scaledRealLayer]
      exact div_nonneg (hC1 e) (Nat.cast_nonneg S)
    change (a : ℝ) / ((M : ℝ) * (S : ℝ)) ≤
      C0 e / (S : ℝ) + scaledRealLayer S C1 e
    have hdiv : (a : ℝ) / ((M : ℝ) * (S : ℝ)) ≤ C0 e / (S : ℝ) := by
      calc
        _ = ((a : ℝ) / (M : ℝ)) / (S : ℝ) := by ring
        _ ≤ C0 e / (S : ℝ) :=
          div_le_div_of_nonneg_right hraw (by exact_mod_cast hS.le)
    linarith

  · intro e he
    have hraw := hc1 e he
    have hnonneg : 0 ≤ (scaledRealLayer S C0 e) :=
      div_nonneg (hC0 e) (Nat.cast_nonneg S)
    change (b : ℝ) / ((M1 : ℝ) * (S : ℝ)) ≤
      C0 e / (S : ℝ) + C1 e / (S : ℝ)
    have hdiv : (b : ℝ) / ((M1 : ℝ) * (S : ℝ)) ≤ C1 e / (S : ℝ) := by
      calc
        _ = ((b : ℝ) / (M1 : ℝ)) / (S : ℝ) := by ring
        _ ≤ C1 e / (S : ℝ) :=
          div_le_div_of_nonneg_right hraw (by exact_mod_cast hS.le)
    dsimp [scaledRealLayer] at hnonneg
    linarith

private theorem row_high_count_constant_ec {m T : ℕ} (high : Fin m → Bool)
    (e : Cell m T) :
    rowHighCount (fun _ => high) e = highCount high e := by
  simp only [rowHighCount, highCount]
  exact
    (Finset.card_filter (fun t : Fin T => high (e t) = true) Finset.univ).symm

private theorem row_layer_mass_constant_ec {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) :
    rowLayerMass A (fun _ => high) j = layerMass A high j := by
  simp only [rowLayerMass, layerMass, row_high_count_constant_ec]
  rw [Finset.sum_filter]

private theorem row_layer_margin_constant_ec {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin A (fun _ => high) j t i = layerMargin A high j t i := by
  simp only [rowLayerMargin, layerMargin, layerMass, row_high_count_constant_ec]
  rw [Finset.sum_filter]

/-- For every finite GH parameter, the lower active layer can be made
strictly positive throughout before exact integer rounding.  The
reference is a genuine relaxed minimizer with the four GH degree tables.
It is not asserted to be constant within a layer. -/
theorem finite_gh_complete_lower_integer_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) ∧
      (∀ e, highCount high e = finiteGHK m T r q →
        (finiteGHA m T r q : ℝ) /
          (((Finset.univ.filter
            (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card : ℝ) *
            (cpScale T high : ℝ)) ≤ C e) ∧
      (∀ e, highCount high e = finiteGHK m T r q →
        (finiteGHA m T r q : ℝ) /
          (((Finset.univ.filter
            (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card : ℝ) *
            (cpScale T high : ℝ)) -
          ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ) ≤ (A e : ℝ)) := by
  classical
  obtain ⟨high, hh, hlow⟩ := exists_high_partition hrm.le
  have hl : 0 < lowSize high := by
    rw [hlow]
    exact DegreeSix.GeneralPopulation.IG.low_size_pos hrm
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  have hk := finite_gh_k_lt (by omega : 0 < T) (by omega : 0 < m)
    hrm (by omega : 0 < q)
  have ha := finite_gh_a_pos (T := T) (r := r)
    (by omega : 0 < m) (by omega : 0 < q)
  obtain ⟨C, hC, hs, hma, hmb, hlo0, hlo1, hhi0, hhi1, hcell⟩ :=
    complete_lower_gh_two_layer_reference high (by omega : 0 < T)
      hl hhpos hk ha
  have hdegrees := finite_gh_total_margin_formulas
    (by omega : 0 < m) (by omega : 0 < T) (by omega : 0 < q) hr hrm
  have hmargin : ∀ t i,
      margin C t i = if high i = true then (q : ℝ) + 1 else (q : ℝ) := by
    intro t i
    rw [margin_eq_two_layer_margins C high (finiteGHK m T r q) hs t i]
    by_cases hi : high i = true
    · rw [hhi0 t i hi, hhi1 t i hi, hh]
      simpa [hi] using hdegrees.2
    · rw [hlo0 t i hi, hlo1 t i hi, hlow]
      simpa [hi] using hdegrees.1
  have hprofile : finiteGHRowLayerProfile m T r q C := by
    refine ⟨(fun _ => high), hC, (fun _ => hh), ?_, ?_, ?_, ?_,
      ?_, ?_, ?_, ?_⟩
    · intro t i
      exact hmargin t i
    · intro e hk0 hk1
      apply hs e
      · simpa only [row_high_count_constant_ec] using hk0
      · simpa only [row_high_count_constant_ec] using hk1
    · simpa only [row_layer_mass_constant_ec] using hma
    · simpa only [row_layer_mass_constant_ec] using hmb
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hlow, DegreeSix.GeneralPopulation.IG.lowSize] using hlo0 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hlow, DegreeSix.GeneralPopulation.IG.lowSize] using hlo1 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hh] using hhi0 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hh] using hhi1 t i hi
  obtain ⟨hCmem, hCmin⟩ :=
    finite_gh_row_layer_profile_sufficient hm hT hq hr hrm C hprofile
  have hmarginNat : ∀ t i, margin C t i =
      (((if high i = true then q + 1 else q) : ℕ) : ℝ) := by
    intro t i
    rw [hmargin t i]
    by_cases hi : high i = true <;> simp [hi]
  have hsum : finiteGHA m T r q + finiteGHB m T r q = m * q + r := by
    simpa [finiteGHN] using
      (finite_gh_mass_sum (T := T) (r := r)
        (by omega : 0 < m) (by omega : 0 < q))
  have hinc : finiteGHK m T r q * finiteGHA m T r q +
      (finiteGHK m T r q + 1) * finiteGHB m T r q =
        T * r * (q + 1) := by
    simpa [finiteGHH, mul_assoc] using
      (finite_gh_high_incidence (T := T) (r := r)
        (by omega : 0 < m) (by omega : 0 < q))
  obtain ⟨A, hA, hAmargin, hAsupport, hAdist⟩ :=
    round_two_layer_reference (by omega : 0 < T) high hh C hC hs
      hmarginNat hma hmb hsum hinc
  refine ⟨high, C, A, hh, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist, hcell, ?_⟩
  intro e he
  have hc := hcell e he
  have hd := (abs_le.mp (hAdist e)).1
  linarith

/-- When the upper mass is positive, both GH layers can be completed and rounded together. -/
theorem finite_gh_complete_both_integer_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (hb : 0 < finiteGHB m T r q) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) ∧
      (∀ e, highCount high e = finiteGHK m T r q →
        (finiteGHA m T r q : ℝ) /
          (((Finset.univ.filter
            (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card : ℝ) *
            (cpScale T high : ℝ)) ≤ C e) ∧
      (∀ e, highCount high e = finiteGHK m T r q →
        (finiteGHA m T r q : ℝ) /
          (((Finset.univ.filter
            (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card : ℝ) *
            (cpScale T high : ℝ)) -
          ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ) ≤ (A e : ℝ)) ∧
      (∀ e, highCount high e = finiteGHK m T r q + 1 →
        (finiteGHB m T r q : ℝ) /
          (((Finset.univ.filter
            (fun x : Cell m T => highCount high x = finiteGHK m T r q + 1)).card : ℝ) *
            (cpScale T high : ℝ)) ≤ C e) ∧
      (∀ e, highCount high e = finiteGHK m T r q + 1 →
        (finiteGHB m T r q : ℝ) /
          (((Finset.univ.filter
            (fun x : Cell m T => highCount high x = finiteGHK m T r q + 1)).card : ℝ) *
            (cpScale T high : ℝ)) -
          ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ) ≤ (A e : ℝ)) := by
  classical
  obtain ⟨high, hh, hlow⟩ := exists_high_partition hrm.le
  have hl : 0 < lowSize high := by
    rw [hlow]
    exact DegreeSix.GeneralPopulation.IG.low_size_pos hrm
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  have hk := finite_gh_k_lt (by omega : 0 < T) (by omega : 0 < m)
    hrm (by omega : 0 < q)
  have ha := finite_gh_a_pos (T := T) (r := r)
    (by omega : 0 < m) (by omega : 0 < q)
  obtain ⟨C, hC, hs, hma, hmb, hlo0, hlo1, hhi0, hhi1, hcell, hcell1⟩ :=
    complete_both_gh_two_layer_reference high (by omega : 0 < T)
      hl hhpos hk ha hb
  have hdegrees := finite_gh_total_margin_formulas
    (by omega : 0 < m) (by omega : 0 < T) (by omega : 0 < q) hr hrm
  have hmargin : ∀ t i,
      margin C t i = if high i = true then (q : ℝ) + 1 else (q : ℝ) := by
    intro t i
    rw [margin_eq_two_layer_margins C high (finiteGHK m T r q) hs t i]
    by_cases hi : high i = true
    · rw [hhi0 t i hi, hhi1 t i hi, hh]
      simpa [hi] using hdegrees.2
    · rw [hlo0 t i hi, hlo1 t i hi, hlow]
      simpa [hi] using hdegrees.1
  have hprofile : finiteGHRowLayerProfile m T r q C := by
    refine ⟨(fun _ => high), hC, (fun _ => hh), ?_, ?_, ?_, ?_,
      ?_, ?_, ?_, ?_⟩
    · intro t i
      exact hmargin t i
    · intro e hk0 hk1
      apply hs e
      · simpa only [row_high_count_constant_ec] using hk0
      · simpa only [row_high_count_constant_ec] using hk1
    · simpa only [row_layer_mass_constant_ec] using hma
    · simpa only [row_layer_mass_constant_ec] using hmb
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hlow, DegreeSix.GeneralPopulation.IG.lowSize] using hlo0 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hlow, DegreeSix.GeneralPopulation.IG.lowSize] using hlo1 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hh] using hhi0 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_ec]
      simpa [hh] using hhi1 t i hi
  obtain ⟨hCmem, hCmin⟩ :=
    finite_gh_row_layer_profile_sufficient hm hT hq hr hrm C hprofile
  have hmarginNat : ∀ t i, margin C t i =
      (((if high i = true then q + 1 else q) : ℕ) : ℝ) := by
    intro t i
    rw [hmargin t i]
    by_cases hi : high i = true <;> simp [hi]
  have hsum : finiteGHA m T r q + finiteGHB m T r q = m * q + r := by
    simpa [finiteGHN] using
      (finite_gh_mass_sum (T := T) (r := r)
        (by omega : 0 < m) (by omega : 0 < q))
  have hinc : finiteGHK m T r q * finiteGHA m T r q +
      (finiteGHK m T r q + 1) * finiteGHB m T r q =
        T * r * (q + 1) := by
    simpa [finiteGHH, mul_assoc] using
      (finite_gh_high_incidence (T := T) (r := r)
        (by omega : 0 < m) (by omega : 0 < q))
  obtain ⟨A, hA, hAmargin, hAsupport, hAdist⟩ :=
    round_two_layer_reference (by omega : 0 < T) high hh C hC hs
      hmarginNat hma hmb hsum hinc
  refine ⟨high, C, A, hh, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist, hcell, ?_, hcell1, ?_⟩
  · intro e he
    have hc := hcell e he
    have hd := (abs_le.mp (hAdist e)).1
    linarith
  · intro e he
    have hc := hcell1 e he
    have hd := (abs_le.mp (hAdist e)).1
    linarith

private theorem rounded_linear_support_bound
    (q a M S D K : ℕ) (x : ℝ)
    (hM : 0 < M) (hS : 0 < S) (hD : M * S ≤ D)
    (ha : q ≤ 2 * a) (hq : 4 * D * K ≤ q)
    (hx : (a : ℝ) / ((M : ℝ) * (S : ℝ)) - (K : ℝ) ≤ x) :
    (q : ℝ) / (4 * (D : ℝ)) ≤ x := by
  have hRpos : 0 < (M : ℝ) * (S : ℝ) :=
    mul_pos (by exact_mod_cast hM) (by exact_mod_cast hS)
  have hRle : (M : ℝ) * (S : ℝ) ≤ (D : ℝ) := by
    exact_mod_cast hD
  have hDpos : 0 < (D : ℝ) := lt_of_lt_of_le hRpos hRle
  have haq : (q : ℝ) ≤ 2 * (a : ℝ) := by exact_mod_cast ha
  have hqK : 4 * (D : ℝ) * (K : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hfirst : (q : ℝ) / (2 * (D : ℝ)) ≤
      (a : ℝ) / ((M : ℝ) * (S : ℝ)) := by
    apply (div_le_div_iff₀ (by positivity : 0 < 2 * (D : ℝ)) hRpos).mpr
    have hqnonneg : 0 ≤ (q : ℝ) := Nat.cast_nonneg _
    have haNonneg : 0 ≤ (a : ℝ) := Nat.cast_nonneg _
    nlinarith [mul_le_mul_of_nonneg_left hRle hqnonneg,
      mul_le_mul_of_nonneg_right haq hDpos.le]
  have hsecond : (K : ℝ) ≤ (q : ℝ) / (4 * (D : ℝ)) := by
    apply (le_div_iff₀ (by positivity : 0 < 4 * (D : ℝ))).mpr
    nlinarith
  have hhalf : (q : ℝ) / (2 * (D : ℝ)) =
      2 * ((q : ℝ) / (4 * (D : ℝ))) := by ring
  rw [hhalf] at hfirst
  linarith

private theorem gh_layer_denominator_le {m T j : ℕ}
    (high : Fin m → Bool) :
    (Finset.univ.filter
      (fun e : Cell m T => highCount high e = j)).card * cpScale T high ≤
      Fintype.card (Cell m T) * (T * m * m) := by
  classical
  have hsum := low_high_sizes high
  have hlow : lowSize high ≤ m := by omega
  have hhigh : highSize high ≤ m := by omega
  have hS : cpScale T high ≤ T * m * m := by
    unfold cpScale
    calc
      T * lowSize high * highSize high ≤ T * m * highSize high :=
        Nat.mul_le_mul_right _ (Nat.mul_le_mul_left _ hlow)
      _ ≤ T * m * m := Nat.mul_le_mul_left _ hhigh
  have hM : (Finset.univ.filter
      (fun e : Cell m T => highCount high e = j)).card ≤
      Fintype.card (Cell m T) := by
    simpa only [Finset.card_univ] using
      (Finset.card_le_card (Finset.filter_subset
        (fun e : Cell m T => highCount high e = j) Finset.univ))
  calc
    _ ≤ Fintype.card (Cell m T) * cpScale T high :=
      Nat.mul_le_mul_right _ hM
    _ ≤ Fintype.card (Cell m T) * (T * m * m) :=
      Nat.mul_le_mul_left _ hS

/-- A deliberately coarse format-only denominator for active-cell bounds. -/
def eventualSupportDenominator (m T : ℕ) : ℕ :=
  Fintype.card (Cell m T) * (T * m * m)

/-- A format-only threshold that absorbs the bounded rounding residual. -/
def eventualSupportThreshold (m T : ℕ) : ℕ :=
  max (2 * m * T)
    (4 * eventualSupportDenominator m T *
      (Fintype.card (Cell m T) + 1))

/-- For all sufficiently large q, an exact integer GH-margin tensor has
linear weight on every cell of the dominant lower layer.  The real
reference remains an actual relaxed minimizer, and the cellwise error is
bounded independently of q. -/
theorem eventual_lower_layer_integer_support {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : eventualSupportThreshold m T ≤ q) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) ∧
      (∀ e, highCount high e = finiteGHK m T r q →
        (q : ℝ) / (4 * (eventualSupportDenominator m T : ℝ)) ≤
          (A e : ℝ)) := by
  classical
  have hstable : 2 * m * T ≤ q :=
    (le_max_left _ _).trans hq
  have hlarge : 4 * eventualSupportDenominator m T *
      (Fintype.card (Cell m T) + 1) ≤ q :=
    (le_max_right _ _).trans hq
  have hq1 : 1 ≤ q := by nlinarith
  obtain ⟨high, C, A, hh, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist, _, hAcell⟩ :=
    finite_gh_complete_lower_integer_reference hm hT hq1 hr hrm
  have hmass := finite_gh_lower_mass_ge_half_q hm hT hr hrm hstable
  have hlpos : 0 < lowSize high := by
    have hs := low_high_sizes high
    rw [hh] at hs
    omega
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  have hSpos : 0 < cpScale T high := by
    unfold cpScale
    positivity
  refine ⟨high, C, A, hh, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist, ?_⟩
  intro e he
  have hM : 0 < (Finset.univ.filter
      (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card := by
    apply Finset.card_pos.mpr
    exact ⟨e, by simp [he]⟩
  have hD : (Finset.univ.filter
      (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card *
      cpScale T high ≤ eventualSupportDenominator m T := by
    exact gh_layer_denominator_le high
  exact rounded_linear_support_bound q (finiteGHA m T r q)
    _ _ (eventualSupportDenominator m T)
    (Fintype.card (Cell m T) + 1) (A e)
    hM hSpos hD hmass hlarge (hAcell e he)

/-- If the stable upper mass grows linearly, the same exact tensor has
linear weight on every cell in the union of the two active layers. -/
theorem eventual_both_layer_integer_support {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hrem : 0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (hq : eventualSupportThreshold m T ≤ q) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) ∧
      (∀ e, highCount high e = finiteGHK m T r q ∨
        highCount high e = finiteGHK m T r q + 1 →
        (q : ℝ) / (4 * (eventualSupportDenominator m T : ℝ)) ≤
          (A e : ℝ)) := by
  classical
  have hstable : 2 * m * T ≤ q :=
    (le_max_left _ _).trans hq
  have hlarge : 4 * eventualSupportDenominator m T *
      (Fintype.card (Cell m T) + 1) ≤ q :=
    (le_max_right _ _).trans hq
  have hq1 : 1 ≤ q := by nlinarith
  have hbmass := finite_gh_upper_mass_ge_q hm hT hr hrm hstable hrem
  have hb : 0 < finiteGHB m T r q := by omega
  obtain ⟨high, C, A, hh, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist, _, hAcell0, _, hAcell1⟩ :=
    finite_gh_complete_both_integer_reference hm hT hq1 hr hrm hb
  have hamass := finite_gh_lower_mass_ge_half_q hm hT hr hrm hstable
  have hbmass2 : q ≤ 2 * finiteGHB m T r q := by omega
  have hlpos : 0 < lowSize high := by
    have hs := low_high_sizes high
    rw [hh] at hs
    omega
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  have hSpos : 0 < cpScale T high := by
    unfold cpScale
    positivity
  refine ⟨high, C, A, hh, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist, ?_⟩
  intro e he
  rcases he with he | he
  · have hM : 0 < (Finset.univ.filter
        (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card := by
      apply Finset.card_pos.mpr
      exact ⟨e, by simp [he]⟩
    have hD : (Finset.univ.filter
        (fun x : Cell m T => highCount high x = finiteGHK m T r q)).card *
        cpScale T high ≤ eventualSupportDenominator m T :=
      gh_layer_denominator_le high
    exact rounded_linear_support_bound q (finiteGHA m T r q)
      _ _ (eventualSupportDenominator m T)
      (Fintype.card (Cell m T) + 1) (A e)
      hM hSpos hD hamass hlarge (hAcell0 e he)
  · have hM : 0 < (Finset.univ.filter
        (fun x : Cell m T => highCount high x = finiteGHK m T r q + 1)).card := by
      apply Finset.card_pos.mpr
      exact ⟨e, by simp [he]⟩
    have hD : (Finset.univ.filter
        (fun x : Cell m T => highCount high x = finiteGHK m T r q + 1)).card *
        cpScale T high ≤ eventualSupportDenominator m T :=
      gh_layer_denominator_le high
    exact rounded_linear_support_bound q (finiteGHB m T r q)
      _ _ (eventualSupportDenominator m T)
      (Fintype.card (Cell m T) + 1) (A e)
      hM hSpos hD hbmass2 hlarge (hAcell1 e he)


end DegreeSix.GeneralTensor
