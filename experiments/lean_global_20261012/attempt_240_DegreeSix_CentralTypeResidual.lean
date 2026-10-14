import DegreeSix.NearIntegerCentrality
import DegreeSix.NearModeResidualBound

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def firstTypeTensor (A : RealTensor) (σ : HighTypes) : RealTensor :=
  fun e => if cellHigh σ e=1 then A e else 0

theorem first_type_margin_bounds (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (σ : HighTypes) (r : Fin 3) (i : Labels) :
    0 ≤ margin (firstTypeTensor A σ) r i ∧ margin (firstTypeTensor A σ) r i ≤ margin A r i := by
  constructor
  · exact (margin_bounds (fun e => by unfold firstTypeTensor; split <;> simp_all only [le_refl]) r i).1
  · unfold margin
    apply Finset.sum_le_sum
    intro e _
    by_cases he : coordinate e r=i
    · simp only [he,ite_true]
      unfold firstTypeTensor
      split <;> simp_all only [le_refl]
    · simp only [he,ite_false,le_refl]

theorem two_level_cell_product (σ : HighTypes) (t : ℝ) (e : Cell) :
    twoLevelProfile σ t 0 e.1*twoLevelProfile σ t 1 e.2.1*twoLevelProfile σ t 2 e.2.2=
      (cubeNormalizer t)^3*t^(cellHigh σ e) := by
  unfold twoLevelProfile cellHigh
  simp only [pow_add]
  ring

theorem central_type_cell_weight (A : RealTensor) (σ : HighTypes)
    (hcentral : ∀ e, ¬centralTypesCell σ e → A e=0) (t : ℝ) (e : Cell) :
    weightedTensor A (twoLevelProfile σ t) e=
      (cubeNormalizer t)^3*(t*firstTypeTensor A σ e+t^2*(A e-firstTypeTensor A σ e)) := by
  unfold weightedTensor
  rw [two_level_cell_product]
  by_cases h1 : cellHigh σ e=1
  · simp only [firstTypeTensor,h1,ite_true,pow_one,sub_self,mul_zero,add_zero]
    ring
  · by_cases h2 : cellHigh σ e=2
    · simp [firstTypeTensor,h2]
      ring
    · have hz := hcentral e (by intro hc; rcases hc with hh | hh; exact h1 hh; exact h2 hh)
      simp only [hz,firstTypeTensor,h1,ite_false,zero_mul,sub_zero,mul_zero,add_zero]

theorem central_type_weighted_margin (A : RealTensor) (σ : HighTypes)
    (hcentral : ∀ e, ¬centralTypesCell σ e → A e=0) (t : ℝ) (r : Fin 3) (i : Labels) :
    margin (weightedTensor A (twoLevelProfile σ t)) r i=
      (cubeNormalizer t)^3*(t*margin (firstTypeTensor A σ) r i+
        t^2*(margin A r i-margin (firstTypeTensor A σ) r i)) := by
  have heq (e : Cell) :
      (if coordinate e r=i then weightedTensor A (twoLevelProfile σ t) e else 0)=
      (cubeNormalizer t)^3*(t*(if coordinate e r=i then firstTypeTensor A σ e else 0)+
        t^2*((if coordinate e r=i then A e else 0)-(if coordinate e r=i then firstTypeTensor A σ e else 0))) := by
    by_cases he : coordinate e r=i
    · simp only [he,ite_true]
      exact central_type_cell_weight A σ hcentral t e
    · simp only [he,ite_false,sub_self,mul_zero,add_zero]
  unfold margin
  simp only [heq,mul_add,mul_sub,Finset.sum_add_distrib,Finset.sum_sub_distrib,← Finset.mul_sum]
  ring

theorem central_type_evaluation (q : ℝ) (A : RealTensor) (σ : HighTypes)
    (hcentral : ∀ e, ¬centralTypesCell σ e → A e=0)
    (hmass : mass A=16*q+10)
    (hmoment : (∑ e, A e*(cellHigh σ e : ℝ))=30*(q+1))
    {t : ℝ} (ht : 0 ≤ t) : evaluate A (twoLevelProfile σ t)=scalarQuotient q t := by
  have hcell (e : Cell) : A e*t^(cellHigh σ e)=A e*layerChord t (cellHigh σ e) := by
    by_cases hc : centralTypesCell σ e
    · rcases hc with hc | hc <;> simp only [hc,layerChord] <;> norm_num
    · rw [hcentral e hc]
      simp only [zero_mul]
  rw [evaluate_two_level]
  simp only [hcell]
  rw [layer_chord_sum_identity q A σ t hmass hmoment,cube_normalizer_cube ht]
  unfold scalarQuotient
  ring

theorem two_level_profile_positive (σ : HighTypes) {t : ℝ} (ht : 0 < t) :
    ∀ r i, 0 < twoLevelProfile σ t r i := by
  have hc : 0 < cubeNormalizer t := Real.rpow_pos_of_pos
    (one_div_pos.mpr (scalar_denominator_positive ht.le)) _
  intro r i
  exact mul_pos hc (pow_pos ht _)

theorem two_level_profile_cube_lower (σ : HighTypes) {t : ℝ}
    (ht : 1 ≤ t) (hu : t ≤ 7/6) (r : Fin 3) (i : Labels) :
    1/64 ≤ (twoLevelProfile σ t r i)^3 := by
  have h := two_level_profile_quarter_lower σ ht hu r i
  have hc := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 1/4) h 3
  norm_num at hc
  exact hc

/-- Weighted derivative formula before individual balancing. It uses only
    central support; the degree D and first-layer degree F are actual margins. -/
theorem central_type_residual_formula (A : RealTensor) (σ : HighTypes)
    (hcentral : ∀ e, ¬centralTypesCell σ e → A e=0) {t : ℝ} (ht : 0 < t)
    (value : ℝ) (r : Fin 3) (i : Labels) :
    value+modeResidual A (twoLevelProfile σ t) value r i=
      (t*margin (firstTypeTensor A σ) r i+t^2*(margin A r i-margin (firstTypeTensor A σ) r i))/
        t^(3*σ r i) := by
  rw [modeResidual,central_type_weighted_margin A σ hcentral]
  simp only [twoLevelProfile,mul_pow,← pow_mul]
  have hc : cubeNormalizer t ≠ 0 := ne_of_gt (Real.rpow_pos_of_pos
    (one_div_pos.mpr (scalar_denominator_positive ht.le)) _)
  field_simp [hc,ne_of_gt ht]
  ring

end DegreeSix.Tensor
