import DegreeSix.GeneralTensorGHClassLimit
import DegreeSix.GeneralTensorInversePowerLimits

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped Topology
open Filter

/-- The G039 class value controls both tensor inverse-power deficits.
One profile bound, one finite family and one sufficient positive period
are constructed before all classes. In every class the constant is finite,
nonnegative and attained by a genuinely seeded feasible IG tensor. The
norm-gap convergence is taken from G039, and the first-order ratios and
strict denominator positivity are derived from the genuine minima in the
imported transfer theorem. No convergence is postulated here. The class
constant is allowed to vanish, including the exceptional matrix format.
These are tensorial consequences; no general causal success identity is
claimed. -/
theorem gh_global_class_variational_inverse_power_limits {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m T r D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ∀ s : ℕ, s < P →
        ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
          (B : RealTensor m T) (C : ℝ),
          ghClassSeedProfile m T r P s D high δ ∧
          ghIGLimitFeasible m T r high B ∧
          ghClassVariationalMinimum m T r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
          ghClassVariationalMinimum m T r P s D = (C : EReal) ∧
          0 ≤ C ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
            (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m T r (q n))
              atTop (𝓝 C) ∧
            Tendsto (fun n => tensorRelativeInversePowerDeficit m T r (q n))
              atTop (𝓝 ((T : ℝ)*C)) ∧
            Tendsto (fun n => tensorAbsoluteInversePowerDeficit m T r (q n))
              atTop (𝓝 ((T : ℝ)*C)) := by
  obtain ⟨D, hD, hfamily, hfinite, P, hP, hclasses⟩ :=
    gh_global_class_variational_limit hm hT hr hrm
  refine ⟨D, hD, hfamily, hfinite, P, hP, ?_⟩
  intro s hs
  obtain ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC, hlimit⟩ :=
    hclasses s hs
  refine ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC, ?_⟩
  intro q hq hclass
  have hgap := hlimit q hq hclass
  have hinverse := finite_gh_minimum_inverse_power_limits hm hT hr hrm q hq
    (C := C) (by simpa only [ghScaledIntegerGap] using hgap)
  exact ⟨hgap, hinverse⟩

end DegreeSix.GeneralTensor
