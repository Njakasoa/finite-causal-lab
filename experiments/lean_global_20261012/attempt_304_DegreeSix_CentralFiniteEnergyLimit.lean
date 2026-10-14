import DegreeSix.PositiveCentralGapUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

/-- The full variation supplies a lower test for every threshold strictly
    below a finite energy. This lower bound needs no positive limiting cell. -/
theorem central_finite_energy_eventual_lower (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : Weights) (hC : Feasible C) (δ : Potential) (E : ℝ)
    (hE : Coupling.energy C δ=(E : EReal))
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) atTop (𝓝 (mergedTensor C e)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i))) (a : ℝ) (ha : a<gamma*E) :
    ∀ᶠ n in atTop, a<(q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n)) := by
  have hnb : ¬EnergyBound C δ (a/gamma) := by
    intro hb
    have hh := (bound_iff_energy_le C δ (a/gamma)).mp hb
    rw [hE] at hh
    have hr : E≤a/gamma := by exact_mod_cast hh
    have hm := (le_div_iff₀ gamma_positive).mp hr
    nlinarith
  change ¬∀ p, centered p → objective C δ p≤a/gamma at hnb
  push_neg at hnb
  obtain ⟨p,hp,hobj⟩ := hnb
  have htarget : a<gamma*objective C δ p := by
    have h := (div_lt_iff₀ gamma_positive).mp hobj
    nlinarith
  have hv := central_variational_test_limit q hq B C hC δ p hp hs hm hlim hδ
  filter_upwards [(tendsto_order.mp hv).1 a htarget,
    reference_amplitude_test_admissible q hq (-scalarSlope • p) (centered_smul _ hp)] with n hn hpn
  have hdom := mul_le_mul_of_nonneg_left
    (sub_le_sub_right (evaluate_le_norm (mergedTensor (B n)) hpn) (relaxedMinimum (q n)))
    (pow_nonneg (Nat.cast_nonneg (q n)) 3)
  exact hn.trans_le hdom

/-- Equality of the true norm-gap limit at a strictly positive central
    coupling with the explicitly specified finite EReal energy. The tensor
    sequence may be real or integral, and its cells need not have a uniform
    positive lower bound assumed in advance. -/
theorem positive_central_finite_energy_limit (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : Weights) (δ : Potential) (E : ℝ)
    (hE : Coupling.energy C δ=(E : EReal))
    (hpos : ∀ e, centralCell e → 0<mergedTensor C e)
    (hn : ∀ᶠ n in atTop, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) atTop (𝓝 (C a i j k)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i))) :
    Tendsto (fun n => (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))) atTop
      (𝓝 (gamma*E)) := by
  have hC := limiting_layer_coupling_feasible q hq B C δ hn hs hm hlim hδ
  have hR : EnergyBound C δ E := (bound_iff_energy_le C δ E).mpr (le_of_eq hE)
  apply tendsto_order.mpr
  constructor
  · intro a ha
    exact central_finite_energy_eventual_lower q hq B C hC δ E hE hs hm
      (merged_scaled_layer_limit q B C hlim) hδ a ha
  · intro b hb
    have hu := positive_central_gap_eventual_upper q hq B C δ hpos hn hs hm hlim hδ hR
      (b-gamma*E) (by linarith)
    filter_upwards [hu] with n hn
    linarith

end DegreeSix.Tensor
