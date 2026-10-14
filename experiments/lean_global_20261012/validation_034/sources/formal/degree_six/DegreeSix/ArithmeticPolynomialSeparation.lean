import DegreeSix.ArithmeticFieldObstruction
import Mathlib.NumberTheory.Transcendental.Liouville.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Arithmetic
open Polynomial

/-- The already certified integer degree-six polynomial vanishes at the
    actual pencil energy. This is not a polynomial fitted to an approximation. -/
theorem energy_integer_polynomial_root {θ : ℝ} (hθ : thetaPoly.aeval θ = 0) :
    (energyZ.map (algebraMap ℤ ℝ)).eval (pencilEnergy θ) = 0 := by
  rw [pencil_energy_eq θ (denominator_ne_zero hθ)]
  simpa [energyZ, energyPoly, Polynomial.aeval_def, energy] using
    (energy_is_root (θ := θ) hθ)

/-- A single positive constant separates the energy from every rational,
    with its own reduced denominator to the sixth power. -/
theorem pencil_energy_uniform_rational_separation {θ : ℝ}
    (hθ : thetaPoly.aeval θ = 0) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ x : ℚ,
      κ / (x.den : ℝ)^6 ≤ |pencilEnergy θ - (x : ℝ)| := by
  obtain ⟨A, hA, hbound⟩ := Liouville.exists_pos_real_of_irrational_root
    (pencil_energy_irrational hθ) energyZ_irreducible.ne_zero
    (energy_integer_polynomial_root hθ)
  refine ⟨1 / A, by positivity, ?_⟩
  intro x
  have hd : 0 < (x.den : ℝ) := by exact_mod_cast x.den_pos
  have hs : x.den - 1 + 1 = x.den := Nat.sub_add_cancel (Nat.succ_le_of_lt x.den_pos)
  have hsR : ((x.den - 1 : ℕ) : ℝ) + 1 = (x.den : ℝ) := by exact_mod_cast hs
  have hx : (x.num : ℝ) / (x.den : ℝ) = (x : ℝ) := (Rat.cast_def x).symm
  have h : (1 : ℝ) ≤ (x.den : ℝ)^6 * (|pencilEnergy θ - (x : ℝ)| * A) := by
    simpa only [hsR, energyZ_degree, hx] using hbound x.num (x.den - 1)
  have h' : 1 / A ≤ (x.den : ℝ)^6 * |pencilEnergy θ - (x : ℝ)| := by
    apply (div_le_iff₀ hA).mpr
    nlinarith [h]
  apply (div_le_iff₀ (pow_pos hd 6)).mpr
  simpa only [mul_comm] using h'

/-- A denominator height bound of exponent45 implies a uniform separation
    of exponent270. The actual height bound for coupling energies is an
    explicit hypothesis here, not a conclusion from rationality alone. -/
theorem pencil_energy_height_separation {θ : ℝ} (hθ : thetaPoly.aeval θ = 0) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ N : ℕ, 1 ≤ N → ∀ x : ℚ,
      x.den ≤ 2025 * (4 * N)^45 → pencilEnergy θ ≤ (x : ℝ) →
        κ / (N : ℝ)^270 ≤ (x : ℝ) - pencilEnergy θ := by
  obtain ⟨c, hc, hsep⟩ := pencil_energy_uniform_rational_separation hθ
  let D : ℝ := (2025 : ℝ)^6 * (4 : ℝ)^270
  have hD : 0 < D := by dsimp [D]; positivity
  refine ⟨c / D, div_pos hc hD, ?_⟩
  intro N hN x hheight horder
  have hNr : 0 < (N : ℝ) := by exact_mod_cast (by omega : 0 < N)
  have hxr : 0 < (x.den : ℝ) := by exact_mod_cast x.den_pos
  have hb : (x.den : ℝ)^6 ≤ D * (N : ℝ)^270 := by
    have he : (x.den : ℝ) ≤ (2025 : ℝ) * (4 * (N : ℝ))^45 := by exact_mod_cast hheight
    have hp := pow_le_pow_left₀ (le_of_lt hxr) he 6
    simpa only [mul_pow, ← pow_mul, D, mul_assoc] using hp
  have hsmall : c / (D * (N : ℝ)^270) ≤ c / (x.den : ℝ)^6 :=
    div_le_div_of_nonneg_left hc.le (pow_pos hxr 6) hb
  have he := hsmall.trans (hsep x)
  rw [abs_sub_comm (pencilEnergy θ) (x : ℝ), abs_of_nonneg (sub_nonneg.mpr horder)] at he
  simpa only [div_div] using he

end DegreeSix.Arithmetic
