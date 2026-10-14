import DegreeSix.GeneralTensorGHClassLiminf
import DegreeSix.GeneralTensorGHClassEnergyAttainment

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- One profile family, chosen before all residue classes, gives a finite
attained seeded IG variational minimum in every positive-period class. That
minimum bounds the extended-real liminf of the true scaled integer gap for
every divergent size sequence eventually in the class. There is no limsup
or full classwise limit assertion. -/
theorem gh_global_class_variational_lower {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧
      ghUniformMinimizerProfileFamily m T r D ∧
      (centeredLayerProfileFamily m T r D).Finite ∧
      ∀ (P s : ℕ), 0 < P → s < P →
        (∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
          (B : RealTensor m T) (L : ℝ),
          ghClassSeedProfile m T r P s D high δ ∧
          ghIGLimitFeasible m T r high B ∧
          ghClassVariationalMinimum m T r P s D =
            igProfileEnergyGeneral B δ (scalarRootSlope m T r) ∧
          0 ≤ ghClassVariationalMinimum m T r P s D ∧
          ghClassVariationalMinimum m T r P s D ≤ (L : EReal)) ∧
        (∀ q : ℕ → ℕ, Tendsto q atTop atTop →
          (∀ᶠ n in atTop, q n % P = s) →
          ghClassVariationalMinimum m T r P s D ≤
            Filter.liminf
              (fun n => (ghScaledIntegerGap m T r (q n) : EReal)) atTop ∧
          ∀ b : ℝ, (b : EReal) < ghClassVariationalMinimum m T r P s D →
            ∀ᶠ n in atTop, b ≤ ghScaledIntegerGap m T r (q n)) := by
  obtain ⟨D, hD, hfamily⟩ :=
    gh_uniform_minimizer_profile_family_exists hm hT hr hrm
  refine ⟨D, hD, hfamily,
    centered_layer_profile_family_finite m T r D, ?_⟩
  intro P s hP hs
  obtain ⟨C, high₀, δ₀, B₀, L, _hC, hseed₀, hB₀,
    _hcenter₀, henergy₀, _henergyC₀, _hL0, _hLC⟩ :=
    gh_class_seed_feasible_energy_bounded_on_ray hm hT hr hrm D
      hfamily hP hs
  obtain ⟨high, δ, B, hseed, hB, heq, hnonneg, hupper⟩ :=
    gh_class_variational_finite_minimum_attained
      (show 0 < m by omega) (show 0 < T by omega)
      D high₀ δ₀ B₀ L hseed₀ hB₀ henergy₀
  refine ⟨⟨high, δ, B, L, hseed, hB, heq, hnonneg, hupper⟩, ?_⟩
  intro q hq hclass
  constructor
  · exact gh_class_variational_le_liminf hm hT hr hrm D hfamily
      q hq hclass
  · intro b hb
    exact gh_class_variational_eventual_lower hm hT hr hrm D hfamily
      q hq hclass b hb

end DegreeSix.GeneralTensor
