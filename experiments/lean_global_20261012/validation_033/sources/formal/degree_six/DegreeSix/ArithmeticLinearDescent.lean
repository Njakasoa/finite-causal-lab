import DegreeSix.ArithmeticFieldObstruction
import Mathlib.LinearAlgebra.Basis.VectorSpace

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Arithmetic

/-- A compatible finite linear system over a field remains compatible over
    that field when a solution is first found in any extension. The matrix
    may be singular and need not be square. -/
theorem linear_system_descends {K L : Type*} [Field K] [Field L] [Algebra K L]
    {m n : Type*} [Fintype n] (A : Matrix m n K) (b : m → K)
    (h : ∃ x : n → L,
      Matrix.mulVec (A.map (algebraMap K L)) x = (fun i => algebraMap K L (b i))) :
    ∃ y : n → K, Matrix.mulVec A y = b := by
  classical
  let ι : K →ₗ[K] L := Algebra.linearMap K L
  have hι : LinearMap.ker ι = ⊥ :=
    LinearMap.ker_eq_bot.mpr (FaithfulSMul.algebraMap_injective K L)
  obtain ⟨p, hp⟩ := ι.exists_leftInverse_of_injective hι
  obtain ⟨x, hx⟩ := h
  let y : n → K := fun j => p (x j)
  refine ⟨y, funext fun i => ?_⟩
  have hfix (a : K) : p (algebraMap K L a) = a := by
    have ha := LinearMap.congr_fun hp a
    simpa [ι] using ha
  have hi := congrFun hx i
  calc
    (Matrix.mulVec A y) i = ∑ j, A i j * p (x j) := by simp [Matrix.mulVec, dotProduct, y]
    _ = ∑ j, p ((algebraMap K L (A i j)) * x j) := by
      apply Finset.sum_congr rfl
      intro j _
      rw [← Algebra.smul_def, map_smul]
      simp
    _ = p (∑ j, (algebraMap K L (A i j)) * x j) := by rw [map_sum]
    _ = p (algebraMap K L (b i)) := by simpa [Matrix.mulVec, dotProduct] using congrArg p hi
    _ = b i := hfix (b i)

end DegreeSix.Arithmetic
