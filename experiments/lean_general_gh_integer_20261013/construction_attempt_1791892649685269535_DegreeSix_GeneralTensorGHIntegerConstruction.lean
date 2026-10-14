import DegreeSix.GeneralTensorGHMinimizers
import DegreeSix.GeneralTensorGHIntegerDomain
import DegreeSix.GeneralCPProfiles

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- A mode-independent high set has the same layer index in the two GH APIs. -/
private theorem row_high_count_constant {m T : ℕ} (high : Fin m → Bool)
    (e : Cell m T) :
    rowHighCount (fun _ => high) e = highCount high e := by
  simp only [rowHighCount, highCount]
  simpa using
    (Finset.card_filter (fun t : Fin T => high (e t) = true) Finset.univ).symm

private theorem row_layer_mass_constant {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) :
    rowLayerMass A (fun _ => high) j = layerMass A high j := by
  simp only [rowLayerMass, layerMass, row_high_count_constant]
  rw [Finset.sum_filter]

private theorem row_layer_margin_constant {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    rowLayerMargin A (fun _ => high) j t i = layerMargin A high j t i := by
  simp only [rowLayerMargin, layerMargin, layerMass, row_high_count_constant]
  rw [Finset.sum_filter]

private theorem cast_natural_pair {m T : ℕ} (A₀ A₁ : IntegerTensor m T) :
    integerToReal (fun e => A₀ e + A₁ e) = normalizedCpTensor 1 A₀ A₁ := by
  funext e
  simp [integerToReal, normalizedCpTensor, scaledNaturalLayer]

end DegreeSix.GeneralTensor
