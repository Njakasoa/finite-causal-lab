import DegreeSix.ReferenceHessianLimit
import DegreeSix.TensorMaximizerLocalization
import DegreeSix.TensorProbabilitySegments

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem probability_displacement_norm_le (p y : Potential) :
    ‖cubeCoordinates p-cubeCoordinates y‖≤Real.sqrt (squaredDisplacement p y) := by
  apply pi_norm_le_iff_of_nonneg (Real.sqrt_nonneg _) |>.mpr
  intro r
  apply pi_norm_le_iff_of_nonneg (Real.sqrt_nonneg _) |>.mpr
  intro i
  change |(p r i)^3-(y r i)^3|≤_
  exact Real.abs_le_sqrt (displacement_coordinate_le p y r i)

theorem central_maximizer_probability_interior (q : ℕ) (hq : 6≤q) (B : Weights)
    (hn : ∀ l i j k, 0≤B l i j k)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    {κ R : ℝ} (hκ : 0<κ) (hR : 0≤R)
    (hl : ∀ e, centralCell e → κ*(q : ℝ)≤mergedTensor B e)
    (hd : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i|≤R)
    (hsmall : localizationConstant κ R/(q : ℝ)^4<1/4096)
    {p : Potential} (hp : p∈unitDomain) (hmax : evaluate (mergedTensor B) p=norm (mergedTensor B)) :
    ∀ r i, (1/64 : ℝ)<cubeCoordinates p r i := by
  have hloc := central_maximizer_localization q hq B hn hs hm hκ hR hl hd hp hmax
  have ht := scalar_parameter_small_bounds q hq
  exact displacement_forces_interior ht.1 ht.2 p (hloc.trans_lt hsmall)

theorem central_maximizer_probability_norm_bound (q : ℕ) (hq : 6≤q) (B : Weights)
    (hn : ∀ l i j k, 0≤B l i j k)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    {κ R : ℝ} (hκ : 0<κ) (hR : 0≤R)
    (hl : ∀ e, centralCell e → κ*(q : ℝ)≤mergedTensor B e)
    (hd : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i|≤R)
    {p : Potential} (hp : p∈unitDomain) (hmax : evaluate (mergedTensor B) p=norm (mergedTensor B)) :
    ‖cubeCoordinates p-referenceProbability q‖≤
      Real.sqrt (localizationConstant κ R)/(q : ℝ)^2 := by
  have hqpos : (0 : ℝ)<q := by exact_mod_cast (show 0<q by omega)
  have hloc := central_maximizer_localization q hq B hn hs hm hκ hR hl hd hp hmax
  calc
    _≤Real.sqrt (squaredDisplacement p (normalizedReference (scalarParameter q))) :=
      probability_displacement_norm_le p _
    _≤Real.sqrt (localizationConstant κ R/(q : ℝ)^4) := Real.sqrt_le_sqrt hloc
    _=Real.sqrt (localizationConstant κ R)/(q : ℝ)^2 := by
      rw [Real.sqrt_div (by unfold localizationConstant; positivity)]
      rw [show (q : ℝ)^4=((q : ℝ)^2)^2 by ring,Real.sqrt_sq (sq_nonneg _)]

theorem localization_scale_tendsto (κ R : ℝ) :
    Tendsto (fun q : ℕ => localizationConstant κ R/(q : ℝ)^4) atTop (𝓝 0) := by
  have hinv : Tendsto (fun q : ℕ => (q : ℝ)⁻¹) atTop (𝓝 0) :=
    tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop
  simpa only [div_eq_mul_inv,inv_pow,zero_pow (by norm_num : (4 : ℕ)≠0),mul_zero] using
    (hinv.pow 4).const_mul (localizationConstant κ R)

theorem central_maximizer_eventually_interior {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (p : ι → Potential)
    {κ R : ℝ} (hκ : 0<κ) (hR : 0≤R)
    (hn : ∀ᶠ n in l, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hl : ∀ᶠ n in l, ∀ e, centralCell e → κ*(q n : ℝ)≤mergedTensor (B n) e)
    (hd : ∀ᶠ n in l, ∀ r i, |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i|≤R)
    (hp : ∀ᶠ n in l, p n∈unitDomain)
    (hmax : ∀ᶠ n in l, evaluate (mergedTensor (B n)) (p n)=norm (mergedTensor (B n))) :
    ∀ᶠ n in l, ∀ r i, (1/64 : ℝ)<cubeCoordinates (p n) r i := by
  have hsmall := ((localization_scale_tendsto κ R).comp hq).eventually
    (gt_mem_nhds (by norm_num : (0 : ℝ)<1/4096))
  filter_upwards [hq.eventually (eventually_ge_atTop (6 : ℕ)),hn,hs,hm,hl,hd,hp,hmax,hsmall]
    with n hqn hnn hsn hmn hln hdn hpn hmaxn hsmalln
  exact central_maximizer_probability_interior (q n) hqn (B n) hnn hsn hmn hκ hR hln hdn hsmalln hpn hmaxn

end DegreeSix.Tensor
