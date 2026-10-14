import DegreeSix.GeneralTensorGHClassZeroRecovery
import DegreeSix.GeneralTensorInversePowerLimits

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped Topology
open Filter

/-- One D, one finite profile family and one common positive period serve
ALL conclusions. Every class value is finite, nonnegative and attained.
It vanishes exactly when some size in the same class satisfies both G032
divisibilities, and exactly when the true integer and relaxed minima agree
at every sufficiently large size in the class. Its strict positivity is
equivalent to absence of any such arithmetic size. The very same C controls
the norm gap and both tensor inverse-power limits. All size sequences are
arbitrary divergent sequences eventually in the class; the matrix exception
and zero C are included. No seed minimization, energy finiteness for all
feasible tensors, or general causal success identity is postulated. -/
theorem gh_global_class_asymptotics {m T r : ℕ}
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
          (C = 0 ↔ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧
            finiteGHIntegerCriterion m T r q) ∧
          (0 < C ↔ ¬ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧
            finiteGHIntegerCriterion m T r q) ∧
          (C = 0 ↔ ∃ q₀ : ℕ, 2*m*T ≤ q₀ ∧
            ∀ q : ℕ, q₀ ≤ q → q % P = s →
              integerMinimum m T q r = relaxedMinimum m T q r) ∧
          ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
            (∀ᶠ n in atTop, q n % P = s) →
            Tendsto (fun n => ghScaledIntegerGap m T r (q n))
              atTop (𝓝 C) ∧
            Tendsto (fun n => tensorRelativeInversePowerDeficit m T r (q n))
              atTop (𝓝 ((T : ℝ)*C)) ∧
            Tendsto (fun n => tensorAbsoluteInversePowerDeficit m T r (q n))
              atTop (𝓝 ((T : ℝ)*C)) := by
  obtain ⟨D, hD, hfamily, hfinite, P, hP, hzeroRecovery, hclasses⟩ :=
    gh_global_class_variational_limit_and_zero_recovery hm hT hr hrm
  refine ⟨D, hD, hfamily, hfinite, P, hP, hzeroRecovery, ?_⟩
  intro s hs
  obtain ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC,
      hzeroEventual, hlimit⟩ := hclasses s hs
  have hzeroC : ghClassVariationalMinimum m T r P s D = 0 ↔ C = 0 := by
    constructor
    · intro hz
      have he : (C : EReal) = ((0 : ℝ) : EReal) := hvalue.symm.trans hz
      exact_mod_cast he
    · intro hz
      rw [hvalue, hz]
      rfl
  have hzeroCriterion : C = 0 ↔
      ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q :=
    hzeroC.symm.trans
      (gh_class_variational_eq_zero_iff_integer_criterion hm hT hr hrm D hD)
  have hposCriterion : 0 < C ↔
      ¬ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q := by
    rw [← hzeroCriterion]
    exact ⟨fun hp hz => (ne_of_gt hp) hz,
      fun hz => lt_of_le_of_ne hC (Ne.symm hz)⟩
  refine ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC,
    hzeroCriterion, hposCriterion, hzeroEventual, ?_⟩
  intro q hq hclass
  have hgap := hlimit q hq hclass
  have hinverse := finite_gh_minimum_inverse_power_limits hm hT hr hrm q hq
    (C := C) (by simpa only [ghScaledIntegerGap] using hgap)
  exact ⟨hgap, hinverse⟩

end DegreeSix.GeneralTensor
