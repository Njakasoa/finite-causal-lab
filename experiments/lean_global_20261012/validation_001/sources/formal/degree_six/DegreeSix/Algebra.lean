import DegreeSix.FiniteCertificates
import DegreeSix.Witnesses
import Mathlib.FieldTheory.Minpoly.Field
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.ReduceModChar
import Mathlib.Tactic.NormNum.IsCoprime

/-!
The algebraic part of D6. All root statements are universally quantified
over field extensions of ℚ. The only root hypothesis is `thetaPoly.aeval θ = 0`.
The determinant denominator is proved nonzero, not assumed nonzero.
Existence and localization of a physical real root are handled separately.
No IG, CP, PB, minimization, or asymptotic claim is asserted here.
-/

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix
open Polynomial

theorem thetaZ_degree : thetaZ.natDegree = 6 := by
  unfold thetaZ
  compute_degree!

theorem energyZ_degree : energyZ.natDegree = 6 := by
  unfold energyZ
  compute_degree!

theorem thetaPoly_degree : thetaPoly.natDegree = 6 := by
  unfold thetaPoly
  compute_degree!

theorem energyPoly_degree : energyPoly.natDegree = 6 := by
  unfold energyPoly
  compute_degree!

theorem denPoly_degree : denPoly.natDegree = 4 := by
  unfold denPoly
  compute_degree!

theorem thetaZ_primitive : thetaZ.IsPrimitive := by
  intro r hr
  have hc : IsCoprime (thetaZ.coeff 0) (thetaZ.coeff 1) := by
    norm_num [thetaZ]
  exact hc.isUnit_of_dvd' ((C_dvd_iff_dvd_coeff r thetaZ).1 hr 0)
    ((C_dvd_iff_dvd_coeff r thetaZ).1 hr 1)

theorem energyZ_primitive : energyZ.IsPrimitive := by
  intro r hr
  have hc : IsCoprime (energyZ.coeff 0) (energyZ.coeff 4) := by
    norm_num [energyZ, coeff_X]
  exact hc.isUnit_of_dvd' ((C_dvd_iff_dvd_coeff r energyZ).1 hr 0)
    ((C_dvd_iff_dvd_coeff r energyZ).1 hr 4)

theorem thetaZ_map53 : thetaZ.map (Int.castRingHom (ZMod 53)) = theta53 := by
  norm_num [thetaZ, theta53]
  reduce_mod_char

theorem energyZ_map53 : energyZ.map (Int.castRingHom (ZMod 53)) = energy53 := by
  norm_num [energyZ, energy53]
  reduce_mod_char

theorem thetaZ_irreducible : Irreducible thetaZ := by
  apply primitive_irreducible_of_map (Int.castRingHom (ZMod 53)) thetaZ_primitive
  · rw [thetaZ_map53, theta53_degree, thetaZ_degree]
  · rw [thetaZ_map53]
    exact theta53_irreducible

theorem energyZ_irreducible : Irreducible energyZ := by
  apply primitive_irreducible_of_map (Int.castRingHom (ZMod 53)) energyZ_primitive
  · rw [energyZ_map53, energy53_degree, energyZ_degree]
  · rw [energyZ_map53]
    exact energy53_irreducible

theorem thetaPoly_irreducible : Irreducible thetaPoly := by
  have h := (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast thetaZ_primitive).mp thetaZ_irreducible
  simpa [thetaZ, thetaPoly] using h

theorem energyPoly_irreducible : Irreducible energyPoly := by
  have h := (Polynomial.IsPrimitive.Int.irreducible_iff_irreducible_map_cast energyZ_primitive).mp energyZ_irreducible
  simpa [energyZ, energyPoly] using h

section FieldExtension
variable {K : Type*} [Field K] [Algebra ℚ K]

theorem minpoly_degree_of_root {p : ℚ[X]} (hp : Irreducible p)
    (hd : p.natDegree = 6) {a : K} (ha : p.aeval a = 0) :
    (minpoly ℚ a).natDegree = 6 := by
  rw [← minpoly.eq_of_irreducible hp ha,
    natDegree_mul hp.ne_zero (C_ne_zero.mpr (inv_ne_zero (leadingCoeff_ne_zero.mpr hp.ne_zero))),
    natDegree_C, add_zero, hd]

theorem theta_minpoly_eq {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    minpoly ℚ θ = thetaPoly * C thetaPoly.leadingCoeff⁻¹ :=
  (minpoly.eq_of_irreducible thetaPoly_irreducible hθ).symm

theorem theta_minpoly_degree {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    (minpoly ℚ θ).natDegree = 6 :=
  minpoly_degree_of_root thetaPoly_irreducible thetaPoly_degree hθ

theorem denominator_ne_zero {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    denPoly.aeval θ ≠ 0 := by
  intro hD
  have hdvd := (thetaPoly_irreducible.dvd_iff_aeval_eq_zero hθ).1 hD
  have hD0 : denPoly ≠ 0 := by
    intro h
    have hd := denPoly_degree
    simp [h] at hd
  have hd := natDegree_le_of_dvd hdvd hD0
  rw [thetaPoly_degree, denPoly_degree] at hd
  omega

/-- N and D share the factor 4100625, so this is exactly the manuscript's N/D. -/
def energy (θ : K) : K := numPoly.aeval θ / denPoly.aeval θ

def constant (θ : K) : K := (2025 / 524288 : ℚ) • energy θ

theorem energy_is_root {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    energyPoly.aeval (energy θ) = 0 := by
  have hD := denominator_ne_zero hθ
  have hid := congrArg (Polynomial.aeval θ) elimination_identity
  simp only [map_add, map_mul, map_pow, map_ofNat, map_neg,
    hθ, zero_mul] at hid
  have hz : energyPoly.aeval (energy θ) * denPoly.aeval θ ^ 6 = 0 := by
    simp only [energyPoly, energy, map_add, map_mul, map_pow, map_ofNat,
      map_neg, aeval_X]
    field_simp
    linear_combination hid
  exact (mul_eq_zero.mp hz).resolve_right (pow_ne_zero 6 hD)

theorem energy_minpoly_eq {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    minpoly ℚ (energy θ) = energyPoly * C energyPoly.leadingCoeff⁻¹ :=
  (minpoly.eq_of_irreducible energyPoly_irreducible (energy_is_root hθ)).symm

theorem energy_minpoly_degree {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    (minpoly ℚ (energy θ)).natDegree = 6 :=
  minpoly_degree_of_root energyPoly_irreducible energyPoly_degree (energy_is_root hθ)

end FieldExtension

/-- A rational change of variable defining an annihilator for C. -/
def constantPoly : ℚ[X] := energyPoly.comp (C (524288 / 2025) * X)

theorem constantPoly_irreducible : Irreducible constantPoly := by
  let a : ℚ := 524288 / 2025
  let _ : Invertible a := invertibleOfNonzero (by norm_num [a])
  have hi := (MulEquiv.irreducible_iff (Polynomial.algEquivCMulXAddC a 0)).mpr
    energyPoly_irreducible
  simpa [constantPoly, Polynomial.algEquivCMulXAddC_apply, a, comp_eq_aeval] using hi

theorem constantPoly_degree : constantPoly.natDegree = 6 := by
  rw [constantPoly, natDegree_comp, energyPoly_degree]
  have hl : (C (524288 / 2025) * X : ℚ[X]).natDegree = 1 := by compute_degree!
  rw [hl]

section FieldExtension
variable {K : Type*} [Field K] [Algebra ℚ K]

theorem constant_is_root {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    constantPoly.aeval (constant θ) = 0 := by
  have hscale : (C (524288 / 2025) * X : ℚ[X]).aeval (constant θ) = energy θ := by
    simp only [map_mul, aeval_C, aeval_X, constant, Algebra.smul_def]
    rw [← mul_assoc, ← map_mul]
    norm_num
  rw [constantPoly, aeval_comp, hscale]
  exact energy_is_root hθ

/-- The algebraic certificate: root, energy, and scaled constant all have
minimal polynomial degree exactly six. It does not identify a causal limit. -/
theorem algebraic_degree_six {θ : K} (hθ : thetaPoly.aeval θ = 0) :
    (minpoly ℚ θ).natDegree = 6 ∧
    (minpoly ℚ (energy θ)).natDegree = 6 ∧
    (minpoly ℚ (constant θ)).natDegree = 6 := by
  exact ⟨theta_minpoly_degree hθ, energy_minpoly_degree hθ,
    minpoly_degree_of_root constantPoly_irreducible constantPoly_degree (constant_is_root hθ)⟩

end FieldExtension
end DegreeSix
