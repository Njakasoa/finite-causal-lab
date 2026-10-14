import DegreeSix.CentralMaximizerValueLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped Topology
open DegreeSix.Coupling Filter

/-- A true norm-gap cluster lies below every displayed finite energy bound
    at a strictly positive central limit. Feasibility, bounded amplitudes and
    centered limiting potentials are derived, not imported. -/
theorem positive_central_gap_upper_cluster (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : Weights) (δ : Potential)
    (hpos : ∀ e, centralCell e → 0<mergedTensor C e)
    (hn : ∀ᶠ n in atTop, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) atTop (𝓝 (C a i j k)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i))) {R : ℝ} (hR : EnergyBound C δ R) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∃ L : ℝ, L≤gamma*R ∧
      Tendsto (fun n => (q (φ n) : ℝ)^3*(norm (mergedTensor (B (φ n)))-relaxedMinimum (q (φ n))))
        atTop (𝓝 L) := by
  have hC : Feasible C := limiting_layer_coupling_feasible q hq B C δ hn hs hm hlim hδ
  have hmerged := merged_scaled_layer_limit q B C hlim
  obtain ⟨p,hp⟩ := tensor_maximizer_sequence (fun n => mergedTensor (B n))
  obtain ⟨w,hw,φ,hφ,hx⟩ := positive_maximizer_amplitude_subsequence q hq B (mergedTensor C) δ p
    hmerged hpos hn hs hm hδ (Filter.Eventually.of_forall hp)
  have hqφ : Tendsto (fun n => q (φ n)) atTop atTop := hq.comp hφ.tendsto_atTop
  have hmergedφ : ∀ e, Tendsto (fun n => mergedTensor (B (φ n)) e/(q (φ n) : ℝ)) atTop
      (𝓝 (mergedTensor C e)) := fun e => (hmerged e).comp hφ.tendsto_atTop
  have hδφ : ∀ r i, Tendsto (fun n => Coupling.margin (B (φ n)) 0 r i-relaxedDegree (q (φ n)) r i)
      atTop (𝓝 (δ r i)) := fun r i => (hδ r i).comp hφ.tendsto_atTop
  have hv := actual_maximizer_gap_amplitude_limit (fun n => q (φ n)) hqφ (fun n => B (φ n)) C hC δ w
    (fun n => p (φ n)) (hφ.tendsto_atTop.eventually hs) (hφ.tendsto_atTop.eventually hm)
    hmergedφ hδφ (Filter.Eventually.of_forall (fun n => hp (φ n))) hx
  exact ⟨φ,hφ,_,centered_amplitude_energy_bound C δ w hw hR,hv⟩

/-- Global upper bound along every diverging parameter sequence at a
    strictly positive central limit. No assumed amplitude cluster, Taylor
    limit, maximizer interiority or additional profile bound is present. -/
theorem positive_central_gap_eventual_upper (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : Weights) (δ : Potential)
    (hpos : ∀ e, centralCell e → 0<mergedTensor C e)
    (hn : ∀ᶠ n in atTop, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) atTop (𝓝 (C a i j k)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i))) {R : ℝ} (hR : EnergyBound C δ R) (ε : ℝ) (hε : 0<ε) :
    ∀ᶠ n in atTop, (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))<gamma*R+ε := by
  by_contra h
  have hbad : ∃ᶠ n in atTop, gamma*R+ε≤(q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n)) := by
    change ¬∀ᶠ n in atTop, ¬gamma*R+ε≤(q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))
    simpa only [not_le] using h
  obtain ⟨φ,hφ,hbadφ⟩ := extraction_of_frequently_atTop hbad
  have hlimφ : ∀ a i j k, Tendsto (fun n => B (φ n) a i j k/(q (φ n) : ℝ)) atTop
      (𝓝 (C a i j k)) := fun a i j k => (hlim a i j k).comp hφ.tendsto_atTop
  have hδφ : ∀ r i, Tendsto (fun n => Coupling.margin (B (φ n)) 0 r i-relaxedDegree (q (φ n)) r i)
      atTop (𝓝 (δ r i)) := fun r i => (hδ r i).comp hφ.tendsto_atTop
  obtain ⟨ψ,_hψ,L,hL,hgap⟩ := positive_central_gap_upper_cluster (fun n => q (φ n))
    (hq.comp hφ.tendsto_atTop) (fun n => B (φ n)) C δ hpos
    (hφ.tendsto_atTop.eventually hn) (hφ.tendsto_atTop.eventually hs) (hφ.tendsto_atTop.eventually hm)
    hlimφ hδφ hR
  have hl : gamma*R+ε≤L := ge_of_tendsto hgap (Filter.Eventually.of_forall (fun n => hbadφ (ψ n)))
  linarith

end DegreeSix.Tensor
