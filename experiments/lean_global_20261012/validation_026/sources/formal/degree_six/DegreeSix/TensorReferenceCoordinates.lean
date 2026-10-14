import DegreeSix.TensorRelaxationScalar
import DegreeSix.CentralGraphEnergy

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.Balancing

def normalizedReference (t : ℝ) : Potential := twoLevelProfile highIndicator t

theorem normalized_reference_mem {t : ℝ} (ht : 1 ≤ t) :
    normalizedReference t ∈ unitDomain :=
  two_level_profile_mem highIndicator high_indicator_binary high_indicator_sum (by linarith)

theorem normalized_reference_positive {t : ℝ} (ht : 1 ≤ t) :
    ∀ r i, 0 < normalizedReference t r i := by
  have ht0 : 0 ≤ t := by linarith
  have hc : 0 < cubeNormalizer t :=
    Real.rpow_pos_of_pos (one_div_pos.mpr (scalar_denominator_positive ht0)) _
  intro r i
  exact mul_pos hc (pow_pos (by linarith : 0<t) _)

theorem scalar_denominator_le_thirty_two {t : ℝ} (ht : 1 ≤ t) (hu : t ≤ 7/6) :
    scalarDenominator t ≤ 32 := by
  have hp : t^3 ≤ (7/6 : ℝ)^3 := by gcongr
  unfold scalarDenominator
  norm_num at hp
  linarith

theorem normalized_reference_cube_lower {t : ℝ} (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (r : Fin 3) (i : Labels) : 1/32 ≤ (normalizedReference t r i)^3 := by
  have ht0 : 0 ≤ t := by linarith
  have hd := scalar_denominator_positive ht0
  have hdu := scalar_denominator_le_thirty_two ht hu
  have hinv : (1/32 : ℝ) ≤ 1/scalarDenominator t := by
    apply (le_div_iff₀ hd).mpr
    linarith
  have hn := high_indicator_binary r i
  have hs : highIndicator r i=0 ∨ highIndicator r i=1 := by omega
  rcases hs with hs | hs
  · simpa only [normalizedReference,twoLevelProfile,hs,pow_zero,mul_one,
      cube_normalizer_cube ht0] using hinv
  · simp only [normalizedReference,twoLevelProfile,hs,pow_one,mul_pow,
      cube_normalizer_cube ht0]
    have hp : 1 ≤ t^3 := by nlinarith [sq_nonneg (t-1),mul_nonneg ht0 (sq_nonneg (t-1))]
    have hi : 0 ≤ 1/scalarDenominator t := (one_div_pos.mpr hd).le
    nlinarith

theorem reference_ratio_bounds {t : ℝ} (ht : 1 ≤ t) (hu : t ≤ 7/6)
    {p : Potential} (hp : p ∈ unitDomain) (r : Fin 3) (i : Labels) :
    0 ≤ divideProfile p (normalizedReference t) r i ∧
      divideProfile p (normalizedReference t) r i ≤ 4 := by
  have hy := normalized_reference_positive ht r i
  have hyl := normalized_reference_cube_lower ht hu r i
  have hx := unit_coordinate_bounds hp r i
  let z := divideProfile p (normalizedReference t) r i
  have hz : 0 ≤ z := div_nonneg hx.1 hy.le
  have he : z^3*(normalizedReference t r i)^3=(p r i)^3 := by
    dsimp [z,divideProfile]
    field_simp
  have hx3 : (p r i)^3 ≤ 1 := by
    calc
      _ ≤ (1 : ℝ)^3 := by gcongr <;> first | exact hx.1 | exact hx.2
      _ = 1 := by norm_num
  have hz3 : z^3 ≤ 32 := by
    have hm := mul_le_mul_of_nonneg_left hyl (pow_nonneg hz 3)
    rw [he] at hm
    nlinarith
  refine ⟨hz,?_⟩
  by_contra h
  have h4 : 4<z := lt_of_not_ge h
  have hmul := mul_nonneg (sub_nonneg.mpr h4.le)
    (by positivity : 0 ≤ z^2+4*z+16)
  nlinarith

theorem scalar_parameter_small_bounds (q : ℕ) (hq : 6 ≤ q) :
    1 ≤ scalarParameter q ∧ scalarParameter q ≤ 7/6 := by
  have ht := scalar_parameter_spec q hq
  have hqr : (6 : ℝ) ≤ q := by exact_mod_cast hq
  have hqp : 0 < (q : ℝ) := by linarith
  have hi : 1/(q : ℝ) ≤ (1/6 : ℝ) := by
    apply (div_le_iff₀ hqp).mpr
    linarith
  exact ⟨ht.1.le,by linarith [ht.2.1]⟩

theorem normalized_reference_product {t : ℝ} (ht : 0 ≤ t) (e : Cell) :
    normalizedReference t 0 e.1*normalizedReference t 1 e.2.1*
      normalizedReference t 2 e.2.2=t^(cellHigh highIndicator e)/scalarDenominator t := by
  calc
    _ = (cubeNormalizer t)^3*t^(cellHigh highIndicator e) := by
      simp only [normalizedReference,twoLevelProfile,cellHigh,pow_add]
      ring
    _ = _ := by rw [cube_normalizer_cube ht]; ring

theorem normalized_reference_product_lower {t : ℝ} (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (e : Cell) : 1/32 ≤ normalizedReference t 0 e.1*normalizedReference t 1 e.2.1*
      normalizedReference t 2 e.2.2 := by
  have ht0 : 0 ≤ t := by linarith
  rw [normalized_reference_product ht0]
  apply (le_div_iff₀ (scalar_denominator_positive ht0)).mpr
  have hp : 1 ≤ t^(cellHigh highIndicator e) := one_le_pow₀ ht
  linarith [scalar_denominator_le_thirty_two ht hu]


end DegreeSix.Tensor
