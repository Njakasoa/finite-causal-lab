import DegreeSix.GeneralTensorAmplitudeEnergy

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology

/-- The physical-coordinate energy is an extended supremum over every centered
real potential, with no positivity or connectivity assumption on B. -/
def igProfileEnergyGeneral {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) : EReal :=
  ⨆ x : {x : Potential m T // amplitudeCenteredGeneral x},
    (igProfileObjectiveGeneral B δ c x.1 : EReal)

theorem ig_profile_energy_test_le {m T : ℕ} (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) (x : Potential m T)
    (hx : amplitudeCenteredGeneral x) :
    (igProfileObjectiveGeneral B δ c x : EReal) ≤ igProfileEnergyGeneral B δ c := by
  exact le_iSup (fun v : {v : Potential m T // amplitudeCenteredGeneral v} =>
    (igProfileObjectiveGeneral B δ c v.1 : EReal)) ⟨x, hx⟩

/-- The two extended energies agree under an actual bijective rescaling.
In particular this equality also preserves the value +infinity. -/
theorem ig_profile_energy_eq_amplitude_energy {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) :
    igProfileEnergyGeneral B δ c = amplitudeEnergyGeneral B δ c := by
  have hm0 : (m : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hm)
  have hT0 : (T : ℝ) ≠ 0 := by exact_mod_cast (Nat.ne_of_gt hT)
  apply le_antisymm
  · apply iSup_le
    intro x
    rw [← amplitude_energy_objective_physical hm hT]
    exact amplitude_energy_test_le B δ c _
      (amplitude_centered_scale x.1 x.2 ((m : ℝ)/(T : ℝ)))
  · apply iSup_le
    intro u
    let x : Potential m T := fun t i => ((T : ℝ)/(m : ℝ))*u.1 t i
    have hx : amplitudeCenteredGeneral x :=
      amplitude_centered_scale u.1 u.2 ((T : ℝ)/(m : ℝ))
    have he : (fun t i => ((m : ℝ)/(T : ℝ))*x t i) = u.1 := by
      funext t i
      dsimp [x]
      field_simp
    have h := ig_profile_energy_test_le B δ c x hx
    rw [← amplitude_energy_objective_physical hm hT B δ x c, he] at h
    exact h

theorem ig_profile_energy_nonneg {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (δ : Potential m T) (c : ℝ) : 0 ≤ igProfileEnergyGeneral B δ c := by
  rw [ig_profile_energy_eq_amplitude_energy hm hT]
  exact amplitude_energy_nonneg B δ c

end DegreeSix.GeneralTensor
