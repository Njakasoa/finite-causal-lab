import DegreeSix.GeneralTensorLayerConstantReference
import DegreeSix.GeneralTensorGHStabilization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- Bounded rounding of a dominant uniform layer retains linear activity.
All constants are explicit and the same rounded cell is used throughout. -/
theorem bounded_uniform_cell_active {a q K M N u : ℝ}
    (hq : 0 ≤ q) (hM : 0 < M) (hMN : M ≤ N)
    (ha : q ≤ 2*a) (hlarge : 4*N*K ≤ q)
    (hclose : |u-a/M| ≤ K) : q/(4*N) ≤ u := by
  have hN : 0 < N := lt_of_lt_of_le hM hMN
  have hmean : q/(2*N) ≤ a/M := by
    apply (div_le_div_iff₀ (by positivity : 0 < 2*N) hM).2
    nlinarith [mul_le_mul_of_nonneg_left hMN hq,
      mul_le_mul_of_nonneg_right ha hN.le]
  have hK : K ≤ q/(4*N) := by
    apply (le_div_iff₀ (by positivity : 0 < 4*N)).2
    nlinarith only [hlarge]
  have hdouble : q/(2*N)=2*(q/(4*N)) := by ring
  have hround := (abs_le.mp hclose).1
  rw [hdouble] at hmean
  linarith

/-- The cellwise reference on each central layer is literally constant.
This exposes the same reference used by the rounding theorem. -/
theorem constant_two_layer_values {m T : ℕ} (high : Fin m → Bool)
    (k : ℕ) (a b : ℝ) (e : Cell m T) :
    (highCount high e=k → constantTwoLayer high k a b e=
      a/((layerCells (T := T) high k).card : ℝ)) ∧
    (highCount high e=k+1 → constantTwoLayer high k a b e=
      b/((layerCells (T := T) high (k+1)).card : ℝ)) := by
  constructor
  · intro he
    simp [constantTwoLayer, constantLayer, he]
  · intro he
    simp [constantTwoLayer, constantLayer, he]

/-- A natural tensor rounded from the constant reference is active on its
dominant lower layer. No replacement by another real reference is made. -/
theorem constant_reference_lower_activity {m T : ℕ}
    (high : Fin m → Bool) (k : ℕ) (a b q K : ℝ)
    (A : IntegerTensor m T) (hq : 0 ≤ q) (ha : q ≤ 2*a)
    (hlarge : 4*(Fintype.card (Cell m T) : ℝ)*K ≤ q)
    (hclose : ∀ e, |(A e : ℝ)-constantTwoLayer high k a b e| ≤ K) :
    ∀ e, highCount high e=k → q/(4*(Fintype.card (Cell m T) : ℝ)) ≤ (A e : ℝ) := by
  intro e he
  have hmem : e ∈ layerCells high k := by simp [layerCells, he]
  have hM : 0 < (layerCells (T := T) high k).card := Finset.card_pos.mpr ⟨e,hmem⟩
  have hMN : (layerCells (T := T) high k).card ≤ Fintype.card (Cell m T) :=
    Finset.card_le_univ _
  apply bounded_uniform_cell_active (a := a) (M := ((layerCells (T := T) high k).card : ℝ))
    hq (by exact_mod_cast hM)
    (by exact_mod_cast hMN) ha hlarge
  rw [← (constant_two_layer_values high k a b e).1 he]
  exact hclose e

/-- The upper layer has the same bound when its mass is also dominant.
There is no such assertion for a bounded upper mass. -/
theorem constant_reference_upper_activity {m T : ℕ}
    (high : Fin m → Bool) (k : ℕ) (a b q K : ℝ)
    (A : IntegerTensor m T) (hq : 0 ≤ q) (hb : q ≤ 2*b)
    (hlarge : 4*(Fintype.card (Cell m T) : ℝ)*K ≤ q)
    (hclose : ∀ e, |(A e : ℝ)-constantTwoLayer high k a b e| ≤ K) :
    ∀ e, highCount high e=k+1 → q/(4*(Fintype.card (Cell m T) : ℝ)) ≤ (A e : ℝ) := by
  intro e he
  have hmem : e ∈ layerCells high (k+1) := by simp [layerCells, he]
  have hM : 0 < (layerCells (T := T) high (k+1)).card := Finset.card_pos.mpr ⟨e,hmem⟩
  have hMN : (layerCells (T := T) high (k+1)).card ≤ Fintype.card (Cell m T) :=
    Finset.card_le_univ _
  apply bounded_uniform_cell_active (a := b) (M := ((layerCells (T := T) high (k+1)).card : ℝ))
    hq (by exact_mod_cast hM)
    (by exact_mod_cast hMN) hb hlarge
  rw [← (constant_two_layer_values high k a b e).2 he]
  exact hclose e

end DegreeSix.GeneralTensor
