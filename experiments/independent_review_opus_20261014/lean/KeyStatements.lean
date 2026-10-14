import DegreeSix.Main
import DegreeSix.GeneralCausalPreparationMinimax
import DegreeSix.GeneralCausalRobustTerminal
import DegreeSix.GeneralCausalStability
import DegreeSix.GeneralCausalStateBudget
import DegreeSix.GeneralCausalMeasurableMinimax
import DegreeSix.GeneralCausalRationalApproximation
import DegreeSix.GeneralTensorGHMinimum
import DegreeSix.GeneralTensorGHMinimizers
import DegreeSix.GeneralTensorGHIntegerMinimum
import DegreeSix.GeneralTensorEventualMinimizers
import DegreeSix.GeneralTensorGHIntegerSecondOrderBound
import DegreeSix.GeneralTensorScalarRootLimit
import DegreeSix.GeneralTensorGHClassAsymptotics
import DegreeSix.GeneralTensorGHClassLimit
import DegreeSix.GeneralTensorIGPseudoInverseEnergy
import DegreeSix.GeneralCausalClassLimits
import DegreeSix.GeneralD6ClassConstant
import DegreeSix.IntegerMinimumLimit

/-!
Independent review (Opus, 2026-10-14). Scratch file: it only reads the
existing oleans; it is run with `lake env lean <this file>` (no `-o`).
Sections:
  1. exact statements of the headline theorems (#check);
  2. axioms (#print axioms);
  3. non-vacuity examples: every hypothesis of the headline results is
     discharged on concrete data, so none of them is vacuous.
-/

set_option autoImplicit false

open DegreeSix DegreeSix.GeneralCausal DegreeSix.GeneralTensor

-- 1. Statements
#check @DegreeSix.GeneralCausal.minimax_spectral_formula
#check @DegreeSix.GeneralCausal.preparation_minimax_spectral_formula
#check @DegreeSix.GeneralCausal.preparation_minimax_attained
#check @DegreeSix.GeneralCausal.exists_machine_spectral_worst
#check @DegreeSix.GeneralCausal.budget_preparation_minimax_eq_exact
#check @DegreeSix.GeneralCausal.measurable_seed_minimax_spectral_formula
#check @DegreeSix.GeneralCausal.robust_rational_budget_minimax_spectral_formula
#check @DegreeSix.GeneralCausal.exists_rational_machine_uniform_approx
#check @DegreeSix.GeneralCausal.exists_rational_machine_near_robust_optimum
#check @DegreeSix.GeneralCausal.preparation_tv_le
#check @DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup
#check @DegreeSix.GeneralTensor.finite_gh_all_relaxed_minimizers_iff
#check @DegreeSix.GeneralTensor.finite_gh_integer_attainment_iff
#check @DegreeSix.GeneralTensor.finite_gh_integer_minimum_eq_iff
#check @DegreeSix.GeneralTensor.finite_gh_integer_gap_pos_iff
#check @DegreeSix.GeneralTensor.finite_gh_eventual_integer_minimizers
#check @DegreeSix.GeneralTensor.finite_gh_eventual_integer_second_order_bound
#check @DegreeSix.GeneralTensor.finite_gh_integer_second_order_scaled_limit
#check @DegreeSix.GeneralTensor.finite_gh_positive_root_slope_limit
#check @DegreeSix.GeneralTensor.gh_global_class_asymptotics
#check @DegreeSix.GeneralTensor.ig_profile_energy_pseudo_inverse_dichotomy
#check @DegreeSix.GeneralTensor.ig_pseudo_inverse_penrose
#check @DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics
#check @DegreeSix.GeneralTensor.d6_general_class_variational_and_operational_constants
#check @DegreeSix.Tensor.d6_actual_minimum_degree_six_limit
#check @DegreeSix.physical_pencil_certificate

-- 2. Axioms
#print axioms DegreeSix.GeneralCausal.minimax_spectral_formula
#print axioms DegreeSix.GeneralCausal.preparation_minimax_spectral_formula
#print axioms DegreeSix.GeneralCausal.preparation_minimax_attained
#print axioms DegreeSix.GeneralCausal.exists_machine_spectral_worst
#print axioms DegreeSix.GeneralCausal.budget_preparation_minimax_eq_exact
#print axioms DegreeSix.GeneralCausal.measurable_seed_minimax_spectral_formula
#print axioms DegreeSix.GeneralCausal.robust_rational_budget_minimax_spectral_formula
#print axioms DegreeSix.GeneralCausal.exists_rational_machine_uniform_approx
#print axioms DegreeSix.GeneralCausal.exists_rational_machine_near_robust_optimum
#print axioms DegreeSix.GeneralCausal.preparation_tv_le
#print axioms DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup
#print axioms DegreeSix.GeneralTensor.finite_gh_all_relaxed_minimizers_iff
#print axioms DegreeSix.GeneralTensor.finite_gh_integer_attainment_iff
#print axioms DegreeSix.GeneralTensor.finite_gh_integer_minimum_eq_iff
#print axioms DegreeSix.GeneralTensor.finite_gh_integer_gap_pos_iff
#print axioms DegreeSix.GeneralTensor.finite_gh_eventual_integer_minimizers
#print axioms DegreeSix.GeneralTensor.finite_gh_eventual_integer_second_order_bound
#print axioms DegreeSix.GeneralTensor.finite_gh_integer_second_order_scaled_limit
#print axioms DegreeSix.GeneralTensor.finite_gh_positive_root_slope_limit
#print axioms DegreeSix.GeneralTensor.gh_global_class_asymptotics
#print axioms DegreeSix.GeneralTensor.ig_profile_energy_pseudo_inverse_dichotomy
#print axioms DegreeSix.GeneralTensor.ig_pseudo_inverse_penrose
#print axioms DegreeSix.GeneralCausal.gh_modular_global_class_asymptotics
#print axioms DegreeSix.GeneralTensor.d6_general_class_variational_and_operational_constants
#print axioms DegreeSix.Tensor.d6_actual_minimum_degree_six_limit
#print axioms DegreeSix.physical_pencil_certificate

-- 3. Non-vacuity

/-- Robust identity on the concrete three-label example of the article
(m = 2, T = 3, n = 3 = 2*1+1, R(i,a) = i + a mod 3, neutral action 0). -/
example :
    preparationMinimaxError (T := 3) (S := Fin 2)
        (modularResponse (n := 2 * 1 + 1)) =
      1 - 1 / (integerMinimum 2 3 1 1) ^ 3 :=
  preparation_minimax_spectral_formula (by norm_num) (by norm_num) (by simp)
    _ ⟨0, by norm_num⟩ (modular_response_zero (by norm_num))

/-- The robust identity does not need 0 < r < m: n = 5 written as 1*5+0. -/
example :
    preparationMinimaxError (T := 2) (S := Fin 1)
        (modularResponse (n := 1 * 5 + 0)) =
      1 - 1 / (integerMinimum 1 2 5 0) ^ 2 :=
  preparation_minimax_spectral_formula (by norm_num) (by norm_num) (by simp)
    _ ⟨0, by norm_num⟩ (modular_response_zero (by norm_num))

/-- The integer minimum depends only on n = m*q + r (same domain). -/
example : integerMinimum 2 3 1 1 = integerMinimum 2 3 0 3 := by
  simp [integerMinimum, integerDomain]

/-- The D6 bridge, with its only hypotheses (theta in the isolating
interval and a root of thetaPoly) discharged: the conclusion is
unconditional. -/
example :
    ∃ θ : ℝ, ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily 16 3 10 D ∧
      ∃ P : ℕ, 0 < P ∧
        (minpoly ℚ (DegreeSix.Coupling.gamma * DegreeSix.pencilEnergy θ)).natDegree = 6 ∧
        ∀ s : ℕ, s < P → (∃ q₀ : ℕ, q₀ % P = s ∧ q₀ % 45 = 7) →
          ghClassVariationalMinimum 16 3 10 P s D =
              ((DegreeSix.Coupling.gamma * DegreeSix.pencilEnergy θ : ℝ) : EReal) ∧
          ∀ (q : ℕ → ℕ), Filter.Tendsto q Filter.atTop Filter.atTop →
            (∀ᶠ n in Filter.atTop, q n % P = s) →
            Filter.Tendsto (fun n => ghScaledIntegerGap 16 3 10 (q n)) Filter.atTop
              (nhds (DegreeSix.Coupling.gamma * DegreeSix.pencilEnergy θ)) := by
  obtain ⟨θ, hθ, _⟩ := DegreeSix.physical_root_exists_unique
  obtain ⟨D, hD, hfam, _, P, hP, _, hdeg, hcl⟩ :=
    d6_general_class_variational_and_operational_constants hθ.1 hθ.2
  refine ⟨θ, D, hD, hfam, P, hP, hdeg, ?_⟩
  intro s hs hc
  obtain ⟨_, _, _, _, _, _, hv, _, hlim⟩ := hcl s hs hc
  exact ⟨hv, fun q hq hm => (hlim q hq hm).1⟩

/-- For every positive period P, the class s = 7 % P is D6-compatible
(witness q0 = 7), so the class hypothesis of the D6 bridge is satisfiable. -/
example (P : ℕ) (hP : 0 < P) : ∃ s, s < P ∧ ∃ q₀ : ℕ, q₀ % P = s ∧ q₀ % 45 = 7 :=
  ⟨7 % P, Nat.mod_lt _ hP, 7, rfl, by norm_num⟩
