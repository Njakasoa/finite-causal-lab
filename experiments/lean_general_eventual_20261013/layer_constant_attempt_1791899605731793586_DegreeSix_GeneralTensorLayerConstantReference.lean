import DegreeSix.GeneralTensorEventualConstruction
import DegreeSix.GeneralTensorMarginBalancing

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Cells whose number of high coordinates is exactly `j`. -/
def layerCells {m T : ℕ} (high : Fin m → Bool) (j : ℕ) :
    Finset (Cell m T) :=
  Finset.univ.filter (fun e => highCount high e = j)

/-- Number of cells in one layer containing label `i` in mode `t`. -/
def layerFiberCount {m T : ℕ} (high : Fin m → Bool)
    (j : ℕ) (t : Fin T) (i : Fin m) : ℕ :=
  (Finset.univ.filter
    (fun e : Cell m T => highCount high e = j ∧ e t = i)).card

/-- Exchange two modes of every cell. -/
def modeSwapCell {m T : ℕ} (s t : Fin T) : Cell m T ≃ Cell m T where
  toFun e := fun u => e (Equiv.swap s t u)
  invFun e := fun u => e (Equiv.swap s t u)
  left_inv e := by
    funext u
    simp [Equiv.swap_apply_self]
  right_inv e := by
    funext u
    simp [Equiv.swap_apply_self]

theorem high_count_mode_swap {m T : ℕ} (high : Fin m → Bool)
    (s t : Fin T) (e : Cell m T) :
    highCount high (modeSwapCell s t e) = highCount high e := by
  calc
    highCount high (modeSwapCell s t e) =
        ∑ u : Fin T, if high (e (Equiv.swap s t u)) = true then (1 : ℕ) else 0 := by
          rw [highCount, Finset.card_filter]
          rfl
    _ = ∑ u : Fin T, if high (e u) = true then (1 : ℕ) else 0 :=
      Equiv.sum_comp (Equiv.swap s t)
        (fun u : Fin T => if high (e u) = true then (1 : ℕ) else 0)
    _ = highCount high e := by
      rw [highCount, Finset.card_filter]

theorem layer_fiber_count_mode_independent {m T : ℕ}
    (high : Fin m → Bool) (j : ℕ) (s t : Fin T) (i : Fin m) :
    layerFiberCount high j s i = layerFiberCount high j t i := by
  let F : Cell m T → ℕ := fun e =>
    if highCount high e = j ∧ e s = i then 1 else 0
  have hchange : ∀ e, F (modeSwapCell s t e) =
      (if highCount high e = j ∧ e t = i then 1 else 0) := by
    intro e
    simp only [F, high_count_mode_swap]
    simp [modeSwapCell, Equiv.swap_apply_left]
  have hsum := Equiv.sum_comp (modeSwapCell s t) F
  simp only [hchange] at hsum
  unfold layerFiberCount
  rw [Finset.card_filter, Finset.card_filter]
  exact hsum.symm

private theorem high_swap_same_side {m : ℕ} (high : Fin m → Bool)
    (i j x : Fin m) (hij : high i = high j) :
    high (Equiv.swap i j x) = high x := by
  by_cases hx : x = i
  · subst x
    simpa only [Equiv.swap_apply_left] using hij.symm
  by_cases hy : x = j
  · subst x
    simpa only [Equiv.swap_apply_right] using hij
  simp only [Equiv.swap_apply_of_ne_of_ne hx hy]

private theorem high_count_label_swap {m T : ℕ} (high : Fin m → Bool)
    (t : Fin T) (i j : Fin m) (hij : high i = high j)
    (e : Cell m T) :
    highCount high (cellRelabel (swapLabels t i j) e) = highCount high e := by
  have hclass (u : Fin T) :
      high ((cellRelabel (swapLabels t i j) e) u) = high (e u) := by
    by_cases hu : u = t
    · subst u
      simpa [cellRelabel, swapLabels] using
        high_swap_same_side high i j (e t) hij
    · simp [cellRelabel, swapLabels, hu]
  unfold highCount
  congr 1
  ext u
  simp only [Finset.mem_filter, Finset.mem_univ, true_and]
  rw [hclass u]

theorem layer_fiber_count_label_independent {m T : ℕ}
    (high : Fin m → Bool) (jlayer : ℕ) (t : Fin T)
    (i j : Fin m) (hij : high i = high j) :
    layerFiberCount high jlayer t i = layerFiberCount high jlayer t j := by
  let σ := swapLabels t i j
  let F : Cell m T → ℕ := fun e =>
    if highCount high e = jlayer ∧ e t = i then 1 else 0
  have hcoord (e : Cell m T) :
      (cellRelabel σ e) t = i ↔ e t = j := by
    change σ t (e t) = i ↔ e t = j
    have hσ : σ t = Equiv.swap i j := by simp [σ, swapLabels]
    rw [hσ]
    constructor
    · intro he
      have hh : Equiv.swap i j (e t) = Equiv.swap i j j := by
        simpa only [Equiv.swap_apply_right] using he
      exact (Equiv.swap i j).injective hh
    · intro he
      simpa [he] using (Equiv.swap_apply_right i j)
  have hchange : ∀ e, F (cellRelabel σ e) =
      (if highCount high e = jlayer ∧ e t = j then 1 else 0) := by
    intro e
    have hc : highCount high (cellRelabel σ e) = highCount high e :=
      high_count_label_swap high t i j hij e
    simp only [F, hc]
    by_cases h : highCount high e = jlayer
    · simp [h, hcoord e]
    · simp [h]
  have hsum := Equiv.sum_comp (cellRelabel σ) F
  simp only [hchange] at hsum
  unfold layerFiberCount
  rw [Finset.card_filter, Finset.card_filter]
  exact hsum.symm

/-- A unit on every cell of one high-count layer. -/
def layerIndicator {m T : ℕ} (high : Fin m → Bool) (j : ℕ) :
    RealTensor m T :=
  fun e => if highCount high e = j then 1 else 0

private theorem row_high_count_constant_lc {m T : ℕ}
    (high : Fin m → Bool) (e : Cell m T) :
    rowHighCount (fun _ => high) e = highCount high e := by
  simp only [rowHighCount, highCount]
  exact (Finset.card_filter
    (fun t : Fin T => high (e t) = true) Finset.univ).symm

private theorem indicator_row_layer_margin {m T : ℕ}
    (high : Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin (layerIndicator high j) (fun _ => high) j t i =
      (layerFiberCount high j t i : ℝ) := by
  classical
  rw [rowLayerMargin, layerFiberCount, Finset.card_filter]
  simp only [Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hc : highCount high e = j
  · by_cases ht : e t = i <;>
      simp [layerIndicator, hc, ht, row_high_count_constant_lc]
  · simp [layerIndicator, hc, row_high_count_constant_lc]

private theorem indicator_row_layer_mass {m T : ℕ}
    (high : Fin m → Bool) (j : ℕ) :
    rowLayerMass (layerIndicator (T := T) high j) (fun _ => high) j =
      (layerCells (T := T) high j).card := by
  classical
  rw [rowLayerMass, layerCells, Finset.card_filter]
  simp only [Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hc : highCount high e = j <;>
    simp [layerIndicator, hc, row_high_count_constant_lc]

theorem layer_fiber_high_formula {m T : ℕ}
    (high : Fin m → Bool) (hT : 0 < T) (hr : 0 < highSize high)
    (j : ℕ) (t : Fin T) (i : Fin m)
    (hi : high i = true) :
    (layerFiberCount high j t i : ℝ) =
      (j : ℝ) * (layerCells (T := T) high j).card /
        ((T : ℝ) * (highSize high : ℝ)) := by
  have hconst : ∀ (s : Fin T) (v : Fin m), high v = true →
      rowLayerMargin (layerIndicator (T := T) high j) (fun _ => high) j s v =
        rowLayerMargin (layerIndicator (T := T) high j) (fun _ => high) j t i := by
    intro s v hv
    rw [indicator_row_layer_margin, indicator_row_layer_margin]
    congr 1
    calc
      layerFiberCount high j s v = layerFiberCount high j t v :=
        layer_fiber_count_mode_independent high j s t v
      _ = layerFiberCount high j t i :=
        layer_fiber_count_label_independent high j t v i (by rw [hv, hi])
  have hh : ∀ s : Fin T, highSize ((fun _ : Fin T => high) s) =
      highSize high := fun _ => rfl
  have h := row_layer_high_degree_of_constant hT hr
    (layerIndicator (T := T) high j) (fun _ => high) hh j t i hi hconst
  rw [indicator_row_layer_margin, indicator_row_layer_mass] at h
  exact h

theorem layer_fiber_low_formula {m T : ℕ}
    (high : Fin m → Bool) (hT : 0 < T) (hl : 0 < lowSize high)
    (j : ℕ) (t : Fin T) (i : Fin m)
    (hi : high i ≠ true) :
    (layerFiberCount high j t i : ℝ) =
      ((T : ℝ) - (j : ℝ)) * (layerCells (T := T) high j).card /
        ((T : ℝ) * (lowSize high : ℝ)) := by
  have hconst : ∀ (s : Fin T) (v : Fin m), high v ≠ true →
      rowLayerMargin (layerIndicator (T := T) high j) (fun _ => high) j s v =
        rowLayerMargin (layerIndicator (T := T) high j) (fun _ => high) j t i := by
    intro s v hv
    rw [indicator_row_layer_margin, indicator_row_layer_margin]
    congr 1
    calc
      layerFiberCount high j s v = layerFiberCount high j t v :=
        layer_fiber_count_mode_independent high j s t v
      _ = layerFiberCount high j t i :=
        layer_fiber_count_label_independent high j t v i
          (by cases hv' : high v <;> cases hi' : high i <;> simp_all)
  have hh : ∀ s : Fin T,
      highSize ((fun _ : Fin T => high) s) = highSize high := fun _ => rfl
  have hrm : highSize high < m := by
    have hs := low_high_sizes high
    omega
  have h := row_layer_low_degree_of_constant hT hrm
    (layerIndicator (T := T) high j) (fun _ => high) hh j t i hi hconst
  rw [indicator_row_layer_margin, indicator_row_layer_mass] at h
  have hlow : lowSize high = m - highSize high := by
    have hs := low_high_sizes high
    omega
  simpa only [hlow] using h

private theorem layer_cells_card_pos_of_natural {m T : ℕ}
    (high : Fin m → Bool) (j : ℕ)
    (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m))
    (hmass : 0 < DegreeSix.GeneralCP.tensorMass A)
    (hsupport : ∀ e, highCount high e ≠ j → A e = 0) :
    0 < (layerCells (T := T) high j).card := by
  classical
  have hex : ∃ e : Cell m T, 0 < A e := by
    by_contra hn
    push_neg at hn
    have hzero : ∀ e : Cell m T, A e = 0 := by
      intro e
      have he := hn e
      omega
    simp [DegreeSix.GeneralCP.tensorMass, hzero] at hmass
  obtain ⟨e, he⟩ := hex
  have hj : highCount high e = j := by
    by_contra hne
    have hz := hsupport e hne
    omega
  exact Finset.card_pos.mpr ⟨e, by simp [layerCells, hj]⟩

/-- Every layer from zero through `T` contains cells when both sides are nonempty. -/
theorem adjacent_layer_cells_card_pos {m T : ℕ}
    (high : Fin m → Bool) (hT : 0 < T)
    (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k : ℕ) (hk : k < T) :
    0 < (layerCells (T := T) high k).card ∧
      0 < (layerCells (T := T) high (k + 1)).card := by
  let S := cpScale T high
  have hS : 0 < S := by dsimp [S, cpScale]; positivity
  obtain ⟨A0, A1, hm0, hm1, hs0, hs1, _, _⟩ :=
    exists_scaled_two_layers high k hk 1 1
  have hm0' : 0 < DegreeSix.GeneralCP.tensorMass A0 := by
    change DegreeSix.GeneralCP.tensorMass A0 = S * 1 at hm0
    rw [hm0]
    simpa using hS
  have hm1' : 0 < DegreeSix.GeneralCP.tensorMass A1 := by
    change DegreeSix.GeneralCP.tensorMass A1 = S * 1 at hm1
    rw [hm1]
    simpa using hS
  exact ⟨layer_cells_card_pos_of_natural high k A0 hm0'
      (cp_supported_high_count high k A0 hs0),
    layer_cells_card_pos_of_natural high (k + 1) A1 hm1'
      (cp_supported_high_count high (k + 1) A1 hs1)⟩

/-- The canonical tensor with one common value on all cells of a layer. -/
def constantLayer {m T : ℕ} (high : Fin m → Bool)
    (j : ℕ) (a : ℝ) : RealTensor m T :=
  fun e => if highCount high e = j then
    a / (layerCells (T := T) high j).card else 0

theorem constant_layer_mass {m T : ℕ} (high : Fin m → Bool)
    (j : ℕ) (a : ℝ) (hM : 0 < (layerCells (T := T) high j).card) :
    layerMass (constantLayer (T := T) high j a) high j = a := by
  classical
  have hMne : ((layerCells (T := T) high j).card : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt hM
  change (layerCells (T := T) high j).sum
    (constantLayer (T := T) high j a) = a
  calc
    _ = (layerCells (T := T) high j).sum
        (fun _ => a / (layerCells (T := T) high j).card) := by
          apply Finset.sum_congr rfl
          intro e he
          have hj : highCount high e = j := (Finset.mem_filter.mp he).2
          simp [constantLayer, hj]
    _ = ((layerCells (T := T) high j).card : ℝ) *
        (a / (layerCells (T := T) high j).card) := by
          simp [nsmul_eq_mul]
    _ = a := by field_simp

theorem constant_layer_mass_other {m T : ℕ} (high : Fin m → Bool)
    (j j' : ℕ) (a : ℝ) (hne : j ≠ j') :
    layerMass (constantLayer (T := T) high j' a) high j = 0 := by
  classical
  unfold layerMass
  apply Finset.sum_eq_zero
  intro e he
  have hj : highCount high e = j := (Finset.mem_filter.mp he).2
  simp [constantLayer, hj, hne]

theorem constant_layer_margin {m T : ℕ} (high : Fin m → Bool)
    (j : ℕ) (a : ℝ) (t : Fin T) (i : Fin m) :
    layerMargin (constantLayer (T := T) high j a) high j t i =
      (layerFiberCount high j t i : ℝ) *
        (a / (layerCells (T := T) high j).card) := by
  classical
  unfold layerMargin layerMass layerFiberCount
  rw [Finset.sum_filter, Finset.card_filter]
  simp only [Nat.cast_sum, Nat.cast_ite, Nat.cast_one, Nat.cast_zero]
  rw [Finset.sum_mul]
  apply Finset.sum_congr rfl
  intro e _
  by_cases hj : highCount high e = j
  · by_cases hi : e t = i <;> simp [constantLayer, hj, hi]
  · simp [constantLayer, hj]

theorem constant_layer_margin_other {m T : ℕ} (high : Fin m → Bool)
    (j j' : ℕ) (a : ℝ) (hne : j ≠ j')
    (t : Fin T) (i : Fin m) :
    layerMargin (constantLayer high j' a) high j t i = 0 := by
  unfold layerMargin layerMass
  apply Finset.sum_eq_zero
  intro e he
  have hj : highCount high e = j := (Finset.mem_filter.mp he).2
  simp [constantLayer, hj, hne]

theorem constant_layer_high_degree {m T : ℕ}
    (high : Fin m → Bool) (hT : 0 < T) (hr : 0 < highSize high)
    (j : ℕ) (a : ℝ) (hM : 0 < (layerCells (T := T) high j).card)
    (t : Fin T) (i : Fin m) (hi : high i = true) :
    layerMargin (constantLayer high j a) high j t i =
      (j : ℝ) * a / ((T : ℝ) * (highSize high : ℝ)) := by
  rw [constant_layer_margin, layer_fiber_high_formula high hT hr j t i hi]
  have hMne : ((layerCells (T := T) high j).card : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt hM
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hrne : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  field_simp

theorem constant_layer_low_degree {m T : ℕ}
    (high : Fin m → Bool) (hT : 0 < T) (hl : 0 < lowSize high)
    (j : ℕ) (a : ℝ) (hM : 0 < (layerCells (T := T) high j).card)
    (t : Fin T) (i : Fin m) (hi : high i ≠ true) :
    layerMargin (constantLayer high j a) high j t i =
      ((T : ℝ) - (j : ℝ)) * a / ((T : ℝ) * (lowSize high : ℝ)) := by
  rw [constant_layer_margin, layer_fiber_low_formula high hT hl j t i hi]
  have hMne : ((layerCells (T := T) high j).card : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt hM
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  field_simp

/-- A literal constant-on-each-layer realization of the two GH masses. -/
def constantTwoLayer {m T : ℕ} (high : Fin m → Bool)
    (k : ℕ) (a b : ℝ) : RealTensor m T :=
  constantLayer high k a + constantLayer high (k + 1) b

theorem constant_two_layer_data {m T : ℕ}
    (high : Fin m → Bool) (hT : 0 < T)
    (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k : ℕ) (hk : k < T) (a b : ℝ) (ha : 0 ≤ a) (hb : 0 ≤ b) :
    let C : RealTensor m T := constantTwoLayer high k a b
    (∀ e, 0 ≤ C e) ∧
    (∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → C e = 0) ∧
    layerMass C high k = a ∧
    layerMass C high (k + 1) = b ∧
    (∀ t i, high i ≠ true →
      layerMargin C high k t i =
        ((T : ℝ) - (k : ℝ)) * a /
          ((T : ℝ) * (lowSize high : ℝ))) ∧
    (∀ t i, high i ≠ true →
      layerMargin C high (k + 1) t i =
        ((T : ℝ) - (k : ℝ) - 1) * b /
          ((T : ℝ) * (lowSize high : ℝ))) ∧
    (∀ t i, high i = true →
      layerMargin C high k t i =
        (k : ℝ) * a / ((T : ℝ) * (highSize high : ℝ))) ∧
    (∀ t i, high i = true →
      layerMargin C high (k + 1) t i =
        ((k : ℝ) + 1) * b /
          ((T : ℝ) * (highSize high : ℝ))) := by
  classical
  obtain ⟨hMk, hMk1⟩ := adjacent_layer_cells_card_pos high hT hl hr k hk
  dsimp only
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro e
    change (constantLayer high k a e) +
      (constantLayer high (k + 1) b e) ≥ 0
    apply add_nonneg
    · dsimp [constantLayer]
      split_ifs with he
      · exact div_nonneg ha (Nat.cast_nonneg _)
      · exact le_refl 0
    · dsimp [constantLayer]
      split_ifs with he
      · exact div_nonneg hb (Nat.cast_nonneg _)
      · exact le_refl 0
  · intro e hk hk1
    simp [constantTwoLayer, constantLayer, hk, hk1]
  · rw [constantTwoLayer, layer_mass_add,
      constant_layer_mass high k a hMk]
    simp only [constant_layer_mass_other high k (k + 1) b (by omega), add_zero]
  · rw [constantTwoLayer, layer_mass_add,
      constant_layer_mass high (k + 1) b hMk1]
    simp only [constant_layer_mass_other high (k + 1) k a (by omega), zero_add]
  · intro t i hi
    rw [constantTwoLayer, layer_margin_add,
      constant_layer_margin_other high k (k + 1) b (by omega) t i, add_zero]
    exact constant_layer_low_degree high hT hl k a hMk t i hi
  · intro t i hi
    rw [constantTwoLayer, layer_margin_add,
      constant_layer_margin_other high (k + 1) k a (by omega) t i, zero_add]
    rw [constant_layer_low_degree high hT hl (k + 1) b hMk1 t i hi]
    push_cast
    ring
  · intro t i hi
    rw [constantTwoLayer, layer_margin_add,
      constant_layer_margin_other high k (k + 1) b (by omega) t i, add_zero]
    exact constant_layer_high_degree high hT hr k a hMk t i hi
  · intro t i hi
    rw [constantTwoLayer, layer_margin_add,
      constant_layer_margin_other high (k + 1) k a (by omega) t i, zero_add]
    simpa only [Nat.cast_add, Nat.cast_one] using
      (constant_layer_high_degree high hT hr (k + 1) b hMk1 t i hi)

private theorem row_layer_mass_constant_lc {m T : ℕ}
    (A : RealTensor m T) (high : Fin m → Bool) (j : ℕ) :
    rowLayerMass A (fun _ => high) j = layerMass A high j := by
  simp only [rowLayerMass, layerMass, row_high_count_constant_lc]
  rw [Finset.sum_filter]

private theorem row_layer_margin_constant_lc {m T : ℕ}
    (A : RealTensor m T) (high : Fin m → Bool)
    (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin A (fun _ => high) j t i =
      layerMargin A high j t i := by
  simp only [rowLayerMargin, layerMargin, layerMass,
    row_high_count_constant_lc]
  rw [Finset.sum_filter]

/-- The finite GH optimizer is chosen literally constant on each active
layer. Its exact integer-margin rounding remains within a fixed cellwise
distance, including the case of zero upper-layer mass. -/
theorem finite_gh_constant_integer_reference {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃ (high : Fin m → Bool) (C : RealTensor m T)
      (A : IntegerTensor m T),
      highSize high = r ∧
      C = constantTwoLayer high (finiteGHK m T r q)
        (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ) ∧
      C ∈ relaxedDomain m T q r ∧
      norm C = relaxedMinimum m T q r ∧
      A ∈ integerDomain m T q r ∧
      (∀ t i, naturalMargin A t i =
        if high i = true then q + 1 else q) ∧
      (∀ e, highCount high e ≠ finiteGHK m T r q →
        highCount high e ≠ finiteGHK m T r q + 1 → A e = 0) ∧
      (∀ e, |(A e : ℝ) - C e| ≤
        ((Fintype.card (Cell m T) + 1 : ℕ) : ℝ)) := by
  classical
  obtain ⟨high, hh, hlow⟩ := exists_high_partition hrm.le
  have hl : 0 < lowSize high := by
    rw [hlow]
    exact DegreeSix.GeneralPopulation.IG.low_size_pos hrm
  have hhpos : 0 < highSize high := by rw [hh]; exact hr
  have hk := finite_gh_k_lt (by omega : 0 < T) (by omega : 0 < m)
    hrm (by omega : 0 < q)
  let C : RealTensor m T := constantTwoLayer high (finiteGHK m T r q)
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
  obtain ⟨hC, hs, hma, hmb, hlo0, hlo1, hhi0, hhi1⟩ :=
    constant_two_layer_data high (by omega : 0 < T) hl hhpos
      (finiteGHK m T r q) hk
      (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
      (Nat.cast_nonneg _) (Nat.cast_nonneg _)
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
      · simpa only [row_high_count_constant_lc] using hk0
      · simpa only [row_high_count_constant_lc] using hk1
    · simpa only [row_layer_mass_constant_lc] using hma
    · simpa only [row_layer_mass_constant_lc] using hmb
    · intro t i hi
      rw [row_layer_margin_constant_lc]
      simpa [hlow, DegreeSix.GeneralPopulation.IG.lowSize] using hlo0 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_lc]
      simpa [hlow, DegreeSix.GeneralPopulation.IG.lowSize] using hlo1 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_lc]
      simpa [hh] using hhi0 t i hi
    · intro t i hi
      rw [row_layer_margin_constant_lc]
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
  exact ⟨high, C, A, hh, rfl, hCmem, hCmin, hA, hAmargin,
    hAsupport, hAdist⟩

end DegreeSix.GeneralTensor
