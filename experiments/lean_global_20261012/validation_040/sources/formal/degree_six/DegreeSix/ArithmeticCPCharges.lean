import DegreeSix.GeneralCPProfiles
import Mathlib.FieldTheory.IntermediateField.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Arithmetic
open DegreeSix.GeneralPopulation.IG

/-- The signed finite layer mass is rational exactly, at every natural q. -/
theorem finite_lower_mass_rational (m T r q : ℕ) :
    ∃ a : ℚ, (a : ℝ) = finiteLowerMass m T r q := by
  refine ⟨((m : ℚ) - layerRemainder m T r) * q +
    r * ((layerIndex m T r : ℚ) + 1 - T), ?_⟩
  push_cast
  rfl

theorem relaxed_low_degree_rational (m T r q : ℕ) :
    ∃ a : ℚ, (a : ℝ) = relaxedLowDegree m T r q := by
  obtain ⟨a, ha⟩ := finite_lower_mass_rational m T r q
  refine ⟨((T : ℚ) - layerIndex m T r) * a / ((T : ℚ) * lowSize m r), ?_⟩
  push_cast
  rw [ha]
  rfl

theorem relaxed_high_degree_rational (m T r q : ℕ) :
    ∃ a : ℚ, (a : ℝ) = relaxedHighDegree m T r q := by
  obtain ⟨a, ha⟩ := finite_lower_mass_rational m T r q
  refine ⟨(layerIndex m T r : ℚ) * a / ((T : ℚ) * r), ?_⟩
  push_cast
  rw [ha]
  rfl

theorem ig_relaxed_degree_rational {m T r q : ℕ}
    (side : Fin T → Fin m → Fin 2) (t : Fin T) (i : Fin m) :
    ∃ a : ℚ, (a : ℝ) = GeneralCP.igRelaxedDegree m T r q side t i := by
  unfold GeneralCP.igRelaxedDegree
  split_ifs
  · exact relaxed_high_degree_rational m T r q
  · exact relaxed_low_degree_rational m T r q

/-- Rationality of each charge is a conclusion from an actual pair of
    integer CP tensors and the exact rational relaxed degree. -/
theorem cp_seed_charge_rational {m T r q : ℕ}
    {side : Fin T → Fin m → Fin 2} {δ : Fin T → Fin m → ℝ}
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ) (t : Fin T) (i : Fin m) :
    ∃ a : ℚ, (a : ℝ) = δ t i := by
  obtain ⟨A0, A1, ha0, ha1, hs0, hs1, hmargin, htotal⟩ := hseed
  obtain ⟨d, hd⟩ := ig_relaxed_degree_rational (q := q) side t i
  refine ⟨(GeneralCP.tensorMargin A0 t i : ℚ) - d, ?_⟩
  push_cast
  rw [hmargin, hd]
  simp only [GeneralCP.igProfileDegree]
  ring

/-- Every true CP seed supplies charges in every intermediate field over
    Q. Membership is not an extra hypothesis of this consequence. -/
theorem cp_seed_charge_mem (K : IntermediateField ℚ ℝ) {m T r q : ℕ}
    {side : Fin T → Fin m → Fin 2} {δ : Fin T → Fin m → ℝ}
    (hseed : GeneralCP.IGProfileFeasible m T r q side δ) (t : Fin T) (i : Fin m) :
    δ t i ∈ K := by
  obtain ⟨a, ha⟩ := cp_seed_charge_rational hseed t i
  rw [← ha]
  exact K.algebraMap_mem a

end DegreeSix.Arithmetic
