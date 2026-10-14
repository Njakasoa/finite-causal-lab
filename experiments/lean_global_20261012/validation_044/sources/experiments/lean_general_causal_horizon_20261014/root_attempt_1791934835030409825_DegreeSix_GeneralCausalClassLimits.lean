import DegreeSix.GeneralCausalModularContract
import DegreeSix.GeneralTensorGHClassAsymptotics

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Topology
open Filter DegreeSix.GeneralTensor

/-- The deficit uses the actual optimized success of the modular causal
    problem. The relaxed inverse power is only its tensor reference. -/
def modularRelativeDeficit (m T r : ℕ) (hr : 0 < r) (q : ℕ) : ℝ :=
  (q : ℝ)^4 * (1 - modularSuccess m T r hr q / (1 / (relaxedMinimum m T q r)^T))

def modularAbsoluteDeficit (m T r : ℕ) (hr : 0 < r) (q : ℕ) : ℝ :=
  (q : ℝ)^(T+4) * (1 / (relaxedMinimum m T q r)^T - modularSuccess m T r hr q)

theorem modular_absolute_deficit_identification {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (q : ℕ) :
    modularAbsoluteDeficit m T r hr q = tensorAbsoluteInversePowerDeficit m T r q := by
  simp only [modularAbsoluteDeficit, tensorAbsoluteInversePowerDeficit,
    modular_success_spectral_formula (by omega : 0 < m) hT hr q]

theorem modular_relative_deficit_identification {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) (hq : 1 ≤ q) :
    modularRelativeDeficit m T r hr q = tensorRelativeInversePowerDeficit m T r q := by
  have hpos := finite_gh_minima_positive hm hT hr hrm hq
  simp only [modularRelativeDeficit, tensorRelativeInversePowerDeficit,
    modular_success_spectral_formula (by omega : 0 < m) hT hr q]
  rw [div_pow]
  field_simp [ne_of_gt hpos.1, ne_of_gt hpos.2.2]

/-- All normic and operational conclusions use the very same finite
    family, period and attained class constants supplied by G040. -/
theorem gh_modular_global_class_asymptotics {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m T r D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ghClassZeroRecoveryPeriod m T r P ∧
        ∀ s : ℕ, s < P →
        ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
          (B : RealTensor m T) (C : ℝ),
          ghClassSeedProfile m T r P s D high δ ∧
          ghIGLimitFeasible m T r high B ∧
          ghClassVariationalMinimum m T r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
          ghClassVariationalMinimum m T r P s D = (C : EReal) ∧
          0 ≤ C ∧
          (C = 0 ↔ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q) ∧
          (0 < C ↔ ¬ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q) ∧
          (C = 0 ↔ ∃ q₀ : ℕ, 2*m*T ≤ q₀ ∧ ∀ q : ℕ, q₀ ≤ q → q % P = s →
            integerMinimum m T q r = relaxedMinimum m T q r) ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop → (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m T r (q n)) atTop (𝓝 C) ∧
            Tendsto (fun n => modularRelativeDeficit m T r hr (q n)) atTop (𝓝 ((T : ℝ)*C)) ∧
            Tendsto (fun n => modularAbsoluteDeficit m T r hr (q n)) atTop (𝓝 ((T : ℝ)*C)) := by
  obtain ⟨D, hD, hfamily, hfinite, P, hP, hrecovery, hclasses⟩ :=
    gh_global_class_asymptotics hm hT hr hrm
  refine ⟨D, hD, hfamily, hfinite, P, hP, hrecovery, ?_⟩
  intro s hs
  obtain ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC, hz, hp, he, hlimits⟩ := hclasses s hs
  refine ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC, hz, hp, he, ?_⟩
  intro q hq hclass
  obtain ⟨hgap, hrel, habs⟩ := hlimits q hq hclass
  refine ⟨hgap, ?_, ?_⟩
  · apply hrel.congr'
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn
    exact (modular_relative_deficit_identification hm hT hr hrm hn).symm
  · exact habs.congr (fun n => (modular_absolute_deficit_identification hm hT hr (q n)).symm)

end DegreeSix.GeneralCausal
