import DegreeSix.GeneralTensorScalarLower

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

def layerChordDefectAt (z : ℝ) (k j : ℕ) : ℝ := z^j-layerChordAt z k j

theorem chord_defect_nonnegative {z : ℝ} (hz : 1 ≤ z) (k j : ℕ) :
    0 ≤ layerChordDefectAt z k j := sub_nonneg.mpr (power_chord_lower hz k j)

theorem chord_defect_succ (z : ℝ) (k j : ℕ) :
    layerChordDefectAt z k (j+1)-layerChordDefectAt z k j =
      (z^j-z^k)*(z-1) := by
  unfold layerChordDefectAt layerChordAt
  simp only [Nat.cast_add, Nat.cast_one, pow_succ]
  ring

/-- Strictness of the integer exponential chord away from both adjacent
    contact layers; this includes every natural layer and k=0. -/
theorem power_chord_strict {z : ℝ} (hz : 1 < z) (k j : ℕ)
    (hj : j ≠ k) (hj1 : j ≠ k+1) : layerChordAt z k j < z^j := by
  have hg : 0 < layerChordDefectAt z k j := by
    by_cases h : j < k
    · have hp : z^j < z^k := pow_lt_pow_right₀ hz h
      have hs : layerChordDefectAt z k (j+1)-layerChordDefectAt z k j < 0 := by
        rw [chord_defect_succ]
        exact mul_neg_of_neg_of_pos (sub_neg.mpr hp) (sub_pos.mpr hz)
      have hn := chord_defect_nonnegative hz.le k (j+1)
      linarith
    · have hpred : k < j-1 := by omega
      have hp : z^k < z^(j-1) := pow_lt_pow_right₀ hz hpred
      have hs : 0 < layerChordDefectAt z k ((j-1)+1)-layerChordDefectAt z k (j-1) := by
        rw [chord_defect_succ]
        exact mul_pos (sub_pos.mpr hp) (sub_pos.mpr hz)
      rw [show (j-1)+1=j by omega] at hs
      have hn := chord_defect_nonnegative hz.le k (j-1)
      linarith
  exact sub_pos.mp hg

theorem power_chord_eq_iff {z : ℝ} (hz : 1 < z) (k j : ℕ) :
    layerChordAt z k j = z^j ↔ j=k ∨ j=k+1 := by
  constructor
  · intro he
    by_contra hn
    have h := not_or.mp hn
    exact (ne_of_lt (power_chord_strict hz k j h.1 h.2)) he
  · rintro (rfl | rfl)
    · simp [layerChordAt]
    · unfold layerChordAt
      simp only [Nat.cast_add, Nat.cast_one]
      ring

/-- Equality in the weighted chord bound forces genuine zero cells outside
    the two contact layers, with real nonnegative weights. -/
theorem zero_chord_defect_forces_support {α : Type*} [Fintype α]
    (A : α → ℝ) (hA : ∀ e, 0 ≤ A e) (j : α → ℕ)
    {z : ℝ} (hz : 1 < z) (k : ℕ)
    (hs : (∑ e, A e*layerChordDefectAt z k (j e))=0) :
    ∀ e, j e ≠ k → j e ≠ k+1 → A e=0 := by
  classical
  intro e he he1
  have hp : 0 < layerChordDefectAt z k (j e) :=
    sub_pos.mpr (power_chord_strict hz k (j e) he he1)
  have hle : A e*layerChordDefectAt z k (j e) ≤ 0 := by
    rw [← hs]
    exact Finset.single_le_sum
      (fun f _ => mul_nonneg (hA f) (chord_defect_nonnegative hz.le k (j f)))
      (Finset.mem_univ e)
  have heq : A e*layerChordDefectAt z k (j e)=0 :=
    le_antisymm hle (mul_nonneg (hA e) hp.le)
  exact (mul_eq_zero.mp heq).resolve_right (ne_of_gt hp)

end DegreeSix.GeneralTensor
