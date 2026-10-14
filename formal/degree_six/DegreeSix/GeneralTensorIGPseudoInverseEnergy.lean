import DegreeSix.GeneralTensorIGKernelEnergy
import DegreeSix.GeneralQuadraticPseudoInverse

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Classical

/-- Moore-Penrose inverse of the actual Laplacian on the centered space.
The construction includes the projection and works for singular tensors. -/
def igPseudoInverse {m T : ℕ} (B : RealTensor m T) :
    centeredPotentialSpace m T →ₗ[ℝ] centeredPotentialSpace m T :=
  DegreeSix.QuadraticEnergy.normalPseudoInverseMap (igIncidence B)

/-- All four Moore-Penrose equations are proved for the constructed map,
not assumed as an interface or a property of an external solver. -/
theorem ig_pseudo_inverse_penrose {m T : ℕ} (B : RealTensor m T) :
    (igLaplacian B).comp ((igPseudoInverse B).comp (igLaplacian B)) =
        igLaplacian B ∧
      (igPseudoInverse B).comp ((igLaplacian B).comp (igPseudoInverse B)) =
        igPseudoInverse B ∧
      ((igLaplacian B).comp (igPseudoInverse B)).adjoint =
        (igLaplacian B).comp (igPseudoInverse B) ∧
      ((igPseudoInverse B).comp (igLaplacian B)).adjoint =
        (igPseudoInverse B).comp (igLaplacian B) := by
  obtain ⟨h1,h2⟩ := DegreeSix.QuadraticEnergy.normal_pseudo_inverse_penrose (igIncidence B)
  obtain ⟨h3,h4⟩ := DegreeSix.QuadraticEnergy.normal_pseudo_inverse_adjoint_products (igIncidence B)
  exact ⟨h1,h2,h3,h4⟩

theorem ig_profile_vector_kernel_orthogonal {m T : ℕ}
    (B : RealTensor m T) (hB : ∀ e, 0 ≤ B e)
    (δ : Potential m T) (hδ : amplitudeCenteredGeneral δ)
    (hker : ∀ x : Potential m T, amplitudeCenteredGeneral x →
      amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0) :
    centeredPotentialVector δ hδ ∈ (igIncidence B).kerᗮ := by
  rw [Submodule.mem_orthogonal']
  intro z hz
  rw [vector_potential_inner]
  exact hker (vectorPotential z) (vector_potential_centered z)
    ((ig_incidence_zero_iff_graph_zero B hB z).1 hz)

/-- The exact finite physical energy is expressed by the proved
Moore-Penrose inverse of the projected operator, under the full kernel
condition. The same formula without this guard would be false. -/
theorem ig_profile_energy_eq_pseudo_inverse {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hδ : amplitudeCenteredGeneral δ) (c : ℝ)
    (hker : ∀ x : Potential m T, amplitudeCenteredGeneral x →
      amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0) :
    igProfileEnergyGeneral B δ c =
      ((c^2/(2*(m:ℝ)) * amplitudeDotGeneral δ
        (vectorPotential (igPseudoInverse B (centeredPotentialVector δ hδ))) : ℝ) : EReal) := by
  have hv := DegreeSix.QuadraticEnergy.normal_pseudo_inverse_of_compatible
    (igIncidence B) (centeredPotentialVector δ hδ)
    (ig_profile_vector_kernel_orthogonal B hB δ hδ hker)
  exact ig_profile_energy_eq_of_normal_solution hm hT B hB δ hδ c
    (igPseudoInverse B (centeredPotentialVector δ hδ)) hv

/-- Complete finite/infinite dichotomy for nonzero physical slope.
No connectedness, rationality, positive cell floor or seed is required. -/
theorem ig_profile_energy_pseudo_inverse_dichotomy {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hδ : amplitudeCenteredGeneral δ) (c : ℝ) (hc : c ≠ 0) :
    igProfileEnergyGeneral B δ c =
      if (∀ x : Potential m T, amplitudeCenteredGeneral x →
        amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0) then
        ((c^2/(2*(m:ℝ)) * amplitudeDotGeneral δ
          (vectorPotential (igPseudoInverse B (centeredPotentialVector δ hδ))) : ℝ) : EReal)
      else ⊤ := by
  classical
  split_ifs with hker
  · exact ig_profile_energy_eq_pseudo_inverse hm hT B hB δ hδ c hker
  · by_contra h
    exact hker ((ig_profile_energy_ne_top_iff_full_kernel hm hT B hB δ hδ c hc).mp h)

/-- The maximizing affine space is based on the canonical projected solve.
The incidence kernel is still allowed to be nontrivial. -/
theorem ig_profile_pseudo_inverse_maximizers {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (B : RealTensor m T)
    (hB : ∀ e, 0 ≤ B e) (δ : Potential m T)
    (hδ : amplitudeCenteredGeneral δ) (c : ℝ)
    (hker : ∀ x : Potential m T, amplitudeCenteredGeneral x →
      amplitudeGraphGeneral B x = 0 → amplitudeDotGeneral δ x = 0)
    (x : centeredPotentialSpace m T) :
    (igProfileObjectiveGeneral B δ c (vectorPotential x) : EReal) =
        igProfileEnergyGeneral B δ c ↔
      igIncidence B (x + ((c*(T:ℝ))/(m:ℝ)) •
        (igPseudoInverse B (centeredPotentialVector δ hδ))) = 0 := by
  have hv := DegreeSix.QuadraticEnergy.normal_pseudo_inverse_of_compatible
    (igIncidence B) (centeredPotentialVector δ hδ)
    (ig_profile_vector_kernel_orthogonal B hB δ hδ hker)
  exact ig_profile_maximizers_iff hm hT B hB δ hδ c
    (igPseudoInverse B (centeredPotentialVector δ hδ)) x hv

end DegreeSix.GeneralTensor
