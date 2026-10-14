import DegreeSix.GeneralTensorGHMinimizers
import DegreeSix.GeneralTensorGHIntegerDomain
import DegreeSix.GeneralCPProfiles

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG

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

/-- A pair of realized natural layers with the prescribed lower degrees
    has exactly the GH row profile after casting to real coefficients. -/
private theorem natural_layers_profile {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (high : Fin m → Bool) (hh : highSize high = r)
    (A₀ A₁ : IntegerTensor m T)
    (hm₀ : DegreeSix.GeneralCP.tensorMass A₀ = finiteGHA m T r q)
    (hm₁ : DegreeSix.GeneralCP.tensorMass A₁ = finiteGHB m T r q)
    (hs₀ : DegreeSix.GeneralCP.layerSupported (sideOfHigh high)
      (finiteGHK m T r q) A₀)
    (hs₁ : DegreeSix.GeneralCP.layerSupported (sideOfHigh high)
      (finiteGHK m T r q + 1) A₁)
    (hd₀ : ∀ t i, high i ≠ true →
      (DegreeSix.GeneralCP.tensorMargin A₀ t i : ℝ) =
        ((T : ℝ) - (finiteGHK m T r q : ℝ)) *
          (finiteGHA m T r q : ℝ) / ((T : ℝ) * ((m-r : ℕ) : ℝ)))
    (hd₁ : ∀ t i, high i = true →
      (DegreeSix.GeneralCP.tensorMargin A₀ t i : ℝ) =
        (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ)))
    (htotal : ∀ t i,
      DegreeSix.GeneralCP.tensorMargin A₀ t i +
        DegreeSix.GeneralCP.tensorMargin A₁ t i =
        if high i = true then q + 1 else q) :
    finiteGHRowLayerProfile m T r q
      (integerToReal (fun e => A₀ e + A₁ e)) := by
  let k := finiteGHK m T r q
  let B : IntegerTensor m T := fun e => A₀ e + A₁ e
  let A : RealTensor m T := integerToReal B
  have hs₀' := cp_supported_high_count high k A₀ hs₀
  have hs₁' := cp_supported_high_count high (k+1) A₁ hs₁
  have hA : A = normalizedCpTensor 1 A₀ A₁ := cast_natural_pair A₀ A₁
  have hlow := (finite_gh_total_margin_formulas
    (by omega : 0 < m) (by omega : 0 < T) (by omega : 0 < q) hr hrm).1
  have hhigh := (finite_gh_total_margin_formulas
    (by omega : 0 < m) (by omega : 0 < T) (by omega : 0 < q) hr hrm).2
  have hlow' :
      ((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * ((m-r : ℕ) : ℝ)) +
        ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) * (finiteGHB m T r q : ℝ) /
          ((T : ℝ) * ((m-r : ℕ) : ℝ)) = (q : ℝ) := by
    rw [low_size_real hrm] at hlow
    simpa only [Nat.cast_sub hrm.le] using hlow
  refine ⟨fun _ => high, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro e
    exact Nat.cast_nonneg _
  · intro t
    exact hh
  · intro t i
    rw [integer_to_real_margin]
    change ((DegreeSix.GeneralCP.tensorMargin B t i : ℕ) : ℝ) = _
    have hmb : DegreeSix.GeneralCP.tensorMargin B t i =
        DegreeSix.GeneralCP.tensorMargin A₀ t i +
          DegreeSix.GeneralCP.tensorMargin A₁ t i := by
      unfold DegreeSix.GeneralCP.tensorMargin
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro e _
      by_cases he : e t = i <;> simp [B, he]
    rw [hmb, htotal]
    split <;> norm_cast
  · intro e he₀ he₁
    have hc : highCount high e = rowHighCount (fun _ => high) e :=
      (row_high_count_constant high e).symm
    have h0 : A₀ e = 0 := hs₀' e (by simpa only [hc] using he₀)
    have h1 : A₁ e = 0 := hs₁' e (by simpa only [hc] using he₁)
    simp [A, B, integerToReal, h0, h1]
  · rw [row_layer_mass_constant]
    change layerMass A high k = _
    rw [hA]
    change layerMass (scaledNaturalLayer 1 A₀ + scaledNaturalLayer 1 A₁) high k = _
    rw [layer_mass_add,
      layer_mass_scaled_natural high k 1 A₀ hs₀',
      layer_mass_scaled_natural_other high k (k+1) 1 (by omega) A₁ hs₁',
      hm₀]
    simp
  · rw [row_layer_mass_constant]
    change layerMass A high (k+1) = _
    rw [hA]
    change layerMass (scaledNaturalLayer 1 A₀ + scaledNaturalLayer 1 A₁) high (k+1) = _
    rw [layer_mass_add,
      layer_mass_scaled_natural_other high (k+1) k 1 (by omega) A₀ hs₀',
      layer_mass_scaled_natural high (k+1) 1 A₁ hs₁', hm₁]
    simp
  · intro t i hi
    rw [row_layer_margin_constant]
    change layerMargin A high k t i = _
    rw [hA]
    change layerMargin (scaledNaturalLayer 1 A₀ + scaledNaturalLayer 1 A₁) high k t i = _
    rw [layer_margin_add,
      layer_margin_scaled_natural high k 1 A₀ hs₀' t i,
      layer_margin_scaled_natural_other high k (k+1) 1 (by omega) A₁ hs₁' t i,
      hd₀ t i hi]
    simp
  · intro t i hi
    rw [row_layer_margin_constant]
    change layerMargin A high (k+1) t i = _
    rw [hA]
    change layerMargin (scaledNaturalLayer 1 A₀ + scaledNaturalLayer 1 A₁) high (k+1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_natural_other high (k+1) k 1 (by omega) A₀ hs₀' t i,
      layer_margin_scaled_natural high (k+1) 1 A₁ hs₁' t i]
    have ht := htotal t i
    have hdl := hd₀ t i hi
    simp only [ite_eq_right hi] at ht
    have htR := congrArg (fun n : ℕ => (n : ℝ)) ht
    push_cast at htR
    simp only [div_one, zero_add]
    dsimp [k] at *
    linarith [hlow']
  · intro t i hi
    rw [row_layer_margin_constant]
    change layerMargin A high k t i = _
    rw [hA]
    change layerMargin (scaledNaturalLayer 1 A₀ + scaledNaturalLayer 1 A₁) high k t i = _
    rw [layer_margin_add,
      layer_margin_scaled_natural high k 1 A₀ hs₀' t i,
      layer_margin_scaled_natural_other high k (k+1) 1 (by omega) A₁ hs₁' t i,
      hd₁ t i hi]
    simp
  · intro t i hi
    rw [row_layer_margin_constant]
    change layerMargin A high (k+1) t i = _
    rw [hA]
    change layerMargin (scaledNaturalLayer 1 A₀ + scaledNaturalLayer 1 A₁) high (k+1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_natural_other high (k+1) k 1 (by omega) A₀ hs₀' t i,
      layer_margin_scaled_natural high (k+1) 1 A₁ hs₁' t i]
    have ht := htotal t i
    have hdh := hd₁ t i hi
    simp only [ite_eq_left hi] at ht
    have htR := congrArg (fun n : ℕ => (n : ℝ)) ht
    push_cast at htR
    simp only [div_one, zero_add]
    dsimp [k] at *
    linarith [hhigh]

end DegreeSix.GeneralTensor
