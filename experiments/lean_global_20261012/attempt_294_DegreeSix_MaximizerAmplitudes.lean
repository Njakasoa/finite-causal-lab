import DegreeSix.TensorMaximizerLocalization
import DegreeSix.UnitAmplitudeRescaling

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def scaledRelativeAmplitude (q : ℕ) (y p : Potential) : Potential :=
  fun r i => (q : ℝ)^2*(p r i/y r i-1)

theorem relative_amplitude_cube_square_bound {u : ℝ} (hu : 0≤u) :
    (u-1)^2≤(u^3-1)^2 := by
  have ht : 1≤u^2+u+1 := by nlinarith [sq_nonneg u]
  have ht2 : 1≤(u^2+u+1)^2 := by nlinarith
  have h := mul_nonneg (sq_nonneg (u-1)) (sub_nonneg.mpr ht2)
  nlinarith only [h]

theorem relative_amplitude_displacement_bound {p y : ℝ} (hp : 0≤p) (hy : 0<y)
    (hyl : 1/32≤y^3) : (p/y-1)^2≤1024*(p^3-y^3)^2 := by
  have hz : 0≤p/y := div_nonneg hp hy.le
  have hb := relative_amplitude_cube_square_bound hz
  have he : y^3*((p/y)^3-1)=p^3-y^3 := by field_simp; ring
  have hys : (1/1024 : ℝ)≤(y^3)^2 := by nlinarith
  have hm := mul_le_mul_of_nonneg_right hys (sq_nonneg ((p/y)^3-1))
  have hes : (y^3)^2*((p/y)^3-1)^2=(p^3-y^3)^2 := by rw [← mul_pow,he]
  rw [hes] at hm
  nlinarith only [hb,hm]

/-- The actual profile is recovered exactly from its scaled relative
    amplitude; there is no additional normalizer or assumed representation. -/
theorem scaled_relative_amplitude_reconstruct (q : ℕ) (hq : 0<q) (y p : Potential)
    (hy : ∀ r i, 0<y r i) : amplitudeTest q y (scaledRelativeAmplitude q y p)=p := by
  funext r i
  have hqn : (q : ℝ)≠0 := by exact_mod_cast (ne_of_gt hq)
  have hyn := ne_of_gt (hy r i)
  simp only [amplitudeTest,amplitudeProfile,scaledRelativeAmplitude,Pi.smul_apply,smul_eq_mul]
  field_simp
  ring

/-- Pointwise bound on every true maximizer's scaled amplitude. Competitor
    coordinates may be zero; the reference and central-cell hypotheses are
    precisely those of the compiled global localization theorem. -/
theorem central_maximizer_amplitude_square_bound (q : ℕ) (hq : 6≤q) (B : Weights)
    (hn : ∀ a i j k, 0≤B a i j k)
    (hs : ∀ a i j k, ¬allowed a i j k → B a i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    {κ R : ℝ} (hκ : 0<κ) (hR : 0≤R)
    (hl : ∀ e, centralCell e → κ*(q : ℝ)≤mergedTensor B e)
    (hd : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i|≤R)
    {p : Potential} (hp : p∈unitDomain) (hmax : evaluate (mergedTensor B) p=norm (mergedTensor B))
    (r : Fin 3) (i : Labels) :
    (scaledRelativeAmplitude q (normalizedReference (scalarParameter q)) p r i)^2≤
      1024*localizationConstant κ R := by
  have ht := scalar_parameter_small_bounds q hq
  have hb := relative_amplitude_displacement_bound (hp.1 r i)
    (normalized_reference_positive ht.1 r i) (normalized_reference_cube_lower ht.1 ht.2 r i)
  have hc := displacement_coordinate_le p (normalizedReference (scalarParameter q)) r i
  have hloc := central_maximizer_localization q hq B hn hs hm hκ hR hl hd hp hmax
  have hq0 : 0<(q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have hm1 := mul_le_mul_of_nonneg_left (hb.trans (mul_le_mul_of_nonneg_left hc (by norm_num)))
    (pow_nonneg hq0.le 4)
  have hm2 := mul_le_mul_of_nonneg_left hloc (pow_nonneg hq0.le 4)
  have he : (q : ℝ)^4*(localizationConstant κ R/(q : ℝ)^4)=localizationConstant κ R := by field_simp
  rw [he] at hm2
  dsimp only [scaledRelativeAmplitude,cubicDisplacement] at hm1 ⊢
  nlinarith only [hm1,hm2]

end DegreeSix.Tensor
