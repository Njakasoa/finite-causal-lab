import DegreeSix.GeneralTensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

private theorem nat_le_four_pow (n : ℕ) : (n : ℝ) ≤ (4 : ℝ) ^ n := by
  induction n with
  | zero => norm_num
  | succ n ih =>
      have hp : 1 ≤ (4 : ℝ) ^ n := one_le_pow₀ (by norm_num)
      rw [pow_succ]
      push_cast
      nlinarith

/-- A deliberately generous second-order bound for a positive increment of
an ordinary natural power on the unit interval. -/
private theorem power_increment_quadratic (n : ℕ) {x δ : ℝ}
    (hx0 : 0 ≤ x) (hx1 : x ≤ 1)
    (hsum0 : 0 ≤ x + δ) (hsum2 : x + δ ≤ 2) :
    (x + δ) ^ n ≤ x ^ n + (n : ℝ) * x ^ (n - 1) * δ +
      (4 : ℝ) ^ (n + 1) * δ ^ 2 := by
  induction n with
  | zero =>
      simp only [pow_zero, Nat.cast_zero, zero_mul, zero_add]
      nlinarith [sq_nonneg δ]
  | succ n ih =>
      cases n with
      | zero =>
          norm_num
          nlinarith [sq_nonneg δ]
      | succ k =>
          have hxp0 : 0 ≤ x ^ k := pow_nonneg hx0 _
          have hxp1 : x ^ k ≤ 1 := pow_le_one₀ hx0 hx1
          have hC1 : 0 ≤ (4 : ℝ) ^ (k + 2) := by positivity
          have hkC : ((k + 2 : ℕ) : ℝ) ≤ (4 : ℝ) ^ (k + 2) := by
            exact nat_le_four_pow (k + 2)
          have ih' : (x + δ) ^ (k + 1) ≤
              x ^ (k + 1) + ((k + 1 : ℕ) : ℝ) * x ^ k * δ +
                (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            simpa only [show k + 1 - 1 = k by omega,
              show k + 1 + 1 = k + 2 by omega] using ih
          have hmul := mul_le_mul_of_nonneg_right ih' hsum0
          have hδsq : 0 ≤ δ ^ 2 := sq_nonneg δ
          have hrem1 : ((k + 1 : ℕ) : ℝ) * x ^ k * δ ^ 2 ≤
              (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            have hh : ((k + 1 : ℕ) : ℝ) * x ^ k ≤
                (4 : ℝ) ^ (k + 2) := by
              have hknonneg : (0 : ℝ) ≤ (k + 1 : ℕ) := by positivity
              have hkn : ((k + 1 : ℕ) : ℝ) ≤ ((k + 2 : ℕ) : ℝ) := by
                exact_mod_cast Nat.le_succ (k + 1)
              nlinarith [mul_le_mul_of_nonneg_left hxp1 hknonneg, hkC]
            exact mul_le_mul_of_nonneg_right hh hδsq
          have hrem23 : (4 : ℝ) ^ (k + 2) * x * δ ^ 2 +
              (4 : ℝ) ^ (k + 2) * δ ^ 3 ≤
              2 * (4 : ℝ) ^ (k + 2) * δ ^ 2 := by
            have hh := mul_le_mul_of_nonneg_left hsum2
              (mul_nonneg hC1 hδsq)
            nlinarith only [hh]
          change (x + δ) ^ (k + 2) ≤
            x ^ (k + 2) + ((k + 2 : ℕ) : ℝ) * x ^ (k + 1) * δ +
              (4 : ℝ) ^ (k + 3) * δ ^ 2
          calc
            (x + δ) ^ (k + 2) = (x + δ) ^ (k + 1) * (x + δ) := by
              rw [show k + 2 = (k + 1) + 1 by omega, pow_succ]
            _ ≤ (x ^ (k + 1) + ((k + 1 : ℕ) : ℝ) * x ^ k * δ +
                  (4 : ℝ) ^ (k + 2) * δ ^ 2) * (x + δ) := hmul
            _ ≤ x ^ (k + 2) + ((k + 2 : ℕ) : ℝ) * x ^ (k + 1) * δ +
                  (4 : ℝ) ^ (k + 3) * δ ^ 2 := by
              have hxpow : x ^ (k + 2) = x ^ (k + 1) * x := by
                rw [show k + 2 = (k + 1) + 1 by omega, pow_succ]
              have hxpow' : x ^ (k + 1) = x ^ k * x := by rw [pow_succ]
              have hCpow : (4 : ℝ) ^ (k + 3) =
                  (4 : ℝ) ^ (k + 2) * 4 := by
                rw [show k + 3 = (k + 2) + 1 by omega, pow_succ]
              have hcast : ((k + 2 : ℕ) : ℝ) = ((k + 1 : ℕ) : ℝ) + 1 := by
                norm_cast
              rw [hxpow, hxpow', hCpow]
              calc
                (x ^ k * x + ((k + 1 : ℕ) : ℝ) * x ^ k * δ +
                    (4 : ℝ) ^ (k + 2) * δ ^ 2) * (x + δ) =
                    x ^ k * x * x + ((k + 2 : ℕ) : ℝ) * x ^ k * x * δ +
                      ((k + 1 : ℕ) : ℝ) * x ^ k * δ ^ 2 +
                      (4 : ℝ) ^ (k + 2) * x * δ ^ 2 +
                      (4 : ℝ) ^ (k + 2) * δ ^ 3 := by rw [hcast]; ring
                _ ≤ x ^ k * x * x + ((k + 2 : ℕ) : ℝ) * x ^ k * x * δ +
                      (4 : ℝ) ^ (k + 2) * 4 * δ ^ 2 := by
                  nlinarith [hrem1, hrem23, mul_nonneg hC1 hδsq]
                _ = x ^ k * x * x + ((k + 2 : ℕ) : ℝ) * (x ^ k * x) * δ +
                      (4 : ℝ) ^ (k + 2) * 4 * δ ^ 2 := by ring

/-- Uniform second-order control of the true one-mode normalization. The
coordinate may be small; positivity is used only to keep the varied mode
inside the admissible unit domain. -/
theorem variation_root_quadratic {m T : ℕ} (hT : 0 < T)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m)
    {δ : ℝ} (hδpos : 0 < x t i + δ) (hδ1 : δ ≤ 1) :
    variationRoot x t i δ ≤
      1 + (x t i) ^ (T - 1) * δ + (4 : ℝ) ^ (T + 1) * δ ^ 2 := by
  let α : ℝ := (x t i) ^ (T - 1)
  let C : ℝ := (4 : ℝ) ^ (T + 1)
  have hxb := unit_coordinate_bounds hT hx t i
  have hpow := power_increment_quadratic T hxb.1 hxb.2 hδpos.le
    (by linarith : x t i + δ ≤ 2)
  have hmass : variationMass x t i δ ≤
      1 + (T : ℝ) * α * δ + C * δ ^ 2 := by
    dsimp [variationMass, α, C]
    linarith [hpow]
  have hα : 0 ≤ α := pow_nonneg hxb.1 _
  have hα1 : α ≤ 1 := pow_le_one₀ hxb.1 hxb.2
  have hC : 0 ≤ C := by positivity
  let v : ℝ := α * δ + C * δ ^ 2
  have hv : -1 ≤ v := by
    have hd : -1 ≤ δ := by linarith
    have hp := mul_le_mul_of_nonneg_left hd hα
    dsimp [v]
    nlinarith [hp, mul_nonneg hC (sq_nonneg δ)]
  have hTv : 1 + (T : ℝ) * α * δ + C * δ ^ 2 ≤ 1 + (T : ℝ) * v := by
    have hTreal : 1 ≤ (T : ℝ) := by exact_mod_cast hT
    dsimp [v]
    nlinarith [mul_nonneg (sub_nonneg.mpr hTreal) (mul_nonneg hC (sq_nonneg δ))]
  have hber : 1 + (T : ℝ) * v ≤ (1 + v) ^ T :=
    one_add_mul_le_pow (by linarith : -2 ≤ v) T
  have hrootpos := variation_root_pos hT x hx t i hδpos
  have hp : (variationRoot x t i δ) ^ T ≤ (1 + v) ^ T := by
    rw [variation_root_pow hT x hx t i hδpos]
    exact hmass.trans (hTv.trans hber)
  have hle : variationRoot x t i δ ≤ 1 + v :=
    (pow_le_pow_iff_left₀ hrootpos.le (by linarith : 0 ≤ 1 + v)
      (Nat.ne_of_gt hT)).mp hp
  dsimp [v, α, C] at hle
  linarith

/-- A positive tangent residual at an interior test point has a *genuine*
one-mode norm gain. The only size conditions concern the explicit chosen
step; the second-order normalization estimate is proved above, not assumed.
No maximizing or balanced tensor is assumed. -/
theorem positive_tangent_norm_gain {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) (hxi : 0 < x t i)
    (g δ : ℝ) (hg : 0 < g) (hδ0 : 0 < δ) (hδ1 : δ ≤ 1)
    (hgradient : g ≤ modeSlope A x t i -
      evaluate A x * (x t i) ^ (T - 1))
    (hsmall : (x t i) ^ (T - 1) * δ +
      (4 : ℝ) ^ (T + 1) * δ ^ 2 ≤ 1)
    (hcost : evaluate A x * (4 : ℝ) ^ (T + 1) * δ ≤ g / 4) :
    evaluate A x + g * δ / 4 ≤ norm A := by
  let F : ℝ := evaluate A x
  let S : ℝ := modeSlope A x t i
  let α : ℝ := (x t i) ^ (T - 1)
  let C : ℝ := (4 : ℝ) ^ (T + 1)
  let R : ℝ := variationRoot x t i δ
  have hF : 0 ≤ F := by
    dsimp [F, evaluate]
    apply Finset.sum_nonneg
    intro e _
    exact mul_nonneg (hA e) (Finset.prod_nonneg (fun s _ => hx.1 s (e s)))
  have hα : 0 ≤ α := pow_nonneg (hx.1 t i) _
  have hC : 0 ≤ C := by positivity
  have hδ : 0 ≤ δ := hδ0.le
  have hRpos : 0 < R := variation_root_pos hT x hx t i (by linarith)
  have hR : R ≤ 1 + α * δ + C * δ ^ 2 :=
    variation_root_quadratic hT x hx t i (by linarith) hδ1
  have hsmall' : α * δ + C * δ ^ 2 ≤ 1 := hsmall
  have hcost' : F * C * δ ≤ g / 4 := hcost
  have hgrad' : g ≤ S - F * α := hgradient
  have hcostδ : F * C * δ ^ 2 ≤ g * δ / 4 := by
    have hh := mul_le_mul_of_nonneg_right hcost' hδ
    nlinarith only [hh]
  have hterm : (g * δ / 4) * (α * δ + C * δ ^ 2) ≤ g * δ / 4 := by
    simpa only [mul_one] using
      (mul_le_mul_of_nonneg_left hsmall' (show 0 ≤ g * δ / 4 by positivity))
  have hslope : F * α * δ + g * δ ≤ δ * S := by
    nlinarith [mul_le_mul_of_nonneg_left hgrad' hδ]
  have hFplus : 0 ≤ F + g * δ / 4 := by positivity
  have hnum : (F + g * δ / 4) * R ≤ F + δ * S := by
    calc
      (F + g * δ / 4) * R ≤
          (F + g * δ / 4) * (1 + α * δ + C * δ ^ 2) :=
        mul_le_mul_of_nonneg_left hR hFplus
      _ = F + F * α * δ + F * C * δ ^ 2 + g * δ / 4 +
            (g * δ / 4) * (α * δ + C * δ ^ 2) := by ring
      _ ≤ F + F * α * δ + 3 * (g * δ / 4) := by
        linarith only [hterm, hcostδ]
      _ ≤ F + δ * S := by
        nlinarith only [hslope, mul_nonneg hg.le hδ]
  have hunit : normalizedVariation x t i δ ∈ unitDomain m T :=
    normalized_variation_mem hT x hx t i (by linarith)
  have hnorm := evaluate_le_norm hm hT A hunit
  rw [evaluate_normalized_variation, evaluate_additive_variation] at hnorm
  have hgain : F + g * δ / 4 ≤ (F + δ * S) / R :=
    (le_div_iff₀ hRpos).2 hnum
  exact hgain.trans hnorm

/-- The same quantitative gain for a negative tangent residual, using a
decrement of one amplitude. The actual perturbed coordinate stays positive. -/
theorem negative_tangent_norm_gain {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m)
    (g δ : ℝ) (hg : 0 < g) (hδ0 : 0 < δ) (hδx : δ < x t i)
    (hgradient : g ≤ evaluate A x * (x t i) ^ (T - 1) - modeSlope A x t i)
    (hsmall : -(x t i) ^ (T - 1) * δ +
      (4 : ℝ) ^ (T + 1) * δ ^ 2 ≤ 1)
    (hcost : evaluate A x * (4 : ℝ) ^ (T + 1) * δ ≤ g / 4) :
    evaluate A x + g * δ / 4 ≤ norm A := by
  let F : ℝ := evaluate A x
  let S : ℝ := modeSlope A x t i
  let α : ℝ := (x t i) ^ (T - 1)
  let C : ℝ := (4 : ℝ) ^ (T + 1)
  let R : ℝ := variationRoot x t i (-δ)
  have hF : 0 ≤ F := by
    dsimp [F, evaluate]
    apply Finset.sum_nonneg
    intro e _
    exact mul_nonneg (hA e) (Finset.prod_nonneg (fun s _ => hx.1 s (e s)))
  have hδ : 0 ≤ δ := hδ0.le
  have hRpos : 0 < R := variation_root_pos hT x hx t i (by linarith)
  have hR : R ≤ 1 - α * δ + C * δ ^ 2 := by
    have h := variation_root_quadratic hT x hx t i (by linarith : 0 < x t i + -δ)
      (by linarith : -δ ≤ 1)
    dsimp [R, α, C]
    convert h using 1
    ring
  have hsmall' : -α * δ + C * δ ^ 2 ≤ 1 := hsmall
  have hcost' : F * C * δ ≤ g / 4 := hcost
  have hgrad' : g ≤ F * α - S := hgradient
  have hcostδ : F * C * δ ^ 2 ≤ g * δ / 4 := by
    have hh := mul_le_mul_of_nonneg_right hcost' hδ
    nlinarith only [hh]
  have hterm : (g * δ / 4) * (-α * δ + C * δ ^ 2) ≤ g * δ / 4 := by
    simpa only [mul_one] using
      (mul_le_mul_of_nonneg_left hsmall' (show 0 ≤ g * δ / 4 by positivity))
  have hslope : -F * α * δ + g * δ ≤ -δ * S := by
    nlinarith [mul_le_mul_of_nonneg_left hgrad' hδ]
  have hFplus : 0 ≤ F + g * δ / 4 := by positivity
  have hnum : (F + g * δ / 4) * R ≤ F + (-δ) * S := by
    calc
      (F + g * δ / 4) * R ≤
          (F + g * δ / 4) * (1 - α * δ + C * δ ^ 2) :=
        mul_le_mul_of_nonneg_left hR hFplus
      _ = F - F * α * δ + F * C * δ ^ 2 + g * δ / 4 +
            (g * δ / 4) * (-α * δ + C * δ ^ 2) := by ring
      _ ≤ F - F * α * δ + 3 * (g * δ / 4) := by
        linarith only [hterm, hcostδ]
      _ ≤ F + (-δ) * S := by
        nlinarith only [hslope, mul_nonneg hg.le hδ]
  have hunit : normalizedVariation x t i (-δ) ∈ unitDomain m T :=
    normalized_variation_mem hT x hx t i (by linarith)
  have hnorm := evaluate_le_norm hm hT A hunit
  rw [evaluate_normalized_variation, evaluate_additive_variation] at hnorm
  have hgain : F + g * δ / 4 ≤ (F + (-δ) * S) / R :=
    (le_div_iff₀ hRpos).2 hnum
  exact hgain.trans hnorm

/-- A q-independent tangent defect has a quantitative `1/q` consequence.
The step `c/q` is chosen from explicit interior, curvature and mass
inequalities; no bound on a second derivative is assumed. Both signs of
the defect are covered. -/
theorem tangent_norm_gain_inv_q {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m)
    (q : ℕ) (hq : 1 ≤ q) (B g c : ℝ)
    (hB : 0 ≤ B) (hg : 0 < g) (hc : 0 < c)
    (hcx : c < x t i) (hcsmall : c ≤ 1 / 2)
    (hccurv : (4 : ℝ) ^ (T + 1) * c ≤ 1 / 2)
    (hF : evaluate A x ≤ B * (q : ℝ))
    (hcost : B * (4 : ℝ) ^ (T + 1) * c ≤ g / 4)
    (hgradient : g ≤ |modeSlope A x t i -
      evaluate A x * (x t i) ^ (T - 1)|) :
    evaluate A x + g * c / (4 * (q : ℝ)) ≤ norm A := by
  let δ : ℝ := c / (q : ℝ)
  let C : ℝ := (4 : ℝ) ^ (T + 1)
  let α : ℝ := (x t i) ^ (T - 1)
  have hqreal : (1 : ℝ) ≤ q := by exact_mod_cast hq
  have hqpos : (0 : ℝ) < q := by linarith
  have hC : 0 ≤ C := by positivity
  have hα : 0 ≤ α := pow_nonneg (hx.1 t i) _
  have hα1 : α ≤ 1 := pow_le_one₀ (hx.1 t i) (unit_coordinate_bounds hT hx t i).2
  have hδ0 : 0 < δ := div_pos hc hqpos
  have hδle : δ ≤ c := by
    apply (div_le_iff₀ hqpos).2
    nlinarith [mul_nonneg hc.le (sub_nonneg.mpr hqreal)]
  have hδx : δ < x t i := lt_of_le_of_lt hδle hcx
  have hδ1 : δ ≤ 1 := by linarith
  have hδhalf : δ ≤ 1 / 2 := hδle.trans hcsmall
  have hCδ : C * δ ≤ 1 / 2 := by
    have hh := mul_le_mul_of_nonneg_left hδle hC
    dsimp [C] at hh hccurv ⊢
    linarith
  have hαδ : α * δ ≤ δ := by
    nlinarith [mul_le_mul_of_nonneg_right hα1 hδ0.le]
  have hCδsq : C * δ ^ 2 ≤ δ / 2 := by
    nlinarith [mul_le_mul_of_nonneg_right hCδ hδ0.le]
  have hsmallpos : α * δ + C * δ ^ 2 ≤ 1 := by
    linarith [hαδ, hCδsq, hδhalf]
  have hsmallneg : -α * δ + C * δ ^ 2 ≤ 1 := by
    nlinarith [mul_nonneg hα hδ0.le, hCδsq, hδhalf]
  have hqδ : δ * (q : ℝ) = c := by
    dsimp [δ]
    field_simp
  have hcost' : evaluate A x * C * δ ≤ g / 4 := by
    have hh := mul_le_mul_of_nonneg_right hF (mul_nonneg hC hδ0.le)
    have he : B * (q : ℝ) * C * δ = B * C * c := by
      calc
        B * (q : ℝ) * C * δ = B * C * (δ * (q : ℝ)) := by ring
        _ = B * C * c := by rw [hqδ]
    dsimp [C] at he ⊢
    linarith [hh, he]
  have hgain : evaluate A x + g * δ / 4 ≤ norm A := by
    by_cases hsign : 0 ≤ modeSlope A x t i - evaluate A x * α
    · have hgp : g ≤ modeSlope A x t i - evaluate A x * α := by
        rw [abs_of_nonneg hsign] at hgradient
        exact hgradient
      exact positive_tangent_norm_gain hm hT A hA x hx t i
        (lt_trans hc hcx) g δ hg hδ0 hδ1 hgp hsmallpos hcost'
    · have hgn : g ≤ evaluate A x * α - modeSlope A x t i := by
        rw [abs_of_neg (lt_of_not_ge hsign)] at hgradient
        linarith
      exact negative_tangent_norm_gain hm hT A hA x hx t i
        g δ hg hδ0 hδx hgn hsmallneg hcost'
  convert hgain using 1
  · dsimp [δ]
    field_simp
    ring

end DegreeSix.GeneralTensor
