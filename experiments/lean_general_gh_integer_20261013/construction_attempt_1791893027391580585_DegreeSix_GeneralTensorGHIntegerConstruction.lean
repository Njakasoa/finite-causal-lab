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

/-- The two GH.5 divisibilities produce bounded natural lower-layer degrees.
    No positive upper-layer mass is needed. -/
private theorem finite_gh_natural_degrees {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (hdivHigh : T * r ∣ finiteGHK m T r q * finiteGHA m T r q)
    (hdivLow : T * (m-r) ∣
      (T - finiteGHK m T r q) * finiteGHA m T r q) :
    ∃ u v : ℕ,
      finiteGHK m T r q * finiteGHA m T r q = T * r * u ∧
      (T - finiteGHK m T r q) * finiteGHA m T r q = T * (m-r) * v ∧
      u ≤ q + 1 ∧ v ≤ q ∧
      r * u + (m-r) * v = finiteGHA m T r q := by
  obtain ⟨u, hu⟩ := hdivHigh
  obtain ⟨v, hv⟩ := hdivLow
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hk : finiteGHK m T r q < T := finite_gh_k_lt hT0 hm0 hrm hq0
  have hsum := finite_gh_mass_sum (T := T) (r := r) hm0 hq0
  have hinc := finite_gh_high_incidence (T := T) (r := r) hm0 hq0
  have hTk : (T - finiteGHK m T r q) + finiteGHK m T r q = T := by omega
  have hTk1 : (T - (finiteGHK m T r q + 1)) +
      (finiteGHK m T r q + 1) = T := by omega
  have hmr : (m-r)+r=m := by omega
  have hlowinc :
      (T - finiteGHK m T r q) * finiteGHA m T r q +
        (T - (finiteGHK m T r q + 1)) * finiteGHB m T r q =
          T * (m-r) * q := by
    dsimp [finiteGHN, finiteGHH] at hsum hinc
    nlinarith [congrArg (fun x : ℕ => x * finiteGHA m T r q) hTk,
      congrArg (fun x : ℕ => x * finiteGHB m T r q) hTk1,
      congrArg (fun x : ℕ => x * q) hmr,
      congrArg (fun x : ℕ => T * x) hsum]
  refine ⟨u, v, hu, hv, ?_, ?_, ?_⟩
  · have hpos : 0 < T * r := Nat.mul_pos hT0 hr
    have hbound : T * r * u ≤ T * r * (q+1) := by
      dsimp [finiteGHH] at hinc
      nlinarith
    exact (Nat.mul_le_mul_left_iff hpos).mp hbound
  · have hpos : 0 < T * (m-r) := Nat.mul_pos hT0 (by omega)
    have hbound : T * (m-r) * v ≤ T * (m-r) * q := by
      nlinarith [hlowinc]
    exact (Nat.mul_le_mul_left_iff hpos).mp hbound
  · have hmul := congrArg (fun x : ℕ => x * finiteGHA m T r q) hTk
    have hTpos : 0 < T := hT0
    nlinarith [hmul]

/-- GH.5 sufficiency constructs an actual natural tensor with the full
    two-layer GH profile; the adjacent upper layer is allowed to be empty. -/
theorem finite_gh_integer_construct_profile {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (hdivHigh : T * r ∣ finiteGHK m T r q * finiteGHA m T r q)
    (hdivLow : T * (m-r) ∣
      (T - finiteGHK m T r q) * finiteGHA m T r q) :
    ∃ A : IntegerTensor m T,
      A ∈ integerDomain m T q r ∧
        finiteGHRowLayerProfile m T r q (integerToReal A) := by
  obtain ⟨high, hh, hl⟩ := exists_high_partition hrm.le
  obtain ⟨u, v, hu, hv, hub, hvb, hrow⟩ :=
    finite_gh_natural_degrees hm hT hq hr hrm hdivHigh hdivLow
  let a := finiteGHA m T r q
  let b := finiteGHB m T r q
  let k := finiteGHK m T r q
  let total : Fin T → Fin m → ℕ :=
    fun _ i => if high i = true then q+1 else q
  let d : Fin T → Fin m → ℕ :=
    fun _ i => if high i = true then u else v
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hk : k < T := finite_gh_k_lt hT0 hm0 hrm hq0
  have hsum : a + b = m*q+r := by
    simpa only [a, b, finiteGHN] using
      finite_gh_mass_sum (T := T) (r := r) hm0 hq0
  have hinc : k*a+(k+1)*b=T*r*(q+1) := by
    simpa only [a, b, k, finiteGHH, mul_assoc] using
      finite_gh_high_incidence (T := T) (r := r) hm0 hq0
  have hl' : lowSize high = m-r := by
    simpa only [DegreeSix.GeneralPopulation.IG.lowSize] using hl
  have hmr : (m-r)+r=m := by omega
  have htotalrow (t : Fin T) : (∑ i, total t i) = a+b := by
    change (∑ i, if high i = true then q+1 else q) = a+b
    rw [sum_high_low, hh, hl']
    nlinarith [congrArg (fun x : ℕ => x*q) hmr, hsum]
  have htotalhigh :
      DegreeSix.GeneralCP.highMoment (sideOfHigh high) total =
        k*a+(k+1)*b := by
    change DegreeSix.GeneralCP.highMoment (sideOfHigh high)
      (fun _ i => if high i = true then q+1 else q) = _
    rw [high_moment_constant, hh]
    exact hinc.symm
  have hbound (t : Fin T) (i : Fin m) : d t i ≤ total t i := by
    by_cases hi : high i = true <;> simp [d, total, hi, hub, hvb]
  have hdrow (t : Fin T) : (∑ i, d t i) = a := by
    change (∑ i, if high i = true then u else v) = a
    rw [sum_high_low, hh, hl']
    simpa only [a] using hrow
  have hdhigh : DegreeSix.GeneralCP.highMoment (sideOfHigh high) d = k*a := by
    change DegreeSix.GeneralCP.highMoment (sideOfHigh high)
      (fun _ i => if high i = true then u else v) = _
    rw [high_moment_constant, hh]
    exact hu.symm
  obtain ⟨A₀, A₁, hm₀, hm₁, hs₀, hs₁, hd, ht⟩ :=
    (DegreeSix.GeneralCP.central_realizable_iff a b k
      (sideOfHigh high) total d htotalrow htotalhigh).mpr
        ⟨hbound, hdrow, hdhigh⟩
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT0
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hlne : (((m-r : ℕ) : ℝ)) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (by omega : 0 < m-r)
  have huReal : (u : ℝ) = (k : ℝ)*(a : ℝ)/((T : ℝ)*(r : ℝ)) := by
    apply (eq_div_iff (mul_ne_zero hTne hrne)).2
    have he : (k : ℝ)*(a : ℝ)=((T : ℝ)*(r : ℝ))*(u : ℝ) := by
      exact_mod_cast hu
    nlinarith
  have hvReal : (v : ℝ) = ((T : ℝ)-(k : ℝ))*(a : ℝ) /
      ((T : ℝ)*((m-r : ℕ) : ℝ)) := by
    apply (eq_div_iff (mul_ne_zero hTne hlne)).2
    have he : (((T-k : ℕ) : ℝ)*(a : ℝ)) =
        ((T : ℝ)*((m-r : ℕ) : ℝ))*(v : ℝ) := by
      exact_mod_cast hv
    rw [Nat.cast_sub hk.le] at he
    nlinarith
  have hd₀ : ∀ t i, high i ≠ true →
      (DegreeSix.GeneralCP.tensorMargin A₀ t i : ℝ) =
        ((T : ℝ) - (finiteGHK m T r q : ℝ)) *
          (finiteGHA m T r q : ℝ) / ((T : ℝ) * ((m-r : ℕ) : ℝ)) := by
    intro t i hi
    rw [congrFun (congrFun hd t) i]
    simpa only [d, ite_eq_right hi, a, k] using hvReal
  have hd₁ : ∀ t i, high i = true →
      (DegreeSix.GeneralCP.tensorMargin A₀ t i : ℝ) =
        (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ)) := by
    intro t i hi
    rw [congrFun (congrFun hd t) i]
    simpa only [d, ite_eq_left hi, a, k] using huReal
  have ht' : ∀ t i,
      DegreeSix.GeneralCP.tensorMargin A₀ t i +
        DegreeSix.GeneralCP.tensorMargin A₁ t i =
          if high i = true then q+1 else q := by
    intro t i
    exact ht t i
  let A : IntegerTensor m T := fun e => A₀ e + A₁ e
  have hprofile := natural_layers_profile hm hT hq hr hrm high hh A₀ A₁
    hm₀ hm₁ hs₀ hs₁ hd₀ hd₁ ht'
  refine ⟨A, ?_, hprofile⟩
  change DegreeSix.GeneralCP.tensorMass A = m*q+r
  calc
    _ = DegreeSix.GeneralCP.tensorMass A₀ +
          DegreeSix.GeneralCP.tensorMass A₁ := by
      simp [DegreeSix.GeneralCP.tensorMass, A, Finset.sum_add_distrib]
    _ = m*q+r := by rw [hm₀, hm₁]; exact hsum

/-- The constructed integer tensor attains the genuine relaxed tensor norm. -/
theorem finite_gh_integer_realization {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (hdivHigh : T * r ∣ finiteGHK m T r q * finiteGHA m T r q)
    (hdivLow : T * (m-r) ∣
      (T - finiteGHK m T r q) * finiteGHA m T r q) :
    ∃ A : IntegerTensor m T,
      A ∈ integerDomain m T q r ∧
        norm (integerToReal A) = relaxedMinimum m T q r := by
  obtain ⟨A, hmem, hprofile⟩ :=
    finite_gh_integer_construct_profile hm hT hq hr hrm hdivHigh hdivLow
  exact ⟨A, hmem,
    (finite_gh_row_layer_profile_sufficient hm hT hq hr hrm
      (integerToReal A) hprofile).2⟩

end DegreeSix.GeneralTensor
