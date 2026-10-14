import DegreeSix.TensorBalancedDegrees
import Mathlib.Analysis.SpecialFunctions.Pow.Real

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

abbrev HighTypes := Fin 3 → Labels → ℕ

def cubeNormalizer (t : ℝ) : ℝ := (1/scalarDenominator t)^((3 : ℝ)⁻¹)

def twoLevelProfile (σ : HighTypes) (t : ℝ) : Potential :=
  fun r i => cubeNormalizer t*t^(σ r i)

def cellHigh (σ : HighTypes) (e : Cell) : ℕ := σ 0 e.1+σ 1 e.2.1+σ 2 e.2.2

theorem cube_normalizer_nonnegative {t : ℝ} (ht : 0≤t) : 0≤cubeNormalizer t :=
  Real.rpow_nonneg (le_of_lt (one_div_pos.mpr (scalar_denominator_positive ht))) _

theorem cube_normalizer_cube {t : ℝ} (ht : 0≤t) :
    (cubeNormalizer t)^3=1/scalarDenominator t :=
  Real.rpow_inv_natCast_pow (le_of_lt (one_div_pos.mpr (scalar_denominator_positive ht)))
    (by decide : (3 : ℕ)≠0)

theorem binary_scaled_cube (a t : ℝ) (n : ℕ) (hn : n≤1) :
    (a*t^n)^3=a^3*(1+(t^3-1)*(n : ℝ)) := by
  interval_cases n <;> norm_num [mul_pow]

/-- Ten high types in each independent mode give a genuine l3 unit test.
    The high sets may differ between modes and need not be canonical. -/
theorem two_level_profile_mem (σ : HighTypes) (hσ : ∀ r i, σ r i≤1)
    (hs : ∀ r, (∑ i, σ r i)=10) {t : ℝ} (ht : 0≤t) :
    twoLevelProfile σ t∈unitDomain := by
  refine ⟨fun r i => mul_nonneg (cube_normalizer_nonnegative ht) (pow_nonneg ht _),?_⟩
  intro r
  have hc : (∑ i, (twoLevelProfile σ t r i)^3)=
      (cubeNormalizer t)^3*(6+10*t^3) := by
    simp only [twoLevelProfile,binary_scaled_cube _ _ _ (hσ r _),
      ← Finset.mul_sum,Finset.sum_add_distrib,Finset.sum_const,Finset.card_univ,
      Fintype.card_fin,nsmul_eq_mul,← Nat.cast_sum,hs,Nat.cast_ofNat]
    ring
  rw [hc,cube_normalizer_cube ht]
  change (1/scalarDenominator t)*scalarDenominator t=1
  exact one_div_mul_cancel (ne_of_gt (scalar_denominator_positive ht))

theorem cell_high_bound {σ : HighTypes} (hσ : ∀ r i, σ r i≤1) (e : Cell) :
    cellHigh σ e≤3 := by
  unfold cellHigh
  have h0 := hσ 0 e.1
  have h1 := hσ 1 e.2.1
  have h2 := hσ 2 e.2.2
  omega

theorem evaluate_two_level (σ : HighTypes) (A : RealTensor) (t : ℝ) :
    evaluate A (twoLevelProfile σ t)=
      (cubeNormalizer t)^3*(∑ e, A e*t^(cellHigh σ e)) := by
  unfold evaluate twoLevelProfile cellHigh
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  simp only [pow_add]
  ring

theorem all_margin_test (A : RealTensor) (f : Potential) :
    (∑ r, ∑ i, margin A r i*f r i)=
      ∑ e, A e*(f 0 e.1+f 1 e.2.1+f 2 e.2.2) := by
  simp only [margin_test]
  rw [Fin.sum_univ_three]
  simp only [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  simp [coordinate]
  ring

/-- The lower chord through layers1 and2 is valid on all four layers;
    this does not assume central support of the competing tensor. -/
theorem layer_chord_lower {t : ℝ} (ht : 0≤t) (j : ℕ) (hj : j≤3) :
    (2-(j : ℝ))*t+((j : ℝ)-1)*t^2≤t^j := by
  interval_cases j <;> norm_num
  · nlinarith [sq_nonneg (t-1)]
  · nlinarith [mul_nonneg ht (sq_nonneg (t-1))]

theorem layer_sum_lower {A : RealTensor} (hA : ∀ e, 0≤A e)
    (σ : HighTypes) (hσ : ∀ r i, σ r i≤1) {t : ℝ} (ht : 0≤t) :
    (2*mass A-(∑ e, A e*(cellHigh σ e : ℝ)))*t+
      ((∑ e, A e*(cellHigh σ e : ℝ))-mass A)*t^2≤∑ e, A e*t^(cellHigh σ e) := by
  have h := Finset.sum_le_sum (s := Finset.univ) (fun e _ =>
    mul_le_mul_of_nonneg_left (layer_chord_lower ht _ (cell_high_bound hσ e)) (hA e))
  have he : (∑ e, A e*((2-(cellHigh σ e : ℝ))*t+((cellHigh σ e : ℝ)-1)*t^2))=
      (2*mass A-(∑ e, A e*(cellHigh σ e : ℝ)))*t+
        ((∑ e, A e*(cellHigh σ e : ℝ))-mass A)*t^2 := by
    calc
      _ = ∑ e, ((2*t-t^2)*A e+(t^2-t)*(A e*(cellHigh σ e : ℝ))) := by
        apply Finset.sum_congr rfl
        intro e _
        ring
      _ = (2*t-t^2)*mass A+(t^2-t)*(∑ e, A e*(cellHigh σ e : ℝ)) := by
        rw [Finset.sum_add_distrib,← Finset.mul_sum,← Finset.mul_sum]
        rfl
      _ = _ := by ring
  rw [he] at h
  exact h

end DegreeSix.Tensor
