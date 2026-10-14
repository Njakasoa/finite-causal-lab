import DegreeSix.TensorAmplitudePolynomial
import DegreeSix.ScalarReferenceExpansion
import DegreeSix.TensorCentralWeighted

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem reference_denominator_limit :
    Tendsto (fun q : ℕ => scalarDenominator (scalarParameter q)) atTop (𝓝 (16 : ℝ)) := by
  have h : Tendsto (fun q : ℕ => (6 : ℝ)+10*(scalarParameter q)^3) atTop
      (𝓝 ((6 : ℝ)+10*(1 : ℝ)^3)) :=
    tendsto_const_nhds.add (tendsto_const_nhds.mul (scalar_parameter_tends_to_one.pow 3))
  simpa only [scalarDenominator,one_pow,mul_one,show (6 : ℝ)+10=16 by norm_num] using h

theorem reference_cube_limit (r : Fin 3) (i : Labels) :
    Tendsto (fun q : ℕ => (normalizedReference (scalarParameter q) r i)^3) atTop
      (𝓝 (1/16 : ℝ)) := by
  have hnum : Tendsto (fun q : ℕ => (referenceProfile (scalarParameter q) r i)^3)
      atTop (𝓝 (1 : ℝ)) := by
    simpa only [referenceProfile,one_pow] using
      (scalar_parameter_tends_to_one.pow (highIndicator r i)).pow 3
  have he : (fun q : ℕ => (normalizedReference (scalarParameter q) r i)^3) =ᶠ[atTop]
      (fun q => (referenceProfile (scalarParameter q) r i)^3/scalarDenominator (scalarParameter q)) := by
    filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    exact normalized_reference_cube (by linarith [(scalar_parameter_spec q hq).1]) r i
  exact (tendsto_congr' he).mpr (hnum.div reference_denominator_limit (by norm_num))

theorem reference_cell_product_limit (e : Cell) :
    Tendsto (fun q : ℕ => normalizedReference (scalarParameter q) 0 e.1*
      normalizedReference (scalarParameter q) 1 e.2.1*normalizedReference (scalarParameter q) 2 e.2.2)
      atTop (𝓝 (1/16 : ℝ)) := by
  have he : (fun q : ℕ => normalizedReference (scalarParameter q) 0 e.1*
      normalizedReference (scalarParameter q) 1 e.2.1*normalizedReference (scalarParameter q) 2 e.2.2)
      =ᶠ[atTop] (fun q => (scalarParameter q)^(cellHigh highIndicator e)/scalarDenominator (scalarParameter q)) := by
    filter_upwards [eventually_ge_atTop (6 : ℕ)] with q hq
    exact normalized_reference_product (by linarith [(scalar_parameter_spec q hq).1]) e
  apply (tendsto_congr' he).mpr
  have hh := (scalar_parameter_tends_to_one.pow (cellHigh highIndicator e)).div
    reference_denominator_limit (by norm_num : (16 : ℝ) ≠ 0)
  convert hh using 1
  · ext q
    rfl
  · simp only [one_pow]

theorem reference_residual_coefficient_limit :
    Tendsto (fun q : ℕ => (q : ℝ)*(scalarParameter q-(scalarParameter q)^2)/
      scalarDenominator (scalarParameter q)) atTop (𝓝 (-scalarSlope/16)) := by
  have hn : Tendsto (fun q : ℕ => -(scalarParameter q)*((q : ℝ)*(scalarParameter q-1)))
      atTop (𝓝 (-scalarSlope)) := by
    simpa only [neg_one_mul] using scalar_parameter_tends_to_one.neg.mul scalar_parameter_slope_limit
  convert hn.div reference_denominator_limit (by norm_num : (16 : ℝ) ≠ 0) using 1
  funext q
  dsimp only [Pi.div_apply]
  ring

/-- Scaled weighted cells converge along any diverging natural sequence,
    including subsequences; no positivity of the limiting cells is required. -/
theorem reference_weighted_tensor_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor) (C : RealTensor)
    (hA : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) l (𝓝 (C e))) (e : Cell) :
    Tendsto (fun n => weightedTensor (A n) (normalizedReference (scalarParameter (q n))) e/(q n : ℝ))
      l (𝓝 (C e/16)) := by
  have h := (hA e).mul ((reference_cell_product_limit e).comp hq)
  convert h using 1
  · funext n
    dsimp only [weightedTensor,Function.comp_def]
    ring
  · ring

/-- The actual residual is derived from central support and balanced total
    margins. Its limit is not an additional Taylor-test hypothesis. -/
theorem reference_amplitude_residual_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (δ : Potential)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) (r : Fin 3) (i : Labels) :
    Tendsto (fun n => (q n : ℝ)*amplitudeResidual (mergedTensor (B n))
      (normalizedReference (scalarParameter (q n))) (relaxedMinimum (q n)) r i)
      l (𝓝 (-(scalarSlope/16)*δ r i)) := by
  have he : (fun n => (q n : ℝ)*amplitudeResidual (mergedTensor (B n))
      (normalizedReference (scalarParameter (q n))) (relaxedMinimum (q n)) r i) =ᶠ[l]
      (fun n => ((q n : ℝ)*(scalarParameter (q n)-(scalarParameter (q n))^2)/
        scalarDenominator (scalarParameter (q n)))*
          (Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)) := by
    filter_upwards [hs,hm,hq.eventually (eventually_ge_atTop (6 : ℕ))] with n hsn hmn hqn
    have ht : 0 ≤ scalarParameter (q n) := by linarith [(scalar_parameter_spec (q n) hqn).1]
    unfold amplitudeResidual
    rw [relaxed_minimum_eq_scalar (q n) hqn]
    change (q n : ℝ)*(_-scalarQuotient (q n) (scalarParameter (q n))*_)=_
    rw [stationary_central_margin (q n) (B n) hsn hmn ht (scalar_parameter_spec (q n) hqn).2.2]
    ring
  apply (tendsto_congr' he).mpr
  simpa only [Function.comp_def,neg_div] using
    ((reference_residual_coefficient_limit.comp hq).mul (hδ r i))

end DegreeSix.Tensor
