import DegreeSix.GeneralCPBinary

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCP
open scoped BigOperators
open DegreeSix.FiniteAssignment

abbrev NaturalTensor (Mode Label : Type*) := (Mode → Label) → ℕ

variable {Mode Label : Type*} [Fintype Mode] [DecidableEq Mode]
  [Fintype Label] [DecidableEq Label]

def tensorMass (A : NaturalTensor Mode Label) : ℕ := ∑ e, A e

def tensorMargin (A : NaturalTensor Mode Label) (t : Mode) (i : Label) : ℕ :=
  ∑ e, if e t = i then A e else 0

def highWeight (side : Mode → Label → Fin 2) (e : Mode → Label) : ℕ :=
  ∑ t, (side t (e t)).val

def layerSupported (side : Mode → Label → Fin 2) (j : ℕ)
    (A : NaturalTensor Mode Label) : Prop :=
  ∀ e, highWeight side e ≠ j → A e = 0

def highMoment (side : Mode → Label → Fin 2) (d : Mode → Label → ℕ) : ℕ :=
  ∑ t, ∑ i, if side t i = 1 then d t i else 0

/-- Finite weighted fiber identity; absent fibers contribute zero. -/
theorem sum_fiber_weight {I C : Type*} [Fintype I] [Fintype C]
    [DecidableEq C] (w : I → ℕ) (f : I → C) (g : C → ℕ) :
    (∑ c, (∑ x, if f x = c then w x else 0) * g c) =
      ∑ x, w x * g (f x) := by
  classical
  simp_rw [Finset.sum_mul]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro x _
  simp [ite_mul]

theorem tensor_margin_sum (A : NaturalTensor Mode Label) (t : Mode) :
    (∑ i, tensorMargin A t i) = tensorMass A := by
  classical
  unfold tensorMargin tensorMass
  rw [Finset.sum_comm]
  simp

omit [DecidableEq Mode] [DecidableEq Label] in
theorem high_moment_as_weighted (side : Mode → Label → Fin 2)
    (d : Mode → Label → ℕ) :
    highMoment side d = ∑ t, ∑ i, d t i * (side t i).val := by
  classical
  unfold highMoment
  apply Finset.sum_congr rfl
  intro t _
  apply Finset.sum_congr rfl
  intro i _
  generalize side t i = a
  fin_cases a <;> simp

/-- Count the high incidences of an arbitrary natural tensor. -/
theorem tensor_high_moment (side : Mode → Label → Fin 2)
    (A : NaturalTensor Mode Label) :
    highMoment side (tensorMargin A) = ∑ e, A e * highWeight side e := by
  classical
  rw [high_moment_as_weighted]
  have ht (t : Mode) : (∑ i, tensorMargin A t i * (side t i).val) =
      ∑ e, A e * (side t (e t)).val :=
    sum_fiber_weight A (fun e => e t) (fun i => (side t i).val)
  simp_rw [ht]
  rw [Finset.sum_comm]
  simp only [highWeight, Finset.mul_sum]

theorem supported_high_moment (side : Mode → Label → Fin 2) (j : ℕ)
    (A : NaturalTensor Mode Label) (hA : layerSupported side j A) :
    highMoment side (tensorMargin A) = j * tensorMass A := by
  classical
  rw [tensor_high_moment]
  calc
    _ = ∑ e, A e * j := by
      apply Finset.sum_congr rfl
      intro e _
      by_cases he : highWeight side e = j
      · rw [he]
      · rw [hA e he, zero_mul, zero_mul]
    _ = tensorMass A * j := by rw [tensorMass, Finset.sum_mul]
    _ = j * tensorMass A := Nat.mul_comm _ _

/-- Count a finite schedule with multiplicity, producing an actual natural
cell tensor rather than only its list of incidences. -/
def scheduleTensor {I : Type*} [Fintype I] (v : I → Mode → Label) :
    NaturalTensor Mode Label := fiberCount v

theorem schedule_tensor_mass {I : Type*} [Fintype I] (v : I → Mode → Label) :
    tensorMass (scheduleTensor v) = Fintype.card I := by
  classical
  unfold tensorMass scheduleTensor fiberCount
  rw [Finset.sum_comm]
  simp

theorem schedule_tensor_margin {I : Type*} [Fintype I]
    (v : I → Mode → Label) (t : Mode) (i : Label) :
    tensorMargin (scheduleTensor v) t i = fiberCount (fun x => v x t) i := by
  classical
  calc
    _ = ∑ e, (∑ x, if v x = e then 1 else 0) *
        (if e t = i then 1 else 0) := by
      unfold tensorMargin scheduleTensor fiberCount
      apply Finset.sum_congr rfl
      intro e _
      by_cases he : e t = i <;> simp [he]
    _ = ∑ x, (1 : ℕ) * (if v x t = i then 1 else 0) :=
      sum_fiber_weight (fun _ => 1) v (fun e => if e t = i then 1 else 0)
    _ = _ := by simp [fiberCount]

omit [DecidableEq Mode] [Fintype Label] in
theorem schedule_tensor_supported {I : Type*} [Fintype I]
    (side : Mode → Label → Fin 2) (j : ℕ) (v : I → Mode → Label)
    (hv : ∀ x, highWeight side (v x) = j) :
    layerSupported side j (scheduleTensor v) := by
  classical
  intro e he
  unfold scheduleTensor fiberCount
  apply Finset.sum_eq_zero
  intro x _
  have hne : v x ≠ e := by
    intro h
    exact he (h ▸ hv x)
  simp [hne]

/-- CP.2 with necessity and sufficiency, stated for a genuine integer tensor.
No symmetry, connectivity, positivity of a type, or fixed number of modes
is assumed. The mass and every layer margin are exact. -/
theorem layer_realizable_iff (N j : ℕ) (side : Mode → Label → Fin 2)
    (d : Mode → Label → ℕ) :
    (∃ A : NaturalTensor Mode Label, tensorMass A = N ∧
      layerSupported side j A ∧ tensorMargin A = d) ↔
    (∀ t, (∑ i, d t i) = N) ∧ highMoment side d = j * N := by
  classical
  constructor
  · rintro ⟨A, hmass, hsupport, rfl⟩
    exact ⟨fun t => (tensor_margin_sum A t).trans hmass,
      (supported_high_moment side j A hsupport).trans (congrArg (j * ·) hmass)⟩
  · rintro ⟨hrow, hhigh⟩
    obtain ⟨v, hv, hd⟩ := exists_typed_schedule N j side d hrow hhigh
    refine ⟨scheduleTensor v, ?_, schedule_tensor_supported side j v hv, ?_⟩
    · simpa using schedule_tensor_mass v
    · funext t i
      exact (schedule_tensor_margin v t i).trans (hd t i)

/-- The two central layers are constructed independently. The marginals of
their sum are exactly the prescribed sum of the two degree tables. -/
theorem exists_two_layers (a b k : ℕ) (side : Mode → Label → Fin 2)
    (d0 d1 : Mode → Label → ℕ)
    (hrow0 : ∀ t, (∑ i, d0 t i) = a)
    (hrow1 : ∀ t, (∑ i, d1 t i) = b)
    (hhigh0 : highMoment side d0 = k * a)
    (hhigh1 : highMoment side d1 = (k + 1) * b) :
    ∃ A0 A1 : NaturalTensor Mode Label,
      tensorMass A0 = a ∧ tensorMass A1 = b ∧
      layerSupported side k A0 ∧ layerSupported side (k + 1) A1 ∧
      tensorMargin A0 = d0 ∧ tensorMargin A1 = d1 := by
  obtain ⟨A0, ha, hs0, hd0⟩ := (layer_realizable_iff a k side d0).mpr ⟨hrow0, hhigh0⟩
  obtain ⟨A1, hb, hs1, hd1⟩ := (layer_realizable_iff b (k + 1) side d1).mpr ⟨hrow1, hhigh1⟩
  exact ⟨A0, A1, ha, hb, hs0, hs1, hd0, hd1⟩

theorem tensor_margin_add (A0 A1 : NaturalTensor Mode Label) (t : Mode) (i : Label) :
    tensorMargin (A0 + A1) t i = tensorMargin A0 t i + tensorMargin A1 t i := by
  classical
  unfold tensorMargin
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  by_cases he : e t = i <;> simp [he]

omit [DecidableEq Mode] [DecidableEq Label] in
/-- Complementary degrees retain their exact high moment, including when
the lower or upper layer has zero mass or an extreme layer index. -/
theorem complementary_high_moment (side : Mode → Label → Fin 2)
    (total d : Mode → Label → ℕ) (hbound : ∀ t i, d t i ≤ total t i) :
    highMoment side (fun t i => total t i - d t i) + highMoment side d =
      highMoment side total := by
  classical
  unfold highMoment
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : side t i = 1 <;> simp [hi, Nat.sub_add_cancel (hbound t i)]

/-- CP finite in natural margins: bounds, a per-mode lower-layer mass, and
its high moment characterize central integer realizability. The total
margins have the two required mass/moment identities as explicit hypotheses.
The criterion does not assume the realization it constructs. -/
theorem central_realizable_iff (a b k : ℕ) (side : Mode → Label → Fin 2)
    (total d : Mode → Label → ℕ)
    (htotalrow : ∀ t, (∑ i, total t i) = a + b)
    (htotalhigh : highMoment side total = k * a + (k + 1) * b) :
    (∃ A0 A1 : NaturalTensor Mode Label,
      tensorMass A0 = a ∧ tensorMass A1 = b ∧
      layerSupported side k A0 ∧ layerSupported side (k + 1) A1 ∧
      tensorMargin A0 = d ∧
      (∀ t i, tensorMargin A0 t i + tensorMargin A1 t i = total t i)) ↔
    (∀ t i, d t i ≤ total t i) ∧ (∀ t, (∑ i, d t i) = a) ∧
      highMoment side d = k * a := by
  classical
  constructor
  · rintro ⟨A0, A1, ha, _, hs0, _, hd, ht⟩
    refine ⟨?_, ?_, ?_⟩
    · intro t i
      rw [← hd]
      have h := ht t i
      omega
    · intro t
      rw [← hd, tensor_margin_sum, ha]
    · rw [← hd, supported_high_moment side k A0 hs0, ha]
  · rintro ⟨hbound, hrow, hhigh⟩
    let d1 : Mode → Label → ℕ := fun t i => total t i - d t i
    have hrow1 (t : Mode) : (∑ i, d1 t i) = b := by
      have he : (∑ i, d1 t i) + (∑ i, d t i) = ∑ i, total t i := by
        rw [← Finset.sum_add_distrib]
        apply Finset.sum_congr rfl
        intro i _
        exact Nat.sub_add_cancel (hbound t i)
      rw [hrow, htotalrow] at he
      omega
    have hhigh1 : highMoment side d1 = (k + 1) * b := by
      have he := complementary_high_moment side total d hbound
      change highMoment side d1 + highMoment side d = highMoment side total at he
      rw [hhigh, htotalhigh] at he
      omega
    obtain ⟨A0, A1, ha, hb, hs0, hs1, hd0, hd1⟩ :=
      exists_two_layers a b k side d d1 hrow hrow1 hhigh hhigh1
    refine ⟨A0, A1, ha, hb, hs0, hs1, hd0, ?_⟩
    intro t i
    rw [hd0, hd1]
    exact Nat.add_sub_of_le (hbound t i)

end DegreeSix.GeneralCP
