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

end DegreeSix.GeneralTensor
