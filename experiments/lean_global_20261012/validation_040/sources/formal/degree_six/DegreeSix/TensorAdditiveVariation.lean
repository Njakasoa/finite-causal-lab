import DegreeSix.TensorProfileNormalization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter

def otherModeProduct (p : Potential) (r : Fin 3) (e : Cell) : ℝ :=
  ![p 1 e.2.1*p 2 e.2.2,p 0 e.1*p 2 e.2.2,p 0 e.1*p 1 e.2.1] r

def modeSlope (A : RealTensor) (p : Potential) (r : Fin 3) (i : Labels) : ℝ :=
  ∑ e, if coordinate e r=i then A e*otherModeProduct p r e else 0

def additiveVariation (p : Potential) (r : Fin 3) (i : Labels) (t : ℝ) : Potential :=
  fun s j => p s j+if s=r ∧ j=i then t else 0

theorem other_mode_product_identity (p : Potential) (r : Fin 3) (e : Cell) :
    p r (coordinate e r)*otherModeProduct p r e=p 0 e.1*p 1 e.2.1*p 2 e.2.2 := by
  fin_cases r <;> simp [otherModeProduct,coordinate] <;> ring

theorem additive_variation_cell (p : Potential) (r : Fin 3) (i : Labels) (t : ℝ) (e : Cell) :
    additiveVariation p r i t 0 e.1*additiveVariation p r i t 1 e.2.1*
      additiveVariation p r i t 2 e.2.2=
    p 0 e.1*p 1 e.2.1*p 2 e.2.2+
      if coordinate e r=i then t*otherModeProduct p r e else 0 := by
  fin_cases r <;> simp [additiveVariation,coordinate,otherModeProduct] <;>
    split <;> simp_all <;> ring

theorem evaluate_additive_variation (A : RealTensor) (p : Potential)
    (r : Fin 3) (i : Labels) (t : ℝ) :
    evaluate A (additiveVariation p r i t)=evaluate A p+t*modeSlope A p r i := by
  unfold evaluate modeSlope
  rw [Finset.mul_sum,← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro e _
  rw [additive_variation_cell]
  by_cases h : coordinate e r=i
  · simp only [h,ite_true]
    ring
  · simp only [h,ite_false,mul_zero,add_zero]

theorem additive_variation_nonnegative (p : Potential) (hp : p∈unitDomain)
    (r : Fin 3) (i : Labels) (t : ℝ) (ht : 0 ≤ t) :
    ∀ s j, 0 ≤ additiveVariation p r i t s j := by
  intro s j
  unfold additiveVariation
  split
  · exact add_nonneg (hp.1 s j) ht
  · simpa only [add_zero] using hp.1 s j

theorem additive_variation_cube_mass (p : Potential) (hp : p∈unitDomain)
    (r : Fin 3) (i : Labels) (t : ℝ) (s : Fin 3) :
    vectorCubeMass (additiveVariation p r i t s)=
      if s=r then 1+3*(p r i)^2*t+3*p r i*t^2+t^3 else 1 := by
  by_cases hs : s=r
  · subst s
    have he (j : Labels) : (additiveVariation p r i t r j)^3=
        (p r j)^3+if j=i then 3*(p r i)^2*t+3*p r i*t^2+t^3 else 0 := by
      by_cases hj : j=i
      · subst j; simp only [additiveVariation,and_self,ite_true]; ring
      · simp only [additiveVariation,hj,and_false,ite_false,add_zero]
    simp only [vectorCubeMass,he,Finset.sum_add_distrib,Finset.sum_ite_eq',Finset.mem_univ,
      ite_true,hp.2]
    ring
  · simp only [vectorCubeMass,additiveVariation,hs,false_and,ite_false,add_zero]
    exact hp.2 s

theorem additive_variation_cube_product (p : Potential) (hp : p∈unitDomain)
    (r : Fin 3) (i : Labels) (t : ℝ) :
    profileCubeProduct (additiveVariation p r i t)=1+3*(p r i)^2*t+3*p r i*t^2+t^3 := by
  fin_cases r <;> simp [profileCubeProduct,additive_variation_cube_mass p hp]

/-- The one-sided polynomial variation also applies when x=0. Its
    conclusion is derived by a right limit, without assuming interiority. -/
theorem cubic_maximum_first_variation (v w x : ℝ) (hv : 0 < v)
    (h : ∀ t : ℝ, 0 ≤ t → (v+t*w)^3 ≤ v^3*(1+3*x^2*t+3*x*t^2+t^3)) :
    w ≤ v*x^2 := by
  let P : ℝ → ℝ := fun t => 3*v^2*(v*x^2-w)+t*(3*v^3*x-3*v*w^2)+t^2*(v^3-w^3)
  have hP : ∀ t : ℝ, 0 < t → 0 ≤ P t := by
    intro t ht
    have hh := h t ht.le
    have he : v^3*(1+3*x^2*t+3*x*t^2+t^3)-(v+t*w)^3=t*P t := by dsimp [P]; ring
    have hm : 0 ≤ t*P t := by rw [← he]; linarith only [hh]
    exact nonneg_of_mul_nonneg_right hm ht
  have hlim : Tendsto P (𝓝[>] (0 : ℝ)) (𝓝 (3*v^2*(v*x^2-w))) := by
    have hc : Continuous P := by dsimp [P]; fun_prop
    simpa only [P,zero_mul,zero_pow (by decide : (2 : ℕ) ≠ 0),add_zero] using
      (hc.tendsto 0).mono_left nhdsWithin_le_nhds
  have hn : 0 ≤ 3*v^2*(v*x^2-w) := ge_of_tendsto hlim
    (eventually_mem_nhdsWithin.mono (fun t ht => hP t ht))
  have hs : 0 < 3*v^2 := by positivity
  exact sub_nonneg.mp (nonneg_of_mul_nonneg_right hn hs)

theorem maximizer_mode_slope_le (A : RealTensor) (hA : ∀ e, 0 ≤ A e)
    (p : Potential) (hp : p∈unitDomain) (he : evaluate A p=norm A)
    (hn : 0 < norm A) (r : Fin 3) (i : Labels) :
    modeSlope A p r i ≤ norm A*(p r i)^2 := by
  apply cubic_maximum_first_variation (norm A) (modeSlope A p r i) (p r i) hn
  intro t ht
  have h := evaluate_cube_le_norm_product A hA (additiveVariation p r i t)
    (additive_variation_nonnegative p hp r i t ht)
  rwa [evaluate_additive_variation,he,additive_variation_cube_product p hp] at h

end DegreeSix.Tensor
