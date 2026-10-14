import DegreeSix.GeneralTensorEventualBalance

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- One fixed format-dependent proportional step works for every defect
whose initial magnitude is at most `G`. -/
theorem exists_proportional_tangent_step (T : ℕ)
    {η G : ℝ} (hη : 0 < η) (hG : 0 ≤ G) :
    ∃ κ : ℝ, 0 < κ ∧
      κ * (G + 1) < η ∧
      κ * (G + 1) ≤ 1 / 2 ∧
      (4 : ℝ) ^ (T + 1) * κ * (G + 1) ≤ 1 / 2 ∧
      2 * (4 : ℝ) ^ (T + 1) * κ ≤ 1 / 4 := by
  let K : ℝ := (4 : ℝ) ^ (T + 1)
  let E : ℝ := min η (min (1 / 2) (1 / (2 * K)))
  have hK : 0 < K := by dsimp [K]; positivity
  have hE : 0 < E := by dsimp [E]; positivity
  have hGp : 0 < G + 1 := by linarith
  obtain ⟨κ,hκ,hκE,_,_,hκcost⟩ :=
    exists_uniform_tangent_step T (div_pos hE hGp) (by norm_num : (0 : ℝ) < 1)
  have hκG : κ * (G + 1) < E := (lt_div_iff₀ hGp).mp hκE
  have hEη : E ≤ η := min_le_left _ _
  have hEhalf : E ≤ 1 / 2 := (min_le_right _ _).trans (min_le_left _ _)
  have hEK : E ≤ 1 / (2 * K) :=
    (min_le_right _ _).trans (min_le_right _ _)
  refine ⟨κ,hκ,lt_of_lt_of_le hκG hEη,
    le_trans hκG.le (hEhalf),?_,hκcost⟩
  have hprod := mul_le_mul_of_nonneg_left (le_trans hκG.le hEK) hK.le
  have hcancel : K * (1 / (2 * K)) = 1 / 2 := by field_simp
  dsimp [K] at hprod ⊢
  nlinarith only [hprod, hcancel]

/-- A tangent defect of bounded initial size, at a uniformly interior
coordinate, is `O(1/q)` whenever the true norm gap is `O(1/q^3)`.
The step in `tangent_norm_gain_inv_q` is proportional to the actual defect;
there is no stationarity premise. -/
theorem tangent_residual_bound_from_inverse_cube {m T q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m)
    (η G C κ : ℝ) (hη : 0 < η) (hG : 0 ≤ G) (hC : 0 ≤ C)
    (hxi : η ≤ x t i)
    (hκ : 0 < κ)
    (hκx : κ * (G + 1) < η)
    (hκsmall : κ * (G + 1) ≤ 1 / 2)
    (hκcurv : (4 : ℝ) ^ (T + 1) * κ * (G + 1) ≤ 1 / 2)
    (hκcost : 2 * (4 : ℝ) ^ (T + 1) * κ ≤ 1 / 4)
    (hF : evaluate A x ≤ 2 * (q : ℝ))
    (hgrad : |modeSlope A x t i -
      evaluate A x * (x t i) ^ (T - 1)| ≤ G)
    (hgap : norm A - evaluate A x ≤ C / (q : ℝ) ^ 3) :
    |(q : ℝ) * (modeSlope A x t i -
      evaluate A x * (x t i) ^ (T - 1))| ≤ 1 + 4 * C / κ := by
  let d : ℝ := modeSlope A x t i - evaluate A x * (x t i) ^ (T - 1)
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hg0 : 0 ≤ |d| := abs_nonneg _
  have hgle : |d| ≤ G + 1 := by change |d| ≤ G at hgrad; linarith
  by_cases hzero : d = 0
  · simp [d, hzero]
    positivity
  have hg : 0 < |d| := abs_pos.mpr hzero
  have hc : 0 < κ * |d| := mul_pos hκ hg
  have hcx : κ * |d| < x t i := by
    have h := mul_le_mul_of_nonneg_left hgle hκ.le
    linarith
  have hcsmall : κ * |d| ≤ 1 / 2 := by
    have h := mul_le_mul_of_nonneg_left hgle hκ.le
    linarith
  have hccurv : (4 : ℝ) ^ (T + 1) * (κ * |d|) ≤ 1 / 2 := by
    have hK : 0 ≤ (4 : ℝ) ^ (T + 1) * κ := by positivity
    have h := mul_le_mul_of_nonneg_left hgle hK
    nlinarith only [h, hκcurv]
  have hcost : 2 * (4 : ℝ) ^ (T + 1) * (κ * |d|) ≤ |d| / 4 := by
    have h := mul_le_mul_of_nonneg_right hκcost hg0
    nlinarith only [h]
  have hgain := tangent_norm_gain_inv_q hm hT A hA x hx t i q hq
    2 |d| (κ * |d|) hg hc hcx hcsmall hccurv hF hcost
    (by simpa only [d] using le_refl |d|)
  have hle : |d| * (κ * |d|) / (4 * (q : ℝ)) ≤ C / (q : ℝ) ^ 3 := by
    linarith
  have hq3 : 0 < (q : ℝ) ^ 3 := pow_pos hq0 _
  have hq4 : 0 < 4 * (q : ℝ) := by positivity
  have hsq : κ * ((q : ℝ) * |d|) ^ 2 ≤ 4 * C := by
    calc
      κ * ((q : ℝ) * |d|) ^ 2 =
          (|d| * (κ * |d|) / (4 * (q : ℝ))) *
            (4 * (q : ℝ) ^ 3) := by field_simp
      _ ≤ (C / (q : ℝ) ^ 3) * (4 * (q : ℝ) ^ 3) :=
        mul_le_mul_of_nonneg_right hle (by positivity)
      _ = 4 * C := by field_simp
  have hlin : (q : ℝ) * |d| ≤ 1 + 4 * C / κ := by
    have hbasic : (q : ℝ) * |d| ≤ 1 + ((q : ℝ) * |d|) ^ 2 := by
      nlinarith [sq_nonneg ((q : ℝ) * |d| - 1 / 2)]
    have hh := mul_le_mul_of_nonneg_left hbasic hκ.le
    have hfinal : ((q : ℝ) * |d|) * κ ≤ κ + 4 * C := by
      nlinarith only [hh, hsq]
    have hdiv := (le_div_iff₀ hκ).2 hfinal
    convert hdiv using 1 <;> field_simp <;> ring
  simpa only [abs_mul, abs_of_pos hq0, d] using hlin

end DegreeSix.GeneralTensor
