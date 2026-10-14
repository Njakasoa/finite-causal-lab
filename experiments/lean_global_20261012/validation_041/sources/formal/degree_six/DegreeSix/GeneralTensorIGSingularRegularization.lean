import DegreeSix.GeneralTensorIGFeasibleMix
import DegreeSix.GeneralTensorIGEnergyDomination

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Finite-energy regularization, along any filter. No connectivity,
invertibility, positive cell bound, or attainment of the test supremum. -/
theorem ig_energy_mix_tendsto_finite {α : Type*} {l : Filter α} {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B B₀ : RealTensor m T)
    (hB₀ : ∀ e, 0 ≤ B₀ e) (δ : Potential m T) (c L : ℝ)
    (henergy : igProfileEnergyGeneral B δ c = (L : EReal))
    (η : α → ℝ) (hη : Tendsto η l (𝓝 0))
    (hηrange : ∀ᶠ n in l, 0 ≤ η n ∧ η n < 1) :
    Tendsto (fun n => igProfileEnergyGeneral (mixTensor (η n) B B₀) δ c)
      l (𝓝 (L : EReal)) := by
  have hmix := ig_mix_tensor_tendsto B B₀ η hη
  have hden : Tendsto (fun n => (1:ℝ)-η n) l (𝓝 (1:ℝ)) := by
    simpa using (tendsto_const_nhds.sub hη :
      Tendsto (fun n => (1:ℝ)-η n) l (𝓝 ((1:ℝ)-0)))
  have hquot : Tendsto (fun n => L/(1-η n)) l (𝓝 L) := by
    have hc : ContinuousAt (fun u : ℝ => L/(1-u)) 0 := by
      fun_prop (disch := norm_num)
    convert hc.tendsto.comp hη using 1 <;> simp [Function.comp_def]
  have hupper : Tendsto (fun n => ((L/(1-η n):ℝ):EReal)) l (𝓝 (L:EReal)) :=
    continuous_coe_real_ereal.continuousAt.tendsto.comp hquot
  apply tendsto_order.mpr
  constructor
  · intro a ha
    have hlower := (ig_profile_energy_lowerSemicontinuous δ c) B a
      (show a < igProfileEnergyGeneral B δ c by rw [henergy]; exact ha)
    exact hmix.eventually hlower
  · intro b hb
    have hu := hupper.eventually (gt_mem_nhds hb)
    filter_upwards [hηrange, hu] with n hn hnb
    exact (ig_energy_mix_bound hm hT (η n) hn.1 hn.2 B B₀ hB₀
      δ c L henergy.le).trans_lt hnb

/-- At infinite energy, lower semicontinuity alone forces convergence to
infinity under every actual tensor mixture tending back to B. -/
theorem ig_energy_mix_tendsto_top {α : Type*} {l : Filter α} {m T : ℕ}
    (B B₀ : RealTensor m T) (δ : Potential m T) (c : ℝ)
    (henergy : igProfileEnergyGeneral B δ c = ⊤)
    (η : α → ℝ) (hη : Tendsto η l (𝓝 0)) :
    Tendsto (fun n => igProfileEnergyGeneral (mixTensor (η n) B B₀) δ c)
      l (𝓝 (⊤ : EReal)) := by
  have hmix := ig_mix_tensor_tendsto B B₀ η hη
  apply tendsto_order.mpr
  constructor
  · intro a ha
    have hlower := (ig_profile_energy_lowerSemicontinuous δ c) B a
      (show a < igProfileEnergyGeneral B δ c by rw [henergy]; exact ha)
    exact hmix.eventually hlower
  · intro b hb
    exact False.elim (not_lt_of_ge le_top hb)

/-- The extended energy always converges under convex regularization, even
at singular infinite-energy points. The value -infinity is impossible. -/
theorem ig_energy_mix_tendsto {α : Type*} {l : Filter α} {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B B₀ : RealTensor m T)
    (hB₀ : ∀ e, 0 ≤ B₀ e) (δ : Potential m T) (c : ℝ)
    (η : α → ℝ) (hη : Tendsto η l (𝓝 0))
    (hηrange : ∀ᶠ n in l, 0 ≤ η n ∧ η n < 1) :
    Tendsto (fun n => igProfileEnergyGeneral (mixTensor (η n) B B₀) δ c)
      l (𝓝 (igProfileEnergyGeneral B δ c)) := by
  generalize he : igProfileEnergyGeneral B δ c = E
  cases E using EReal.rec with
  | bot =>
      have hn := ig_profile_energy_nonneg hm hT B δ c
      rw [he] at hn
      simp at hn
  | coe L =>
      exact ig_energy_mix_tendsto_finite hm hT B B₀ hB₀ δ c L he η hη hηrange
  | top => exact ig_energy_mix_tendsto_top B B₀ δ c he η hη

/-- Feasibility and extended-energy convergence on the same closed IG
fiber. This does not supply a rational tensor or an integer recovery. -/
theorem gh_ig_feasible_regularization {α : Type*} {l : Filter α} {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (high : Fin T → Fin m → Bool)
    (B B₀ : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (hB₀ : ghIGLimitFeasible m T r high B₀) (δ : Potential m T) (c : ℝ)
    (η : α → ℝ) (hη : Tendsto η l (𝓝 0))
    (hηrange : ∀ᶠ n in l, 0 ≤ η n ∧ η n < 1) :
    (∀ᶠ n in l, ghIGLimitFeasible m T r high (mixTensor (η n) B B₀)) ∧
    Tendsto (fun n => mixTensor (η n) B B₀) l (𝓝 B) ∧
    Tendsto (fun n => igProfileEnergyGeneral (mixTensor (η n) B B₀) δ c)
      l (𝓝 (igProfileEnergyGeneral B δ c)) := by
  refine ⟨?_, ig_mix_tensor_tendsto B B₀ η hη,
    ig_energy_mix_tendsto hm hT B B₀ hB₀.1 δ c η hη hηrange⟩
  filter_upwards [hηrange] with n hn
  exact gh_ig_limit_feasible_mix high B B₀ hB hB₀ (η n) hn.1 hn.2.le

end DegreeSix.GeneralTensor
