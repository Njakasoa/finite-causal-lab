import DegreeSix.Witnesses
import Mathlib.Basic.Real.Basic
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.LinearAlgebra.Matrix.Notation
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.FieldSimp

/-! Exact connection to the four-dimensional pencil printed in the manuscript.
All identities hold for every real parameter. The inverse identity explicitly
requires a nonzero denominator; Algebra.lean discharges it at every root of f. -/

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix
open Polynomial Matrix

def pencil (t : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![527/72, 121/360, -47/108, 17/12+2*t/3;
     121/360, 6719/1800, 263/540-2*t/3, 97/900;
     -47/108, 263/540-2*t/3, 503/162, -71/270;
     17/12+2*t/3, 97/900, -71/270, 1511/450]

def chargeVector : Fin 4 → ℝ := ![10/3, 26/15, 10/9, 26/15]

/-- Numerators multiplied by the common factor 4100625, also used in denPoly. -/
def clearedNumeratorVector (t : ℝ) : Fin 4 → ℝ :=
  ![402120990 - 29408130*t - 19612800*t^2 + 2106000*t^3,
    379820820 + 58843650*t - 17532000*t^2 - 1350000*t^3,
    398277783 + 53952435*t - 13254300*t^2 - 2106000*t^3,
    381859920 - 76322925*t - 21127500*t^2 + 4050000*t^3]

theorem pencil_det (t : ℝ) : (pencil t).det = denPoly.aeval t / 4100625 := by
  norm_num [pencil, Matrix.det_succ_row_zero, Fin.sum_univ_succ, Matrix.submatrix, Fin.succAbove,
    denPoly, map_ofNat]
  ring

theorem pencil_numerator_equation (t : ℝ) :
    pencil t *ᵥ clearedNumeratorVector t = denPoly.aeval t • chargeVector := by
  ext i
  fin_cases i <;>
    norm_num [pencil, clearedNumeratorVector, chargeVector, Matrix.mulVec, dotProduct,
      Fin.sum_univ_succ, denPoly, map_ofNat] <;> ring

theorem numerator_energy_equation (t : ℝ) :
    dotProduct chargeVector (clearedNumeratorVector t) = numPoly.aeval t := by
  norm_num [chargeVector, clearedNumeratorVector, dotProduct, Fin.sum_univ_succ,
    numPoly, map_ofNat]
  ring

theorem pencil_solution (t : ℝ) (hD : denPoly.aeval t ≠ 0) :
    pencil t *ᵥ ((denPoly.aeval t)⁻¹ • clearedNumeratorVector t) = chargeVector := by
  rw [Matrix.mulVec_smul, pencil_numerator_equation, smul_smul, inv_mul_cancel₀ hD, one_smul]

def pencilEnergy (t : ℝ) : ℝ := dotProduct chargeVector ((pencil t)⁻¹ *ᵥ chargeVector)

theorem pencil_energy_eq (t : ℝ) (hD : denPoly.aeval t ≠ 0) :
    pencilEnergy t = numPoly.aeval t / denPoly.aeval t := by
  have hdet : IsUnit (pencil t).det := by
    apply isUnit_iff_ne_zero.mpr
    rw [pencil_det]
    exact div_ne_zero hD (by norm_num)
  obtain ⟨inst⟩ := ((pencil t).isUnit_iff_isUnit_det.mpr hdet).nonempty_invertible
  let _ : Invertible (pencil t) := inst
  have hi := Matrix.inv_mulVec_eq_vec (pencil_solution t hD).symm
  unfold pencilEnergy
  rw [hi, dotProduct_smul, numerator_energy_equation]
  simp [smul_eq_mul, div_eq_mul_inv, mul_comm]

end DegreeSix
