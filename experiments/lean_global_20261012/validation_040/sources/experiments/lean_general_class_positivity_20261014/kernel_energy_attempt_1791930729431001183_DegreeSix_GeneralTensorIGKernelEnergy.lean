import DegreeSix.GeneralTensorIGKernelGeometry

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 300000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The actual positive-semidefinite operator on the centered constraint
space. Taking the adjoint here includes the centering projection. -/
def igLaplacian {m T : ℕ} (B : RealTensor m T) :
    centeredPotentialSpace m T →ₗ[ℝ] centeredPotentialSpace m T :=
  (igIncidence B).adjoint.comp (igIncidence B)

theorem ig_laplacian_kernel {m T : ℕ} (B : RealTensor m T) :
    (igLaplacian B).ker = (igIncidence B).ker :=
  (igIncidence B).ker_adjoint_comp_self

theorem ig_incidence_objective_eq {m T : ℕ}
    (B : RealTensor m T) (hB : ∀ e, 0 ≤ B e)
    (δ : Potential m T) (hδ : amplitudeCenteredGeneral δ)
    (c : ℝ) (x : centeredPotentialSpace m T) :
    DegreeSix.QuadraticEnergy.objective (igIncidence B)
      (centeredPotentialVector δ hδ) (c/(T:ℝ)) ((m:ℝ)/(T:ℝ)^2) x =
        igProfileObjectiveGeneral B δ c (vectorPotential x) := by
  unfold DegreeSix.QuadraticEnergy.objective igProfileObjectiveGeneral
  rw [vector_potential_inner, ig_incidence_graph_identity B hB x]
  change -(c/(T:ℝ)) * amplitudeDotGeneral δ (vectorPotential x) -
      ((m:ℝ)/(T:ℝ)^2)/2 * amplitudeGraphGeneral B (vectorPotential x) = _
  ring

/-- Both suprema range over the same centered potentials; no admissible
tests are discarded when moving to Euclidean coordinates. -/
theorem ig_incidence_energy_eq {m T : ℕ}
    (B : RealTensor m T) (hB : ∀ e, 0 ≤ B e)
    (δ : Potential m T) (hδ : amplitudeCenteredGeneral δ) (c : ℝ) :
    igProfileEnergyGeneral B δ c =
      DegreeSix.QuadraticEnergy.energy (igIncidence B)
        (centeredPotentialVector δ hδ) (c/(T:ℝ)) ((m:ℝ)/(T:ℝ)^2) := by
  apply le_antisymm
  · apply iSup_le
    intro x
    have ht := DegreeSix.QuadraticEnergy.test_le (igIncidence B)
      (centeredPotentialVector δ hδ) (c/(T:ℝ)) ((m:ℝ)/(T:ℝ)^2)
      (centeredPotentialVector x.1 x.2)
    rw [ig_incidence_objective_eq B hB δ hδ c] at ht
    exact ht
  · apply iSup_le
    intro x
    rw [ig_incidence_objective_eq B hB δ hδ c]
    exact ig_profile_energy_test_le B δ c (vectorPotential x)
      (vector_potential_centered x)

/-- Finiteness is equivalent to annihilation of the entire actual centered
kernel. Singular and disconnected tensors, including B=0, are allowed. -/
theorem ig_profile_energy_ne_top_iff_full_kernel {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hδ : amplitudeCenteredGeneral δ) (c : ℝ) (hc : c ≠ 0) :
    igProfileEnergyGeneral B δ c ≠ ⊤ ↔
      ∀ x : Potential m T, amplitudeCenteredGeneral x →
        amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0 := by
  have hTp : (0:ℝ) < T := by exact_mod_cast hT
  have hmp : (0:ℝ) < m := by exact_mod_cast hm
  rw [ig_incidence_energy_eq B hB δ hδ c,
    DegreeSix.QuadraticEnergy.energy_ne_top_iff_kernel_annihilation
      (igIncidence B) (centeredPotentialVector δ hδ)
      (c/(T:ℝ)) ((m:ℝ)/(T:ℝ)^2)
      (div_ne_zero hc (ne_of_gt hTp)) (by positivity)]
  constructor
  · intro h x hx hzero
    have hz : igIncidence B (centeredPotentialVector x hx) = 0 :=
      (ig_incidence_zero_iff_graph_zero B hB _).2 hzero
    have ht := h (centeredPotentialVector x hx) hz
    rw [vector_potential_inner] at ht
    exact ht
  · intro h x hx
    rw [vector_potential_inner]
    exact h (vectorPotential x) (vector_potential_centered x)
      ((ig_incidence_zero_iff_graph_zero B hB x).1 hx)

/-- The kernel condition constructs an actual normal-equation solution.
Its existence is not an extra hypothesis in the finite-energy direction. -/
theorem ig_normal_solution_exists {m T : ℕ}
    (B : RealTensor m T) (hB : ∀ e, 0 ≤ B e)
    (δ : Potential m T) (hδ : amplitudeCenteredGeneral δ)
    (hker : ∀ x : Potential m T, amplitudeCenteredGeneral x →
      amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0) :
    ∃ v : centeredPotentialSpace m T,
      igLaplacian B v = centeredPotentialVector δ hδ := by
  change ∃ v : centeredPotentialSpace m T,
    (igIncidence B).adjoint (igIncidence B v) = centeredPotentialVector δ hδ
  apply DegreeSix.QuadraticEnergy.normal_solution_of_kernel_annihilation
    (igIncidence B) (centeredPotentialVector δ hδ)
  intro z hz
  rw [vector_potential_inner]
  exact hker (vectorPotential z) (vector_potential_centered z)
    ((ig_incidence_zero_iff_graph_zero B hB z).1 hz)

/-- Exact physical normalization of the finite value, for ANY actual
normal-equation solution. No inverse or uniqueness premise is required. -/
theorem ig_profile_energy_eq_of_normal_solution {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hδ : amplitudeCenteredGeneral δ) (c : ℝ)
    (v : centeredPotentialSpace m T)
    (hv : igLaplacian B v = centeredPotentialVector δ hδ) :
    igProfileEnergyGeneral B δ c =
      ((c^2/(2*(m:ℝ)) * amplitudeDotGeneral δ (vectorPotential v) : ℝ) : EReal) := by
  have hm0 : (m:ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hm
  have hT0 : (T:ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hb : (0:ℝ) < (m:ℝ)/(T:ℝ)^2 := by positivity
  rw [ig_incidence_energy_eq B hB δ hδ c,
    DegreeSix.QuadraticEnergy.energy_eq_of_normal_solution
      (igIncidence B) (centeredPotentialVector δ hδ) v
      (c/(T:ℝ)) ((m:ℝ)/(T:ℝ)^2) hb hv,
    vector_potential_inner]
  congr 1
  change (c/(T:ℝ))^2/(2*((m:ℝ)/(T:ℝ)^2)) *
      amplitudeDotGeneral δ (vectorPotential v) = _
  field_simp [hm0, hT0]

/-- All finite-energy maximizing potentials are exactly a translated
actual incidence kernel in the centered space. -/
theorem ig_profile_maximizers_iff {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hδ : amplitudeCenteredGeneral δ) (c : ℝ)
    (v x : centeredPotentialSpace m T)
    (hv : igLaplacian B v = centeredPotentialVector δ hδ) :
    (igProfileObjectiveGeneral B δ c (vectorPotential x) : EReal) =
        igProfileEnergyGeneral B δ c ↔
      igIncidence B (x + ((c*(T:ℝ))/(m:ℝ)) • v) = 0 := by
  have hm0 : (m:ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hm
  have hT0 : (T:ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hb : (0:ℝ) < (m:ℝ)/(T:ℝ)^2 := by positivity
  rw [ig_incidence_energy_eq B hB δ hδ c,
    ← ig_incidence_objective_eq B hB δ hδ c x,
    DegreeSix.QuadraticEnergy.objective_eq_energy_iff
      (igIncidence B) (centeredPotentialVector δ hδ) v x
      (c/(T:ℝ)) ((m:ℝ)/(T:ℝ)^2) hb hv]
  have he : (c/(T:ℝ))/((m:ℝ)/(T:ℝ)^2) = c*(T:ℝ)/(m:ℝ) := by
    field_simp [hm0, hT0]
  rw [he]

end DegreeSix.GeneralTensor
