import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Data.EReal.Basic
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section

namespace DegreeSix.QuadraticEnergy
open scoped BigOperators

variable {V W : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
  [FiniteDimensional ℝ V] [NormedAddCommGroup W] [InnerProductSpace ℝ W]
  [FiniteDimensional ℝ W]

/-- The quadratic objective of an actual finite-dimensional incidence map. -/
def objective (R : V →ₗ[ℝ] W) (δ : V) (a b : ℝ) (x : V) : ℝ :=
  -a * inner ℝ δ x - b / 2 * inner ℝ (R x) (R x)

def energy (R : V →ₗ[ℝ] W) (δ : V) (a b : ℝ) : EReal :=
  ⨆ x : V, (objective R δ a b x : EReal)

omit [FiniteDimensional ℝ V] [FiniteDimensional ℝ W] in
theorem test_le (R : V →ₗ[ℝ] W) (δ : V) (a b : ℝ) (x : V) :
    (objective R δ a b x : EReal) ≤ energy R δ a b :=
  le_iSup (fun z : V => (objective R δ a b z : EReal)) x

/-- Kernel annihilation constructs a solution of the normal equations.
Finite-dimensional range identities discharge existence. -/
theorem normal_solution_of_kernel_annihilation (R : V →ₗ[ℝ] W) (δ : V)
    (h : ∀ z : V, R z = 0 → inner ℝ δ z = 0) :
    ∃ v : V, R.adjoint (R v) = δ := by
  have hmem : δ ∈ R.kerᗮ := by
    rw [Submodule.mem_orthogonal']
    intro z hz
    exact h z hz
  rw [R.orthogonal_ker, ← R.range_adjoint_comp_self] at hmem
  exact hmem

/-- Completing the square for any normal-equation solution, with no
injectivity or connectedness premise. -/
theorem completion_of_squares (R : V →ₗ[ℝ] W) (δ v x : V)
    (a b : ℝ) (hb : b ≠ 0) (hv : R.adjoint (R v) = δ) :
    objective R δ a b x = a^2 / (2*b) * inner ℝ δ v -
      b/2 * inner ℝ (R (x + (a/b) • v)) (R (x + (a/b) • v)) := by
  have hcross : inner ℝ (R v) (R x) = inner ℝ δ x := by
    rw [← R.adjoint_inner_left, hv]
  have hself : inner ℝ (R v) (R v) = inner ℝ δ v := by
    rw [← R.adjoint_inner_left, hv]
  have hcross' : inner ℝ (R x) (R v) = inner ℝ δ x := by
    rw [real_inner_comm]
    exact hcross
  simp only [objective, map_add, map_smul, inner_add_left, inner_add_right,
    real_inner_smul_left, real_inner_smul_right]
  simp only [hcross', hcross, hself]
  field_simp [hb]
  <;> ring

theorem energy_eq_of_normal_solution (R : V →ₗ[ℝ] W) (δ v : V)
    (a b : ℝ) (hb : 0 < b) (hv : R.adjoint (R v) = δ) :
    energy R δ a b = ((a^2 / (2*b) * inner ℝ δ v : ℝ) : EReal) := by
  apply le_antisymm
  · apply iSup_le
    intro x
    apply EReal.coe_le_coe_iff.mpr
    rw [completion_of_squares R δ v x a b (ne_of_gt hb) hv]
    exact sub_le_self _ (mul_nonneg (by positivity) real_inner_self_nonneg)
  · have h := test_le R δ a b (-(a/b) • v)
    have he : objective R δ a b (-(a/b) • v) =
        a^2 / (2*b) * inner ℝ δ v := by
      rw [completion_of_squares R δ v _ a b (ne_of_gt hb) hv]
      simp
    simpa only [he] using h

/-- Every non-annihilated incidence-kernel direction forces infinite energy. -/
omit [FiniteDimensional ℝ V] [FiniteDimensional ℝ W] in
theorem energy_top_of_kernel_witness (R : V →ₗ[ℝ] W) (δ z : V)
    (a b : ℝ) (ha : a ≠ 0) (hz : R z = 0) (hd : inner ℝ δ z ≠ 0) :
    energy R δ a b = ⊤ := by
  rw [EReal.eq_top_iff_forall_lt]
  intro y
  let k : ℝ := -(y+1)/(a * inner ℝ δ z)
  have he : objective R δ a b (k • z) = y+1 := by
    simp only [objective, map_smul, hz, smul_zero, inner_zero_left,
      real_inner_smul_right, mul_zero, sub_zero]
    dsimp [k]
    field_simp [ha, hd]
  have ht := test_le R δ a b (k • z)
  rw [he] at ht
  exact lt_of_lt_of_le (EReal.coe_lt_coe_iff.mpr (by linarith)) ht

/-- The full kernel criterion is necessary and sufficient for finite energy. -/
theorem energy_ne_top_iff_kernel_annihilation (R : V →ₗ[ℝ] W) (δ : V)
    (a b : ℝ) (ha : a ≠ 0) (hb : 0 < b) :
    energy R δ a b ≠ ⊤ ↔ ∀ z : V, R z = 0 → inner ℝ δ z = 0 := by
  constructor
  · intro h z hz
    by_contra hd
    exact h (energy_top_of_kernel_witness R δ z a b ha hz hd)
  · intro h
    obtain ⟨v, hv⟩ := normal_solution_of_kernel_annihilation R δ h
    rw [energy_eq_of_normal_solution R δ v a b hb hv]
    exact EReal.coe_ne_top _

/-- All maximizers are characterized by a translated incidence kernel. -/
theorem objective_eq_energy_iff (R : V →ₗ[ℝ] W) (δ v x : V)
    (a b : ℝ) (hb : 0 < b) (hv : R.adjoint (R v) = δ) :
    (objective R δ a b x : EReal) = energy R δ a b ↔
      R (x + (a/b) • v) = 0 := by
  rw [energy_eq_of_normal_solution R δ v a b hb hv, EReal.coe_eq_coe_iff,
    completion_of_squares R δ v x a b (ne_of_gt hb) hv]
  constructor
  · intro h
    have hzero : inner ℝ (R (x + (a/b) • v)) (R (x + (a/b) • v)) = 0 := by
      nlinarith
    exact (inner_self_eq_zero).mp hzero
  · intro h
    simp [h]

end DegreeSix.QuadraticEnergy
