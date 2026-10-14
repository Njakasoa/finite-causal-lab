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

end DegreeSix.GeneralTensor
