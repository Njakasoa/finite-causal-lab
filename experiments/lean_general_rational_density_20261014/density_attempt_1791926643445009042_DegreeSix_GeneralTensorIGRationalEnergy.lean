import DegreeSix.GeneralTensorIGRationalDensity
import DegreeSix.GeneralTensorIGSingularRegularization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Rational approximation inside the exact IG fiber transfers any real
upper bound on the extended energy by the factor 1/(1-ε). Every zero cell
is preserved. No connectivity or universal finite-energy claim is used. -/
theorem gh_ig_rational_energy_bound {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (high : Fin T → Fin m → Bool)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (δ : Potential m T) (c L : ℝ)
    (henergy : igProfileEnergyGeneral B δ c ≤ (L : EReal))
    (ε : ℝ) (hε0 : 0 < ε) (hε1 : ε < 1) :
    ∃ C : RealTensor m T,
      ghIGLimitFeasible m T r high C ∧ igRationalTensor C ∧
      (∀ e, C e = 0 ↔ B e = 0) ∧
      (∀ e, |C e - B e| ≤ ε * B e) ∧
      igProfileEnergyGeneral C δ c ≤ ((L / (1-ε) : ℝ) : EReal) := by
  obtain ⟨C, hfeas, hrat, hzero, hclose⟩ :=
    gh_ig_rational_density_relative_approx high B hB ε hε0
  refine ⟨C, hfeas, hrat, hzero, hclose, ?_⟩
  apply ig_energy_quadratic_domination_bound hm hT (1-ε) (by linarith)
    B C δ c L _ henergy
  intro x _
  apply amplitude_graph_mono_scaled
  intro e
  have hh := (abs_le.1 (hclose e)).1
  nlinarith only [hh]

/-- For every positive additive energy tolerance, construct a rational
point in the exact fiber below L+τ. The actual zero support is unchanged. -/
theorem gh_ig_rational_energy_additive_approx {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (high : Fin T → Fin m → Bool)
    (B : RealTensor m T) (hB : ghIGLimitFeasible m T r high B)
    (δ : Potential m T) (c L : ℝ)
    (henergy : igProfileEnergyGeneral B δ c ≤ (L : EReal))
    (τ : ℝ) (hτ : 0 < τ) :
    ∃ C : RealTensor m T,
      ghIGLimitFeasible m T r high C ∧ igRationalTensor C ∧
      (∀ e, C e = 0 ↔ B e = 0) ∧
      igProfileEnergyGeneral C δ c ≤ ((L+τ : ℝ) : EReal) := by
  have hL : 0 ≤ L := EReal.coe_le_coe_iff.mp
    ((ig_profile_energy_nonneg hm hT B δ c).trans henergy)
  have hsum : 0 < L+τ := by linarith
  let ε : ℝ := τ / (2*(L+τ))
  have hε0 : 0 < ε := div_pos hτ (mul_pos (by norm_num) hsum)
  have hε1 : ε < 1 := by
    apply (div_lt_iff₀ (mul_pos (by norm_num : (0:ℝ)<2) hsum)).2
    nlinarith only [hL, hτ]
  have hmul : ε * (L+τ) = τ/2 := by
    dsimp [ε]
    field_simp
  have hbound : L/(1-ε) ≤ L+τ := by
    apply (div_le_iff₀ (by linarith : 0 < 1-ε)).2
    nlinarith only [hmul, hτ]
  obtain ⟨C, hfeas, hrat, hzero, _, hC⟩ :=
    gh_ig_rational_energy_bound hm hT high B hB δ c L henergy ε hε0 hε1
  exact ⟨C, hfeas, hrat, hzero, hC.trans (EReal.coe_le_coe_iff.mpr hbound)⟩

end DegreeSix.GeneralTensor
