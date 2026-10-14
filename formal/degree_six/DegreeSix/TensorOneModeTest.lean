import DegreeSix.TensorReferenceCoordinates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def vectorCubeMass (v : Labels → ℝ) : ℝ := ∑ i, (v i)^3

def vectorCubeNormalizer (v : Labels → ℝ) : ℝ := (1/vectorCubeMass v)^((3 : ℝ)⁻¹)

def oneModeProfile (r : Fin 3) (v : Labels → ℝ) : Potential :=
  fun s i => if s=r then vectorCubeNormalizer v*v i else cubeNormalizer 1

theorem vector_cube_mass_positive (v : Labels → ℝ) (hv : ∀ i, 0 < v i) :
    0 < vectorCubeMass v :=
  Finset.sum_pos (fun i _ => pow_pos (hv i) _) Finset.univ_nonempty

theorem vector_cube_normalizer_positive (v : Labels → ℝ) (hv : ∀ i, 0 < v i) :
    0 < vectorCubeNormalizer v :=
  Real.rpow_pos_of_pos (one_div_pos.mpr (vector_cube_mass_positive v hv)) _

theorem vector_cube_normalizer_cube (v : Labels → ℝ) (hv : ∀ i, 0 < v i) :
    (vectorCubeNormalizer v)^3=1/vectorCubeMass v :=
  Real.rpow_inv_natCast_pow (le_of_lt (one_div_pos.mpr (vector_cube_mass_positive v hv)))
    (by decide : (3 : ℕ) ≠ 0)

theorem uniform_cube_normalizer_cube : (cubeNormalizer 1)^3=1/16 := by
  simpa only [scalarDenominator,one_pow,mul_one,show (6 : ℝ)+10=16 by norm_num] using
    cube_normalizer_cube (by norm_num : (0 : ℝ) ≤ 1)

theorem one_mode_profile_mem (r : Fin 3) (v : Labels → ℝ) (hv : ∀ i, 0 < v i) :
    oneModeProfile r v ∈ unitDomain := by
  constructor
  · intro s i
    unfold oneModeProfile
    split
    · exact (mul_pos (vector_cube_normalizer_positive v hv) (hv i)).le
    · exact cube_normalizer_nonnegative (by norm_num)
  · intro s
    by_cases hs : s=r
    · simp only [oneModeProfile,hs,ite_true,mul_pow,← Finset.mul_sum,
        vector_cube_normalizer_cube v hv]
      exact one_div_mul_cancel (ne_of_gt (vector_cube_mass_positive v hv))
    · simp only [oneModeProfile,hs,ite_false,uniform_cube_normalizer_cube,
        Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
      norm_num

theorem one_mode_cell_product (r : Fin 3) (v : Labels → ℝ) (e : Cell) :
    oneModeProfile r v 0 e.1*oneModeProfile r v 1 e.2.1*oneModeProfile r v 2 e.2.2=
      (cubeNormalizer 1)^2*vectorCubeNormalizer v*v (coordinate e r) := by
  fin_cases r <;> simp [oneModeProfile,coordinate] <;> ring

/-- Exact evaluation with two uniform independent vectors and one arbitrary
    normalized positive vector. All three possible varying modes are covered. -/
theorem evaluate_one_mode (A : RealTensor) (r : Fin 3) (v : Labels → ℝ) :
    evaluate A (oneModeProfile r v)=
      (cubeNormalizer 1)^2*vectorCubeNormalizer v*(∑ i, margin A r i*v i) := by
  rw [margin_test]
  unfold evaluate
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  rw [one_mode_cell_product]
  ring

theorem evaluate_one_mode_cube (A : RealTensor) (r : Fin 3) (v : Labels → ℝ)
    (hv : ∀ i, 0 < v i) :
    (evaluate A (oneModeProfile r v))^3=(∑ i, margin A r i*v i)^3/(256*vectorCubeMass v) := by
  rw [evaluate_one_mode,mul_pow,mul_pow,vector_cube_normalizer_cube v hv]
  have hc : ((cubeNormalizer 1)^2)^3=(1/16 : ℝ)^2 := by
    calc
      _ = ((cubeNormalizer 1)^3)^2 := by ring
      _ = _ := by rw [uniform_cube_normalizer_cube]
  rw [hc]
  ring

end DegreeSix.Tensor
