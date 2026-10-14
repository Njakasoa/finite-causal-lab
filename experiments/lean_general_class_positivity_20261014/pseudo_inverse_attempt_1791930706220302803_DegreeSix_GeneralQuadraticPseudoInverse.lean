import DegreeSix.GeneralQuadraticEnergy
import Mathlib.Analysis.InnerProductSpace.Projection.Basic

set_option autoImplicit false
noncomputable section

namespace DegreeSix.QuadraticEnergy

variable {V W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [FiniteDimensional ℝ V] [NormedAddCommGroup W] [InnerProductSpace ℝ W]
  [FiniteDimensional ℝ W]

local instance : CompleteSpace V := FiniteDimensional.complete ℝ V

/-- A normal operator maps the whole space into the orthogonal complement
of its full incidence kernel. -/
theorem normal_mem_kernel_orthogonal (R : V →ₗ[ℝ] W) (v : V) :
    R.adjoint (R v) ∈ R.kerᗮ := by
  rw [R.orthogonal_ker]
  exact ⟨R v, rfl⟩

/-- The unique normal-equation solution orthogonal to the kernel is
constructed from an arbitrary solution by a genuine orthogonal projection. -/
theorem unique_orthogonal_normal_solution (R : V →ₗ[ℝ] W) (δ : V)
    (hδ : δ ∈ R.kerᗮ) :
    ∃! v : V, v ∈ R.kerᗮ ∧ R.adjoint (R v) = δ := by
  have hker : ∀ z : V, R z = 0 → inner ℝ δ z = 0 := by
    intro z hz
    exact (Submodule.mem_orthogonal' _ _).mp hδ z hz
  obtain ⟨v, hv⟩ := normal_solution_of_kernel_annihilation R δ hker
  let u : V := v - R.ker.starProjection v
  have hproj : R (R.ker.starProjection v) = 0 :=
    R.ker.starProjection_apply_mem v
  have hu : u ∈ R.kerᗮ := R.ker.sub_starProjection_mem_orthogonal v
  have hnu : R.adjoint (R u) = δ := by
    dsimp [u]
    rw [map_sub, hproj, sub_zero, hv]
  refine ⟨u, ⟨hu, hnu⟩, ?_⟩
  intro z hz
  have hn : (R.adjoint.comp R) (z-u) = 0 := by
    simp only [LinearMap.comp_apply, map_sub, hz.2, hnu, sub_self]
  have hzk : z-u ∈ R.ker := by
    rw [← R.ker_adjoint_comp_self]
    exact hn
  have hzo : z-u ∈ R.kerᗮ := R.kerᗮ.sub_mem hz.1 hu
  have hzero : inner ℝ (z-u) (z-u) = 0 :=
    (Submodule.mem_orthogonal' _ _).mp hzo (z-u) hzk
  exact sub_eq_zero.mp (inner_self_eq_zero.mp hzero)

/-- The Moore-Penrose action on any vector: first project the forcing onto
the normal range, then solve uniquely perpendicular to the kernel. -/
def normalPseudoInverse (R : V →ₗ[ℝ] W) (δ : V) : V :=
  Classical.choose (unique_orthogonal_normal_solution R (R.kerᗮ.starProjection δ)
    (R.kerᗮ.starProjection_apply_mem δ))

theorem normal_pseudo_inverse_spec (R : V →ₗ[ℝ] W) (δ : V) :
    normalPseudoInverse R δ ∈ R.kerᗮ ∧
      R.adjoint (R (normalPseudoInverse R δ)) = R.kerᗮ.starProjection δ :=
  (Classical.choose_spec (unique_orthogonal_normal_solution R
    (R.kerᗮ.starProjection δ) (R.kerᗮ.starProjection_apply_mem δ))).1

theorem normal_pseudo_inverse_of_compatible (R : V →ₗ[ℝ] W) (δ : V)
    (hδ : δ ∈ R.kerᗮ) :
    R.adjoint (R (normalPseudoInverse R δ)) = δ := by
  rw [(normal_pseudo_inverse_spec R δ).2,
    Submodule.starProjection_eq_self_iff.mpr hδ]

/-- The projected solve is linear; it is not a choice of unrelated
solutions for different forcing vectors. -/
theorem normal_pseudo_inverse_add (R : V →ₗ[ℝ] W) (δ η : V) :
    normalPseudoInverse R (δ+η) = normalPseudoInverse R δ + normalPseudoInverse R η := by
  have h := unique_orthogonal_normal_solution R
    (R.kerᗮ.starProjection (δ+η)) (R.kerᗮ.starProjection_apply_mem (δ+η))
  apply h.unique
  · exact (normal_pseudo_inverse_spec R (δ+η))
  · constructor
    · exact R.kerᗮ.add_mem (normal_pseudo_inverse_spec R δ).1
        (normal_pseudo_inverse_spec R η).1
    · simp only [map_add, (normal_pseudo_inverse_spec R δ).2,
        (normal_pseudo_inverse_spec R η).2]

theorem normal_pseudo_inverse_smul (R : V →ₗ[ℝ] W) (a : ℝ) (δ : V) :
    normalPseudoInverse R (a • δ) = a • normalPseudoInverse R δ := by
  have h := unique_orthogonal_normal_solution R
    (R.kerᗮ.starProjection (a • δ)) (R.kerᗮ.starProjection_apply_mem (a • δ))
  apply h.unique
  · exact (normal_pseudo_inverse_spec R (a • δ))
  · constructor
    · exact R.kerᗮ.smul_mem a (normal_pseudo_inverse_spec R δ).1
    · simp only [map_smul, (normal_pseudo_inverse_spec R δ).2]

def normalPseudoInverseMap (R : V →ₗ[ℝ] W) : V →ₗ[ℝ] V where
  toFun := normalPseudoInverse R
  map_add' := normal_pseudo_inverse_add R
  map_smul' := normal_pseudo_inverse_smul R

/-- Left and right products are the SAME orthogonal range projection. -/
theorem normal_pseudo_inverse_products (R : V →ₗ[ℝ] W) (x : V) :
    R.adjoint (R (normalPseudoInverse R x)) = R.kerᗮ.starProjection x ∧
      normalPseudoInverse R (R.adjoint (R x)) = R.kerᗮ.starProjection x := by
  refine ⟨(normal_pseudo_inverse_spec R x).2, ?_⟩
  have hnormal : R.adjoint (R (R.kerᗮ.starProjection x)) = R.adjoint (R x) := by
    have hz : x - R.kerᗮ.starProjection x ∈ R.ker := by
      have h := R.kerᗮ.sub_starProjection_mem_orthogonal x
      simpa only [Submodule.orthogonal_orthogonal] using h
    change R (x - R.kerᗮ.starProjection x) = 0 at hz
    rw [map_sub, sub_eq_zero] at hz
    rw [← hz]
  have h := unique_orthogonal_normal_solution R (R.adjoint (R x))
    (normal_mem_kernel_orthogonal R x)
  apply h.unique
  · exact ⟨(normal_pseudo_inverse_spec R _).1,
      normal_pseudo_inverse_of_compatible R _ (normal_mem_kernel_orthogonal R x)⟩
  · exact ⟨R.kerᗮ.starProjection_apply_mem x, hnormal⟩

/-- The first two Moore-Penrose equations, as exact operator identities. -/
theorem normal_pseudo_inverse_penrose (R : V →ₗ[ℝ] W) :
    (R.adjoint.comp R).comp ((normalPseudoInverseMap R).comp (R.adjoint.comp R)) =
        R.adjoint.comp R ∧
      (normalPseudoInverseMap R).comp ((R.adjoint.comp R).comp (normalPseudoInverseMap R)) =
        normalPseudoInverseMap R := by
  constructor
  · ext x
    exact normal_pseudo_inverse_of_compatible R _ (normal_mem_kernel_orthogonal R x)
  · ext x
    rw [LinearMap.comp_apply, LinearMap.comp_apply]
    change normalPseudoInverse R (R.adjoint (R (normalPseudoInverse R x))) =
      normalPseudoInverse R x
    rw [(normal_pseudo_inverse_products R _).2,
      Submodule.starProjection_eq_self_iff.mpr (normal_pseudo_inverse_spec R x).1]

/-- Both products are the orthogonal projection onto the normal range,
as operator identities on the full finite-dimensional space. -/
theorem normal_pseudo_inverse_projection_products (R : V →ₗ[ℝ] W) :
    (R.adjoint.comp R).comp (normalPseudoInverseMap R) =
        R.kerᗮ.starProjection.toLinearMap ∧
      (normalPseudoInverseMap R).comp (R.adjoint.comp R) =
        R.kerᗮ.starProjection.toLinearMap := by
  constructor
  · ext x
    exact (normal_pseudo_inverse_products R x).1
  · ext x
    exact (normal_pseudo_inverse_products R x).2

/-- The two remaining Moore-Penrose equations: both products are
self-adjoint, including when the incidence operator is singular. -/
theorem normal_pseudo_inverse_adjoint_products (R : V →ₗ[ℝ] W) :
    ((R.adjoint.comp R).comp (normalPseudoInverseMap R)).adjoint =
        (R.adjoint.comp R).comp (normalPseudoInverseMap R) ∧
      ((normalPseudoInverseMap R).comp (R.adjoint.comp R)).adjoint =
        (normalPseudoInverseMap R).comp (R.adjoint.comp R) := by
  rw [(normal_pseudo_inverse_projection_products R).1,
    (normal_pseudo_inverse_projection_products R).2]
  exact ⟨(R.kerᗮ.starProjection_isSymmetric).adjoint_eq,
    (R.kerᗮ.starProjection_isSymmetric).adjoint_eq⟩

end DegreeSix.QuadraticEnergy
