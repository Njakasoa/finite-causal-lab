import DegreeSix.ReferenceHessianLimit
import DegreeSix.TensorMaximizerLocalization
import DegreeSix.TensorProbabilitySegments

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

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

end DegreeSix.Tensor
