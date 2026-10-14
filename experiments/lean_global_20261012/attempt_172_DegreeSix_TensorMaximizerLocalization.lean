import DegreeSix.TensorIntegerNormUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

/-- A curved tangent localizes every point at least as good as its
    reference, without assuming positivity of its coordinates. -/
theorem curved_tangent_localization (y g p : Potential) (L G c : ℝ)
    (hc : 0 < c) (hg : ∀ r i, |g r i| ≤ G)
    {v : ℝ} (hgood : L ≤ v)
    (hcurve : v+c*squaredDisplacement p y ≤
      L+∑ r, ∑ i, g r i*cubicDisplacement p y r i) :
    squaredDisplacement p y ≤ 48*G^2/c^2 := by
  have hb : (∑ r, ∑ i, (g r i*cubicDisplacement p y r i-
      (c/2)*(cubicDisplacement p y r i)^2)) ≤ 48*G^2/(4*(c/2)) := by
    calc
      _ ≤ ∑ _r : Fin 3, ∑ _i : Labels, (G^2/(4*(c/2))) :=
        Finset.sum_le_sum (fun r _ => Finset.sum_le_sum
          (fun i _ => bounded_quadratic_envelope (hg r i) (by positivity) _))
      _ = _ := by
        simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
        ring
  simp only [Finset.sum_sub_distrib,← Finset.mul_sum] at hb
  have hm := mul_le_mul_of_nonneg_left hb (show 0 ≤ 2*c by positivity)
  have he : 2*c*(48*G^2/(4*(c/2)))=48*G^2 := by field_simp; ring
  rw [he] at hm
  have hgain : c*squaredDisplacement p y ≤ ∑ r, ∑ i, g r i*cubicDisplacement p y r i := by
    linarith
  have hgainm := mul_le_mul_of_nonneg_left hgain hc.le
  apply (le_div_iff₀ (pow_pos hc 2)).mpr
  dsimp [squaredDisplacement] at hgainm ⊢
  nlinarith only [hm,hgainm]

theorem displacement_coordinate_le (p y : Potential) (r : Fin 3) (i : Labels) :
    (cubicDisplacement p y r i)^2 ≤ squaredDisplacement p y := by
  calc
    _ ≤ ∑ j, (cubicDisplacement p y r j)^2 :=
      Finset.single_le_sum (fun j _ => sq_nonneg _) (Finset.mem_univ i)
    _ ≤ squaredDisplacement p y :=
      Finset.single_le_sum (fun s _ => Finset.sum_nonneg (fun j _ => sq_nonneg _))
        (Finset.mem_univ r)

/-- Explicit common interior region obtained from a global displacement
    estimate. Interiority of the competing profile is a conclusion. -/
theorem displacement_forces_interior {t : ℝ} (ht : 1 ≤ t) (hu : t ≤ 7/6)
    (p : Potential) (hsmall : squaredDisplacement p (normalizedReference t) < 1/4096)
    (r : Fin 3) (i : Labels) : 1/64 < (p r i)^3 := by
  have hy := normalized_reference_cube_lower ht hu r i
  have hd := displacement_coordinate_le p (normalizedReference t) r i
  unfold cubicDisplacement at hd
  by_contra h
  have hx : (p r i)^3 ≤ 1/64 := le_of_not_gt h
  have hgap : 1/64 ≤ (normalizedReference t r i)^3-(p r i)^3 := by linarith
  nlinarith [sq_nonneg ((normalizedReference t r i)^3-(p r i)^3-1/64)]

def localizationConstant (κ R : ℝ) : ℝ := 48*(2*R/3)^2*(83165184/κ)^2

/-- Every independent unit profile at least as good as the scalar reference
    is O(q^-2) close in cubic coordinates. All centrality, positivity and
    bounded-profile hypotheses are explicit. -/
theorem central_reference_localization (q : ℕ) (hq : 6 ≤ q) (B : Weights)
    (hn : ∀ l i j k, 0 ≤ B l i j k)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    {κ R : ℝ} (hκ : 0 < κ) (hR : 0 ≤ R)
    (hl : ∀ e, centralCell e → κ*(q : ℝ) ≤ mergedTensor B e)
    (hd : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i| ≤ R)
    {p : Potential} (hp : p ∈ unitDomain)
    (hgood : relaxedMinimum q ≤ evaluate (mergedTensor B) p) :
    squaredDisplacement p (normalizedReference (scalarParameter q)) ≤
      localizationConstant κ R/(q : ℝ)^4 := by
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have ht := scalar_parameter_small_bounds q hq
  have hspec := scalar_parameter_spec q hq
  have hg := central_residual_bound hqp ht.1 (by linarith [ht.2])
    (by linarith [hspec.2.1]) hR B hd
  have hcurve := global_curvature_manuscript_constant (merged_nonnegative hn)
    (show 0 ≤ κ*(q : ℝ) by positivity) ht.1 ht.2 hl hp
  rw [central_tangent_exact q B hs htotal ht.1 hspec.2.2 hp] at hcurve
  have hgood' : scalarQuotient q (scalarParameter q) ≤ evaluate (mergedTensor B) p := by
    simpa only [relaxed_minimum_eq_scalar q hq,scalarReference] using hgood
  have h := curved_tangent_localization (normalizedReference (scalarParameter q))
    (centralResidual q (scalarParameter q) B) p (scalarQuotient q (scalarParameter q))
    (2*R/(3*(q : ℝ))) (κ*(q : ℝ)/83165184) (by positivity) hg hgood' hcurve
  have he : 48*(2*R/(3*(q : ℝ)))^2/(κ*(q : ℝ)/83165184)^2=
      localizationConstant κ R/(q : ℝ)^4 := by
    unfold localizationConstant
    field_simp; ring
  rwa [he] at h

theorem central_maximizer_localization (q : ℕ) (hq : 6 ≤ q) (B : Weights)
    (hn : ∀ l i j k, 0 ≤ B l i j k)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    {κ R : ℝ} (hκ : 0 < κ) (hR : 0 ≤ R)
    (hl : ∀ e, centralCell e → κ*(q : ℝ) ≤ mergedTensor B e)
    (hd : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i| ≤ R)
    {p : Potential} (hp : p ∈ unitDomain) (hmax : evaluate (mergedTensor B) p=norm (mergedTensor B)) :
    squaredDisplacement p (normalizedReference (scalarParameter q)) ≤
      localizationConstant κ R/(q : ℝ)^4 := by
  apply central_reference_localization q hq B hn hs htotal hκ hR hl hd hp
  rw [hmax,relaxed_minimum_eq_scalar q hq]
  change scalarQuotient q (scalarParameter q) ≤ norm (mergedTensor B)
  rw [← evaluate_central_reference q B hs htotal (by linarith [(scalar_parameter_spec q hq).1])]
  exact evaluate_le_norm (normalized_reference_mem (scalar_parameter_small_bounds q hq).1)

end DegreeSix.Tensor
