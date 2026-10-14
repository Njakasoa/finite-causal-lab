import DegreeSix.ScalarLevelGap

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def centralTypesCell (σ : HighTypes) (e : Cell) : Prop := cellHigh σ e=1 ∨ cellHigh σ e=2

def layerChord (t : ℝ) (j : ℕ) : ℝ := (2-(j : ℝ))*t+((j : ℝ)-1)*t^2

def layerChordGap (t : ℝ) (j : ℕ) : ℝ := t^j-layerChord t j

theorem layer_chord_gap_nonnegative {t : ℝ} (ht : 0 ≤ t) (j : ℕ) (hj : j ≤ 3) :
    0 ≤ layerChordGap t j := sub_nonneg.mpr (layer_chord_lower ht j hj)

theorem layer_chord_gap_outer_lower {t : ℝ} (ht : 1 ≤ t) (j : ℕ) (hj : j ≤ 3)
    (h1 : j ≠ 1) (h2 : j ≠ 2) : (t-1)^2 ≤ layerChordGap t j := by
  interval_cases j <;> norm_num [layerChordGap,layerChord] at * <;>
    nlinarith only [ht,mul_nonneg (sub_nonneg.mpr ht) (sq_nonneg (t-1))]

/-- Only group degree sums are needed for the scalar chord, not individual
    balance or central support. The identity is purely algebraic. -/
theorem layer_chord_sum_identity (q : ℝ) (A : RealTensor) (σ : HighTypes) (t : ℝ)
    (hmass : mass A=16*q+10)
    (hmoment : (∑ e, A e*(cellHigh σ e : ℝ))=30*(q+1)) :
    (∑ e, A e*layerChord t (cellHigh σ e))=scalarNumerator q t := by
  calc
    _ = ∑ e, ((2*t-t^2)*A e+(t^2-t)*(A e*(cellHigh σ e : ℝ))) := by
      apply Finset.sum_congr rfl
      intro e _
      unfold layerChord
      ring
    _ = (2*t-t^2)*mass A+(t^2-t)*(∑ e, A e*(cellHigh σ e : ℝ)) := by
      rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum]
      rfl
    _ = _ := by rw [hmass,hmoment]; unfold scalarNumerator; ring

theorem layer_gap_sum_identity (q : ℝ) (A : RealTensor) (σ : HighTypes) (t : ℝ)
    (hmass : mass A=16*q+10)
    (hmoment : (∑ e, A e*(cellHigh σ e : ℝ))=30*(q+1)) :
    (∑ e, A e*layerChordGap t (cellHigh σ e))=
      (∑ e, A e*t^(cellHigh σ e))-scalarNumerator q t := by
  simp only [layerChordGap,mul_sub,Finset.sum_sub_distrib]
  rw [layer_chord_sum_identity q A σ t hmass hmoment]

/-- A single outer cell of mass at least one forces a scalar numerator gap.
    All other cells enter only through nonnegativity and the group moment. -/
theorem noncentral_cell_numerator_gap (q : ℝ) (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (σ : HighTypes) (hσ : ∀ r i, σ r i ≤ 1) {t : ℝ} (ht : 1 ≤ t)
    (hmass : mass A=16*q+10)
    (hmoment : (∑ e, A e*(cellHigh σ e : ℝ))=30*(q+1))
    (e : Cell) (he : ¬centralTypesCell σ e) (hentry : 1 ≤ A e) :
    (t-1)^2 ≤ (∑ e, A e*t^(cellHigh σ e))-scalarNumerator q t := by
  have ht0 : 0 ≤ t := by linarith
  have houter := not_or.mp he
  have hgap := layer_chord_gap_nonnegative ht0 (cellHigh σ e) (cell_high_bound hσ e)
  calc
    _ ≤ layerChordGap t (cellHigh σ e) :=
      layer_chord_gap_outer_lower ht _ (cell_high_bound hσ e) houter.1 houter.2
    _ ≤ A e*layerChordGap t (cellHigh σ e) := by nlinarith only [mul_le_mul_of_nonneg_right hentry hgap]
    _ ≤ ∑ f, A f*layerChordGap t (cellHigh σ f) :=
      Finset.single_le_sum (s := Finset.univ)
        (f := fun f : Cell => A f*layerChordGap t (cellHigh σ f))
        (fun f _ => mul_nonneg (hA f) (layer_chord_gap_nonnegative ht0 _ (cell_high_bound hσ f)))
        (Finset.mem_univ e)
    _ = _ := layer_gap_sum_identity q A σ t hmass hmoment

end DegreeSix.Tensor
