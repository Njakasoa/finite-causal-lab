import DegreeSix.TensorOneModeTest

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def normalizeProfile (p : Potential) : Potential :=
  fun r i => vectorCubeNormalizer (p r)*p r i

def profileCubeProduct (p : Potential) : ℝ :=
  vectorCubeMass (p 0)*vectorCubeMass (p 1)*vectorCubeMass (p 2)

theorem vector_cube_mass_nonnegative (v : Labels → ℝ) (hv : ∀ i, 0 ≤ v i) :
    0 ≤ vectorCubeMass v := Finset.sum_nonneg (fun i _ => pow_nonneg (hv i) _)

theorem vector_cube_zero_coordinates (v : Labels → ℝ) (hv : ∀ i, 0 ≤ v i)
    (hm : vectorCubeMass v=0) : ∀ i, v i=0 := by
  intro i
  have hi : (v i)^3 ≤ vectorCubeMass v :=
    Finset.single_le_sum (s := Finset.univ) (f := fun j : Labels => (v j)^3)
      (fun j _ => pow_nonneg (hv j) _) (Finset.mem_univ i)
  have hz : (v i)^3=0 := le_antisymm (hi.trans_eq hm) (pow_nonneg (hv i) _)
  exact (pow_eq_zero_iff (by decide : (3 : ℕ) ≠ 0)).mp hz

theorem vector_normalizer_positive_of_mass (v : Labels → ℝ) (hm : 0 < vectorCubeMass v) :
    0 < vectorCubeNormalizer v :=
  Real.rpow_pos_of_pos (one_div_pos.mpr hm) _

theorem vector_normalizer_cube_of_mass (v : Labels → ℝ) (hm : 0 < vectorCubeMass v) :
    (vectorCubeNormalizer v)^3=1/vectorCubeMass v :=
  Real.rpow_inv_natCast_pow (one_div_pos.mpr hm).le (by decide : (3 : ℕ) ≠ 0)

/-- Each mode is normalized separately; zero coordinates are allowed when
    its cube mass is positive. -/
theorem normalize_profile_mem (p : Potential) (hp : ∀ r i, 0 ≤ p r i)
    (hm : ∀ r, 0 < vectorCubeMass (p r)) : normalizeProfile p ∈ unitDomain := by
  refine ⟨fun r i => mul_nonneg (vector_normalizer_positive_of_mass _ (hm r)).le (hp r i),?_⟩
  intro r
  simp only [normalizeProfile,mul_pow,← Finset.mul_sum,vector_normalizer_cube_of_mass _ (hm r)]
  exact one_div_mul_cancel (ne_of_gt (hm r))

theorem evaluate_profile_scale (A : RealTensor) (p : Potential) (c : Fin 3 → ℝ) :
    evaluate A (fun r i => c r*p r i)=(c 0*c 1*c 2)*evaluate A p := by
  unfold evaluate
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro e _
  ring

theorem evaluate_normalize_profile (A : RealTensor) (p : Potential) :
    evaluate A (normalizeProfile p)=
      (vectorCubeNormalizer (p 0)*vectorCubeNormalizer (p 1)*vectorCubeNormalizer (p 2))*evaluate A p :=
  evaluate_profile_scale A p _

theorem evaluate_zero_mode (A : RealTensor) (p : Potential) (r : Fin 3)
    (hr : ∀ i, p r i=0) : evaluate A p=0 := by
  have hz (e : Cell) : p 0 e.1*p 1 e.2.1*p 2 e.2.2=0 := by
    fin_cases r <;> simp_all
  simp only [evaluate,hz,mul_zero,Finset.sum_const_zero]

theorem evaluate_nonnegative (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (p : Potential) (hp : ∀ r i, 0 ≤ p r i) : 0 ≤ evaluate A p :=
  Finset.sum_nonneg (fun e _ => mul_nonneg (hA e)
    (mul_nonneg (mul_nonneg (hp 0 _) (hp 1 _)) (hp 2 _)))

theorem profile_cube_product_nonnegative (p : Potential) (hp : ∀ r i, 0 ≤ p r i) :
    0 ≤ profileCubeProduct p :=
  mul_nonneg (mul_nonneg (vector_cube_mass_nonnegative _ (hp 0))
    (vector_cube_mass_nonnegative _ (hp 1))) (vector_cube_mass_nonnegative _ (hp 2))

/-- The actual multilinear norm bounds arbitrary nonnegative profiles.
    This includes every zero-mode boundary case, with three independent
    normalization factors rather than a diagonal symmetric restriction. -/
theorem evaluate_cube_le_norm_product (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (p : Potential) (hp : ∀ r i, 0 ≤ p r i) :
    (evaluate A p)^3 ≤ (norm A)^3*profileCubeProduct p := by
  by_cases hz : ∃ r, vectorCubeMass (p r)=0
  · obtain ⟨r,hr⟩ := hz
    rw [evaluate_zero_mode A p r (vector_cube_zero_coordinates _ (hp r) hr),zero_pow (by decide : (3 : ℕ) ≠ 0)]
    exact mul_nonneg (pow_nonneg (norm_nonnegative hA) _) (profile_cube_product_nonnegative p hp)
  · have hm (r : Fin 3) : 0 < vectorCubeMass (p r) := by
      have hn := vector_cube_mass_nonnegative (p r) (hp r)
      have he : vectorCubeMass (p r) ≠ 0 := fun h => hz ⟨r,h⟩
      exact lt_of_le_of_ne hn he.symm
    have htest := evaluate_le_norm A (normalize_profile_mem p hp hm)
    have hc := pow_le_pow_left₀ (evaluate_nonnegative A hA _
      (normalize_profile_mem p hp hm).1) htest 3
    rw [evaluate_normalize_profile,mul_pow] at hc
    have hprod := mul_le_mul_of_nonneg_right hc (profile_cube_product_nonnegative p hp)
    have he : (vectorCubeNormalizer (p 0)*vectorCubeNormalizer (p 1)*vectorCubeNormalizer (p 2))^3*
        (evaluate A p)^3*profileCubeProduct p=(evaluate A p)^3 := by
      simp only [mul_pow,vector_normalizer_cube_of_mass _ (hm _),profileCubeProduct]
      field_simp [ne_of_gt (hm 0),ne_of_gt (hm 1),ne_of_gt (hm 2)]
    rwa [he] at hprod

theorem profile_cube_product_le_mode (p : Potential) (hp : ∀ r i, 0 ≤ p r i)
    (hm : ∀ r, vectorCubeMass (p r) ≤ 1) (r : Fin 3) :
    profileCubeProduct p ≤ vectorCubeMass (p r) := by
  have h0 := vector_cube_mass_nonnegative _ (hp 0)
  have h1 := vector_cube_mass_nonnegative _ (hp 1)
  have h2 := vector_cube_mass_nonnegative _ (hp 2)
  have h01 : vectorCubeMass (p 0)*vectorCubeMass (p 1) ≤ vectorCubeMass (p 0) :=
    mul_le_of_le_one_right h0 (hm 1)
  have h12 : vectorCubeMass (p 1)*vectorCubeMass (p 2) ≤ vectorCubeMass (p 1) :=
    mul_le_of_le_one_right h1 (hm 2)
  have h02 : vectorCubeMass (p 0)*vectorCubeMass (p 2) ≤ vectorCubeMass (p 2) :=
    mul_le_of_le_one_left h2 (hm 0)
  fin_cases r
  · unfold profileCubeProduct
    exact (mul_le_of_le_one_right (mul_nonneg h0 h1) (hm 2)).trans h01
  · unfold profileCubeProduct
    calc
      _ = vectorCubeMass (p 1)*(vectorCubeMass (p 0)*vectorCubeMass (p 2)) := by ring
      _ ≤ vectorCubeMass (p 1)*vectorCubeMass (p 2) := mul_le_mul_of_nonneg_left h02 h1
      _ ≤ vectorCubeMass (p 1) := h12
  · unfold profileCubeProduct
    exact (mul_le_mul_of_nonneg_right h01 h2).trans h02

end DegreeSix.Tensor
