import DegreeSix.GeneralTensorD6Identification
import DegreeSix.GeneralCausalClassLimits
import DegreeSix.IntegerMinimumLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped Topology
open Filter

/-- A common arithmetic progression in a general class and the historical
D6 class. Its step is sufficient; no minimal period is asserted. -/
def d6CommonClassProgression (P q₀ n : ℕ) : ℕ := q₀ + 45*P*n

theorem d6_common_class_progression_tendsto {P : ℕ} (hP : 0 < P) (q₀ : ℕ) :
    Tendsto (d6CommonClassProgression P q₀) atTop atTop := by
  apply tendsto_atTop_mono _ tendsto_id
  intro n
  have hstep : 1 ≤ 45*P := by omega
  have hmul : n ≤ 45*P*n := by
    simpa only [one_mul] using Nat.mul_le_mul_right n hstep
  dsimp [d6CommonClassProgression]
  omega

theorem d6_common_class_progression_mod_period (P q₀ n : ℕ) :
    d6CommonClassProgression P q₀ n % P = q₀ % P := by
  simp [d6CommonClassProgression, Nat.add_mod, Nat.mul_mod]

theorem d6_common_class_progression_mod_45 (P q₀ n : ℕ) :
    d6CommonClassProgression P q₀ n % 45 = q₀ % 45 := by
  simp [d6CommonClassProgression, Nat.add_mod, Nat.mul_mod]

/-- The scaled gaps agree term by term on the full natural parameter
range, using the genuine integer and relaxed domains. -/
theorem d6_general_scaled_gap_identification (q : ℕ) :
    ghScaledIntegerGap 16 3 10 q =
      (q : ℝ)^3 * (DegreeSix.Tensor.integerMinimum q - DegreeSix.Tensor.relaxedMinimum q) := by
  rw [ghScaledIntegerGap, d6_integer_minimum_identification, d6_relaxed_minimum_identification]

/-- The historical D6 limit transfers without a change of parameter or
energy scale to the genuine general minima. -/
theorem d6_general_minimum_gap_sequence_limit {θ : ℝ}
    (hθ : θ ∈ Set.Ioo DegreeSix.Coupling.lower DegreeSix.Coupling.upper)
    (hf : DegreeSix.Coupling.thetaPoly.aeval θ = 0)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n % 45 = 7) :
    Tendsto (fun n => ghScaledIntegerGap 16 3 10 (q n)) atTop
      (𝓝 (DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ)) := by
  exact (DegreeSix.Tensor.integer_minimum_gap_sequence_limit hθ hf q hq hmod).congr
    (fun n => (d6_general_scaled_gap_identification (q n)).symm)

/-- Only a general class meeting q = 7 mod 45 is identified. The
intersection witness yields a divergent common progression, and uniqueness
of the real limit supplies the value; no equality for other classes follows. -/
theorem d6_class_constant_eq_of_limit {P s : ℕ} {C θ : ℝ}
    (hP : 0 < P)
    (hθ : θ ∈ Set.Ioo DegreeSix.Coupling.lower DegreeSix.Coupling.upper)
    (hf : DegreeSix.Coupling.thetaPoly.aeval θ = 0)
    (hcompatible : ∃ q₀ : ℕ, q₀ % P = s ∧ q₀ % 45 = 7)
    (hlimits : ∀ (q : ℕ → ℕ), Tendsto q atTop atTop →
      (∀ᶠ n in atTop, q n % P = s) →
      Tendsto (fun n => ghScaledIntegerGap 16 3 10 (q n)) atTop (𝓝 C)) :
    C = DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ := by
  obtain ⟨q₀, hclass, hhistorical⟩ := hcompatible
  have hq := d6_common_class_progression_tendsto hP q₀
  have hmod : ∀ᶠ n in atTop, d6CommonClassProgression P q₀ n % P = s := by
    apply Eventually.of_forall
    intro n
    rw [d6_common_class_progression_mod_period, hclass]
  have hmod45 : ∀ᶠ n in atTop, d6CommonClassProgression P q₀ n % 45 = 7 := by
    apply Eventually.of_forall
    intro n
    rw [d6_common_class_progression_mod_45, hhistorical]
  exact tendsto_nhds_unique (hlimits _ hq hmod)
    (d6_general_minimum_gap_sequence_limit hθ hf _ hq hmod45)

/-- The general causal terminal itself constructs one uniform finite family
and one sufficient recovery period. On every class meeting the historical
D6 class, its genuine seeded IG optimizer has the historical degree-six
value, and the same data give the normic and both operational limits.
No optimizer, class constant, period, or limit is assumed here. -/
theorem d6_general_class_variational_and_operational_constants {θ : ℝ}
    (hθ : θ ∈ Set.Ioo DegreeSix.Coupling.lower DegreeSix.Coupling.upper)
    (hf : DegreeSix.Coupling.thetaPoly.aeval θ = 0) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily 16 3 10 D ∧
      (centeredLayerProfileFamily 16 3 10 D).Finite ∧
      ∃ P : ℕ, 0 < P ∧ ghClassZeroRecoveryPeriod 16 3 10 P ∧
        (minpoly ℚ (DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ)).natDegree = 6 ∧
        ∀ s : ℕ, s < P → (∃ q₀ : ℕ, q₀ % P = s ∧ q₀ % 45 = 7) →
          ∃ (high : Fin 3 → Fin 16 → Bool) (δ : Potential 16 3) (B : RealTensor 16 3),
            ghClassSeedProfile 16 3 10 P s D high δ ∧
            ghIGLimitFeasible 16 3 10 high B ∧
            ghClassVariationalMinimum 16 3 10 P s D =
              igProfileEnergyGeneral B δ (scalarRootSlope 16 3 10) ∧
            ghClassVariationalMinimum 16 3 10 P s D =
              ((DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ : ℝ) : EReal) ∧
            0 ≤ DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ ∧
            ∀ (q : ℕ → ℕ), Tendsto q atTop atTop → (∀ᶠ n in atTop, q n % P = s) →
              Tendsto (fun n => ghScaledIntegerGap 16 3 10 (q n)) atTop
                (𝓝 (DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ)) ∧
              Tendsto (fun n => DegreeSix.GeneralCausal.modularRelativeDeficit 16 3 10
                (by norm_num) (q n)) atTop
                (𝓝 (3 * (DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ))) ∧
              Tendsto (fun n => DegreeSix.GeneralCausal.modularAbsoluteDeficit 16 3 10
                (by norm_num) (q n)) atTop
                (𝓝 (3 * (DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ))) := by
  obtain ⟨D, hD, hfamily, hfinite, P, hP, hrecovery, hclasses⟩ :=
    DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics
      (m := 16) (T := 3) (r := 10) (by norm_num) (by norm_num) (by norm_num) (by norm_num)
  refine ⟨D, hD, hfamily, hfinite, P, hP, hrecovery,
    DegreeSix.Coupling.pencil_constant_degree hf, ?_⟩
  intro s hs hcompatible
  obtain ⟨high, δ, B, C, hseed, hB, henergy, hvalue, hC, _, _, _, hlimits⟩ := hclasses s hs
  have hconstant : C = DegreeSix.Coupling.gamma * DegreeSix.Coupling.pencilEnergy θ :=
    d6_class_constant_eq_of_limit hP hθ hf hcompatible
      (fun q hq hmod => (hlimits q hq hmod).1)
  subst C
  refine ⟨high, δ, B, hseed, hB, henergy, hvalue, hC, ?_⟩
  intro q hq hmod
  simpa only [Nat.cast_ofNat] using hlimits q hq hmod

end DegreeSix.GeneralTensor
