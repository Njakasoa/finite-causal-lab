import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Data.EReal.Basic
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Arithmetic

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
variable [FiniteDimensional ℝ V]

def quadraticDual (L : V →ₗ[ℝ] V) (b p : V) : ℝ :=
  2 * inner ℝ b p - inner ℝ (L p) p

def quadraticDualEnergy (L : V →ₗ[ℝ] V) (b : V) : EReal :=
  ⨆ p : V, (quadraticDual L b p : EReal)

omit [FiniteDimensional ℝ V] in
/-- A bounded quadratic dual forces its linear term to annihilate every
    null direction. No positive definiteness or invertibility is assumed. -/
theorem bounded_quadratic_annihilates_kernel (L : V →ₗ[ℝ] V) (b : V) (R : ℝ)
    (hbound : ∀ p : V, quadraticDual L b p ≤ R) :
    ∀ v : V, L v = 0 → inner ℝ b v = 0 := by
  intro v hv
  by_contra ha
  let c : ℝ := (R + 1) / (2 * inner ℝ b v)
  have hc : quadraticDual L b (c • v) = R + 1 := by
    simp only [quadraticDual, map_smul, hv, smul_zero, inner_zero_left,
      inner_smul_right, c]
    field_simp
    ring
  have h := hbound (c • v)
  rw [hc] at h
  linarith

/-- In finite dimension, symmetry identifies the range with the orthogonal
    complement of the kernel. The resulting solution may be nonunique. -/
theorem bounded_quadratic_compatible (L : V →ₗ[ℝ] V) (b : V) (R : ℝ)
    (hL : L.IsSymmetric) (hbound : ∀ p : V, quadraticDual L b p ≤ R) :
    ∃ p : V, L p = b := by
  have hb : b ∈ L.kerᗮ := by
    apply (L.ker.mem_orthogonal' b).mpr
    intro v hv
    exact bounded_quadratic_annihilates_kernel L b R hbound v hv
  rw [LinearMap.orthogonal_ker, hL.adjoint_eq] at hb
  exact hb

omit [FiniteDimensional ℝ V] in
theorem quadratic_dual_energy_nonneg (L : V →ₗ[ℝ] V) (b : V) :
    0 ≤ quadraticDualEnergy L b := by
  have h : (quadraticDual L b 0 : EReal) ≤ quadraticDualEnergy L b :=
    le_iSup (fun p : V => (quadraticDual L b p : EReal)) 0
  simpa [quadraticDual] using h

/-- Finiteness of the actual extended supremum supplies a compatible
    stationarity equation even for a singular symmetric operator. -/
theorem finite_quadratic_compatible (L : V →ₗ[ℝ] V) (b : V)
    (hL : L.IsSymmetric) (hfinite : quadraticDualEnergy L b ≠ ⊤) :
    ∃ p : V, L p = b := by
  have hbot : quadraticDualEnergy L b ≠ ⊥ :=
    ne_of_gt (lt_of_lt_of_le (EReal.bot_lt_coe 0) (quadratic_dual_energy_nonneg L b))
  have he := EReal.coe_toReal hfinite hbot
  apply bounded_quadratic_compatible L b (quadraticDualEnergy L b).toReal hL
  intro p
  apply EReal.coe_le_coe_iff.mp
  rw [he]
  exact le_iSup (fun p : V => (quadraticDual L b p : EReal)) p

end DegreeSix.Arithmetic
