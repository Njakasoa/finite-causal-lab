import DegreeSix.GeneralTensorNorm
import DegreeSix.GeneralCPLayers
import Mathlib.Analysis.MeanInequalities

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Incidence marginal of a real tensor at mode `t` and state `i`. -/
def margin {m T : ℕ} (A : RealTensor m T) (t : Fin T) (i : Fin m) : ℝ :=
  ∑ e, if e t = i then A e else 0

def weightedTensor {m T : ℕ} (A : RealTensor m T)
    (v : Potential m T) : RealTensor m T :=
  fun e => A e * ∏ t, v t (e t)

def dividePotential {m T : ℕ} (x v : Potential m T) : Potential m T :=
  fun t i => x t i / v t i

theorem weighted_tensor_nonnegative {m T : ℕ} {A : RealTensor m T}
    (hA : ∀ e, 0 ≤ A e) {v : Potential m T}
    (hv : ∀ t i, 0 ≤ v t i) :
    ∀ e, 0 ≤ weightedTensor A v e := by
  intro e
  exact mul_nonneg (hA e) (Finset.prod_nonneg (fun t _ => hv t (e t)))

theorem weighted_evaluate {m T : ℕ} (A : RealTensor m T)
    (v x : Potential m T) (hv : ∀ t i, 0 < v t i) :
    evaluate (weightedTensor A v) (dividePotential x v) = evaluate A x := by
  unfold evaluate weightedTensor dividePotential
  apply Finset.sum_congr rfl
  intro e _
  have hp : (∏ t : Fin T, v t (e t)) *
      (∏ t : Fin T, x t (e t) / v t (e t)) =
      (∏ t : Fin T, x t (e t)) := by
    rw [← Finset.prod_mul_distrib]
    apply Finset.prod_congr rfl
    intro t _
    exact mul_div_cancel₀ _ (ne_of_gt (hv t (e t)))
  rw [mul_assoc, hp]

/-- The `T`-variable AM–GM inequality in the precise GH normalization. -/
theorem product_le_average_powers {T : ℕ} (hT : 0 < T)
    (w : Fin T → ℝ) (hw : ∀ t, 0 ≤ w t) :
    (T : ℝ) * (∏ t, w t) ≤ ∑ t, (w t) ^ T := by
  have hTreal : 0 < (T : ℝ) := by exact_mod_cast hT
  have hTne : (T : ℝ) ≠ 0 := ne_of_gt hTreal
  have hweight : (∑ _t : Fin T, (T : ℝ)⁻¹) = 1 := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    exact mul_inv_cancel₀ hTne
  have h := Real.geom_mean_le_arith_mean_weighted (Finset.univ : Finset (Fin T))
    (fun _ => (T : ℝ)⁻¹) (fun t => (w t) ^ T)
    (fun _ _ => inv_nonneg.mpr hTreal.le) (by simpa using hweight)
    (fun t _ => pow_nonneg (hw t) T)
  have hleft : (∏ t : Fin T, ((w t) ^ T) ^ ((T : ℝ)⁻¹)) = ∏ t, w t := by
    apply Finset.prod_congr rfl
    intro t _
    exact root_power hT (hw t)
  rw [hleft, ← Finset.mul_sum] at h
  have hm := mul_le_mul_of_nonneg_left h hTreal.le
  simpa only [← mul_assoc, mul_inv_cancel₀ hTne, one_mul] using hm

/-- Expanding all coordinate margins counts each cell once in each mode. -/
theorem margin_power_test {m T : ℕ} (C : RealTensor m T)
    (w : Potential m T) :
    (∑ t, ∑ i, margin C t i * (w t i) ^ T) =
      ∑ e, C e * (∑ t, (w t (e t)) ^ T) := by
  simp only [margin, Finset.sum_mul]
  calc
    (∑ t, ∑ i, ∑ e, (if e t = i then C e else 0) * (w t i) ^ T) =
        ∑ t, ∑ e, ∑ i, (if e t = i then C e else 0) * (w t i) ^ T := by
          apply Finset.sum_congr rfl
          intro t _
          rw [Finset.sum_comm]
    _ = ∑ e, ∑ t, ∑ i, (if e t = i then C e else 0) * (w t i) ^ T := by
          rw [Finset.sum_comm]
    _ = ∑ e, C e * (∑ t, (w t (e t)) ^ T) := by
          apply Finset.sum_congr rfl
          intro e _
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro t _
          simp

/-- A positive vector with bounded weighted margins certifies the actual
multilinear supremum against all independent boundary competitors. -/
theorem weighted_norm_le {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (v : Potential m T) (hv : ∀ t i, 0 < v t i) (R : ℝ)
    (hR : ∀ t i,
      margin (weightedTensor A v) t i ≤ R * (v t i) ^ T) :
    norm A ≤ R := by
  obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT A
  let C := weightedTensor A v
  let w := dividePotential x v
  have hC : ∀ e, 0 ≤ C e := weighted_tensor_nonnegative hA (fun t i => (hv t i).le)
  have hw : ∀ t i, 0 ≤ w t i := fun t i => div_nonneg (hx.1 t i) (hv t i).le
  have h1 : (T : ℝ) * evaluate C w ≤
      ∑ e, C e * (∑ t, (w t (e t)) ^ T) := by
    unfold evaluate
    rw [Finset.mul_sum]
    apply Finset.sum_le_sum
    intro e _
    have h := product_le_average_powers hT (fun t => w t (e t)) (fun t => hw t (e t))
    have hh := mul_le_mul_of_nonneg_left h (hC e)
    simpa only [mul_left_comm, mul_assoc] using hh
  rw [← margin_power_test] at h1
  have h2 : (∑ t, ∑ i, margin C t i * (w t i) ^ T) ≤ (T : ℝ) * R := by
    calc
      _ ≤ ∑ t, ∑ i, (R * (v t i) ^ T) * (w t i) ^ T :=
        Finset.sum_le_sum (fun t _ => Finset.sum_le_sum (fun i _ =>
          mul_le_mul_of_nonneg_right (hR t i) (pow_nonneg (hw t i) T)))
      _ = ∑ t, ∑ i, R * (x t i) ^ T := by
        apply Finset.sum_congr rfl
        intro t _
        apply Finset.sum_congr rfl
        intro i _
        dsimp [w, dividePotential]
        rw [div_pow]
        field_simp [ne_of_gt (hv t i)]
      _ = (T : ℝ) * R := by
        simp only [← Finset.mul_sum, hx.2, mul_one, Finset.sum_const,
          Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  have hE : evaluate C w = evaluate A x := weighted_evaluate A v x hv
  rw [hE] at h1
  rw [he]
  have hTreal : 0 < (T : ℝ) := by exact_mod_cast hT
  nlinarith

/-- A stationary weighted-margin identity is an exact certificate for the
genuine multilinear norm, provided the candidate itself is admissible. -/
theorem weighted_norm_eq {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    {A : RealTensor m T} (hA : ∀ e, 0 ≤ A e)
    (v : Potential m T) (hv : ∀ t i, 0 < v t i)
    (hunit : v ∈ unitDomain m T) (R : ℝ)
    (hR : ∀ t i,
      margin (weightedTensor A v) t i ≤ R * (v t i) ^ T)
    (hvalue : evaluate A v = R) : norm A = R := by
  exact le_antisymm (weighted_norm_le hm hT hA v hv R hR)
    (hvalue ▸ evaluate_le_norm hm hT A hunit)

/-- Number of high coordinates of a cell; the time coordinate is `Fin T`. -/
def highCount {m T : ℕ} (high : Fin m → Bool) (e : Cell m T) : ℕ :=
  (Finset.univ.filter (fun t : Fin T => high (e t) = true)).card

def scalarDenominator {m T : ℕ} (high : Fin m → Bool) (z : ℝ) : ℝ :=
  ∑ i : Fin m, if high i = true then z ^ T else 1

def scalarRoot {m T : ℕ} (high : Fin m → Bool) (z : ℝ) : ℝ :=
  (scalarDenominator (T := T) high z) ^ ((T : ℝ)⁻¹)

/-- The same low/high amplitudes are used in every mode. -/
def scalarPotential {m T : ℕ} (high : Fin m → Bool) (z : ℝ) :
    Potential m T :=
  fun _ i => (if high i = true then z else 1) / scalarRoot (T := T) high z

theorem scalar_denominator_pos {m T : ℕ} (hm : 0 < m)
    (high : Fin m → Bool) {z : ℝ} (hz : 0 < z) :
    0 < scalarDenominator (T := T) high z := by
  unfold scalarDenominator
  apply Finset.sum_pos
  · intro i _
    split_ifs <;> positivity
  · exact ⟨⟨0, hm⟩, Finset.mem_univ _⟩

theorem scalar_root_pos {m T : ℕ} (hm : 0 < m)
    (high : Fin m → Bool) {z : ℝ} (hz : 0 < z) :
    0 < scalarRoot (T := T) high z :=
  Real.rpow_pos_of_pos (scalar_denominator_pos (T := T) hm high hz) _

theorem scalar_root_pow {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (high : Fin m → Bool) {z : ℝ} (hz : 0 < z) :
    (scalarRoot (T := T) high z) ^ T = scalarDenominator (T := T) high z := by
  exact power_root hT (scalar_denominator_pos (T := T) hm high hz).le

theorem scalar_potential_mem {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (high : Fin m → Bool) {z : ℝ} (hz : 0 < z) :
    scalarPotential high z ∈ unitDomain m T := by
  have hs := scalar_root_pos (T := T) hm high hz
  constructor
  · intro t i
    unfold scalarPotential
    exact div_nonneg (by split_ifs <;> positivity) hs.le
  · intro t
    have hterm (i : Fin m) :
        ((if high i = true then z else 1) / scalarRoot (T := T) high z) ^ T =
          (if high i = true then z ^ T else 1) / scalarDenominator (T := T) high z := by
      rw [div_pow, scalar_root_pow hm hT high hz]
      split_ifs <;> simp
    simp only [scalarPotential, hterm, ← Finset.sum_div]
    exact div_self (ne_of_gt (scalar_denominator_pos (T := T) hm high hz))

theorem scalar_product {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (high : Fin m → Bool) {z : ℝ} (hz : 0 < z) (e : Cell m T) :
    (∏ t, scalarPotential high z t (e t)) =
      z ^ (highCount high e) / scalarDenominator (T := T) high z := by
  have hnum : (∏ t : Fin T, if high (e t) = true then z else 1) =
      z ^ (highCount high e) := by
    rw [Finset.prod_ite]
    simp [highCount]
  unfold scalarPotential
  rw [Finset.prod_div_distrib]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin]
  rw [hnum, scalar_root_pow hm hT high hz]

/-- The scalar quotient is a *genuine* feasible value for every real tensor;
the sum keeps the exact GH cell order and multiplicities. -/
theorem scalar_test_le_norm {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (high : Fin m → Bool)
    {z : ℝ} (hz : 0 < z) :
    (∑ e, A e * z ^ (highCount high e)) /
        scalarDenominator (T := T) high z ≤ norm A := by
  have he : evaluate A (scalarPotential high z) =
      (∑ e, A e * z ^ (highCount high e)) / scalarDenominator (T := T) high z := by
    unfold evaluate
    simp_rw [scalar_product hm hT high hz]
    calc
      (∑ e, A e * (z ^ (highCount high e) / scalarDenominator (T := T) high z)) =
          ∑ e, (A e * z ^ (highCount high e)) /
            scalarDenominator (T := T) high z := by
              apply Finset.sum_congr rfl
              intro e _
              ring
      _ = _ := by rw [Finset.sum_div]
  rw [← he]
  exact evaluate_le_norm hm hT A (scalar_potential_mem hm hT high hz)

def lowSize {m : ℕ} (high : Fin m → Bool) : ℕ :=
  (Finset.univ.filter (fun i : Fin m => high i ≠ true)).card

def highSize {m : ℕ} (high : Fin m → Bool) : ℕ :=
  (Finset.univ.filter (fun i : Fin m => high i = true)).card

theorem low_high_sizes {m : ℕ} (high : Fin m → Bool) :
    lowSize high + highSize high = m := by
  have h := Finset.card_filter_add_card_filter_not
    (s := (Finset.univ : Finset (Fin m))) (fun i => high i = true)
  simpa only [lowSize, highSize, Finset.card_univ, Fintype.card_fin,
    add_comm] using h

/-- The GH denominator is exactly `l + r z^T`, with `l` and `r` the
actual cardinalities of the low and high state sets. -/
theorem scalar_denominator_counts {m T : ℕ}
    (high : Fin m → Bool) (z : ℝ) :
    scalarDenominator (T := T) high z =
      (lowSize high : ℝ) + (highSize high : ℝ) * z ^ T := by
  simp [scalarDenominator, lowSize, highSize, Finset.sum_ite,
    Finset.sum_const, nsmul_eq_mul, add_comm]

def layerMass {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) : ℝ :=
  (Finset.univ.filter (fun e : Cell m T => highCount high e = j)).sum A

theorem two_layer_scalar_numerator {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0) (z : ℝ) :
    (∑ e, A e * z ^ (highCount high e)) =
      layerMass A high k * z ^ k + layerMass A high (k+1) * z ^ (k+1) := by
  have hpoint (e : Cell m T) : A e * z ^ (highCount high e) =
      (if highCount high e = k then A e * z ^ k else 0) +
      (if highCount high e = k+1 then A e * z ^ (k+1) else 0) := by
    by_cases hk : highCount high e = k
    · have hk1 : highCount high e ≠ k+1 := by omega
      simp [hk]
    · by_cases hk1 : highCount high e = k+1
      · simp [hk1]
      · simp [hk, hk1, hsupport e hk hk1]
  calc
    _ = ∑ e, ((if highCount high e = k then A e * z ^ k else 0) +
        (if highCount high e = k+1 then A e * z ^ (k+1) else 0)) :=
      Finset.sum_congr rfl (fun e _ => hpoint e)
    _ = (∑ e, if highCount high e = k then A e * z ^ k else 0) +
        (∑ e, if highCount high e = k+1 then A e * z ^ (k+1) else 0) := by
      rw [Finset.sum_add_distrib]
    _ = _ := by
      simp only [Finset.sum_ite, Finset.sum_const_zero, add_zero, layerMass,
        ← Finset.sum_mul]

/-- The exact GH.3 scalar quotient is an admissible lower bound for any
two-layer tensor with the stated masses. No optimizer symmetry is assumed. -/
theorem two_layer_scalar_lower {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (high : Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (a b : ℝ) (ha : layerMass A high k = a)
    (hb : layerMass A high (k+1) = b)
    {z : ℝ} (hz : 0 < z) :
    (a * z ^ k + b * z ^ (k+1)) /
      ((lowSize high : ℝ) + (highSize high : ℝ) * z ^ T) ≤ norm A := by
  have h := scalar_test_le_norm hm hT A high hz
  rw [two_layer_scalar_numerator A high k hsupport z, ha, hb,
    scalar_denominator_counts] at h
  exact h

def layerMargin {m T : ℕ} (A : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) : ℝ :=
  layerMass (fun e => if e t = i then A e else 0) high j

theorem weighted_margin_two_layers {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (high : Fin m → Bool) (k : ℕ)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    {z : ℝ} (hz : 0 < z) (t : Fin T) (i : Fin m) :
    margin (weightedTensor A (scalarPotential high z)) t i =
      (layerMargin A high k t i * z ^ k +
        layerMargin A high (k+1) t i * z ^ (k+1)) /
          scalarDenominator (T := T) high z := by
  let B : RealTensor m T := fun e => if e t = i then A e else 0
  have hB : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → B e = 0 := by
    intro e hk hk1
    simp [B, hsupport e hk hk1]
  have hpoint (e : Cell m T) :
      (if e t = i then weightedTensor A (scalarPotential high z) e else 0) =
        B e * (∏ s, scalarPotential high z s (e s)) := by
    by_cases he : e t = i <;> simp [B, weightedTensor, he]
  calc
    margin (weightedTensor A (scalarPotential high z)) t i =
        ∑ e, B e * (∏ s, scalarPotential high z s (e s)) := by
          unfold margin
          exact Finset.sum_congr rfl (fun e _ => hpoint e)
    _ = (∑ e, B e * z ^ (highCount high e)) /
          scalarDenominator (T := T) high z := by
          simp_rw [scalar_product hm hT high hz]
          calc
            (∑ e, B e * (z ^ (highCount high e) /
                scalarDenominator (T := T) high z)) =
              ∑ e, (B e * z ^ (highCount high e)) /
                scalarDenominator (T := T) high z := by
                  apply Finset.sum_congr rfl
                  intro e _
                  ring
            _ = _ := by rw [Finset.sum_div]
    _ = _ := by
      rw [two_layer_scalar_numerator B high k hB z]
      rfl

theorem scalar_potential_pow {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (high : Fin m → Bool) {z : ℝ} (hz : 0 < z) (t : Fin T) (i : Fin m) :
    (scalarPotential high z t i) ^ T =
      (if high i = true then z ^ T else 1) /
        scalarDenominator (T := T) high z := by
  unfold scalarPotential
  rw [div_pow, scalar_root_pow hm hT high hz]
  split_ifs <;> simp

private theorem gh_low_algebra (TT K L H a b z u w : ℝ)
    (hTT : TT ≠ 0) (hL : L ≠ 0) (hD : L + H * w ≠ 0)
    (hstationary : L * (K * a + (K+1) * b * z) =
      H * w * ((TT-K) * a + (TT-K-1) * b * z)) :
    (((TT-K)*a/(TT*L))*u + ((TT-K-1)*b/(TT*L))*(u*z)) / (L+H*w) =
      ((a*u+b*(u*z))/(L+H*w)) * (1/(L+H*w)) := by
  have hs := congrArg (fun v : ℝ => u * v) hstationary
  field_simp [hTT, hL, hD]
  nlinarith [hs]

private theorem gh_high_algebra (TT K L H a b z u w : ℝ)
    (hTT : TT ≠ 0) (hH : H ≠ 0) (hD : L + H * w ≠ 0)
    (hstationary : L * (K * a + (K+1) * b * z) =
      H * w * ((TT-K) * a + (TT-K-1) * b * z)) :
    ((K*a/(TT*H))*u + ((K+1)*b/(TT*H))*(u*z)) / (L+H*w) =
      ((a*u+b*(u*z))/(L+H*w)) * (w/(L+H*w)) := by
  have hs := congrArg (fun v : ℝ => u * v) hstationary
  field_simp [hTT, hH, hD]
  nlinarith [hs]

/-- GH.4 and the four exact per-layer degrees certify the *actual* norm of
every nonnegative two-layer tensor with those degrees, even when its cells
are not symmetric. The existence/uniqueness of `z` is a separate obligation. -/
theorem two_layer_norm_eq_scalar {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin m → Bool) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k : ℕ)
    (hsupport : ∀ e, highCount high e ≠ k →
      highCount high e ≠ k + 1 → A e = 0)
    (a b : ℝ) (ha : layerMass A high k = a)
    (hb : layerMass A high (k+1) = b)
    (hlo0 : ∀ t i, high i ≠ true →
      layerMargin A high k t i =
        ((T : ℝ)-(k : ℝ))*a/((T : ℝ)*(lowSize high : ℝ)))
    (hlo1 : ∀ t i, high i ≠ true →
      layerMargin A high (k+1) t i =
        ((T : ℝ)-(k : ℝ)-1)*b/((T : ℝ)*(lowSize high : ℝ)))
    (hhi0 : ∀ t i, high i = true →
      layerMargin A high k t i =
        (k : ℝ)*a/((T : ℝ)*(highSize high : ℝ)))
    (hhi1 : ∀ t i, high i = true →
      layerMargin A high (k+1) t i =
        ((k : ℝ)+1)*b/((T : ℝ)*(highSize high : ℝ)))
    {z : ℝ} (hz : 0 < z)
    (hstationary : (lowSize high : ℝ) *
        ((k : ℝ)*a + ((k : ℝ)+1)*b*z) =
      (highSize high : ℝ)*z^T *
        (((T : ℝ)-(k : ℝ))*a + ((T : ℝ)-(k : ℝ)-1)*b*z)) :
    norm A = (a*z^k+b*z^(k+1)) /
      ((lowSize high : ℝ)+(highSize high : ℝ)*z^T) := by
  let D : ℝ := (lowSize high : ℝ)+(highSize high : ℝ)*z^T
  let R : ℝ := (a*z^k+b*z^(k+1))/D
  have hDpos : 0 < D := by
    dsimp [D]
    rw [← scalar_denominator_counts]
    exact scalar_denominator_pos hm high hz
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrne : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hzpow : z^(k+1) = z^k*z := pow_succ z k
  have hupper : norm A ≤ R := by
    apply weighted_norm_le hm hT hA (scalarPotential high z)
      (fun t i => div_pos (by split_ifs <;> positivity)
        (scalar_root_pos (T := T) hm high hz)) R
    intro t i
    rw [weighted_margin_two_layers hm hT A high k hsupport hz t i,
      scalar_potential_pow hm hT high hz t i,
      scalar_denominator_counts]
    by_cases hi : high i = true
    · rw [hhi0 t i hi, hhi1 t i hi, ite_eq_left hi]
      have h := gh_high_algebra (T : ℝ) (k : ℝ)
        (lowSize high : ℝ) (highSize high : ℝ) a b z (z^k) (z^T)
        hTne hrne (ne_of_gt hDpos) hstationary
      simpa only [R, D, hzpow] using h.le
    · rw [hlo0 t i hi, hlo1 t i hi, ite_eq_right hi]
      have h := gh_low_algebra (T : ℝ) (k : ℝ)
        (lowSize high : ℝ) (highSize high : ℝ) a b z (z^k) (z^T)
        hTne hlne (ne_of_gt hDpos) hstationary
      simpa only [R, D, hzpow] using h.le
  have hlower : R ≤ norm A :=
    two_layer_scalar_lower hm hT A high k hsupport a b ha hb hz
  exact le_antisymm hupper hlower

/-- Binary side table used to import the compiled CP realization theorem. -/
def sideOfHigh {m T : ℕ} (high : Fin m → Bool) : Fin T → Fin m → Fin 2 :=
  fun _ i => if high i = true then 1 else 0

theorem high_weight_eq_count {m T : ℕ} (high : Fin m → Bool)
    (e : Cell m T) :
    DegreeSix.GeneralCP.highWeight (sideOfHigh high) e = highCount high e := by
  calc
    DegreeSix.GeneralCP.highWeight (sideOfHigh high) e =
        ∑ t : Fin T, if high (e t) = true then (1 : ℕ) else 0 := by
          unfold DegreeSix.GeneralCP.highWeight
          apply Finset.sum_congr rfl
          intro t _
          by_cases ht : high (e t) = true <;> simp [sideOfHigh, ht]
    _ = highCount high e := by
          simpa only [highCount] using
            (Finset.card_filter (fun t : Fin T => high (e t) = true) Finset.univ).symm

theorem sum_high_low {m : ℕ} (high : Fin m → Bool)
    (xlow xhigh : ℕ) :
    (∑ i : Fin m, if high i = true then xhigh else xlow) =
      highSize high * xhigh + lowSize high * xlow := by
  simp [highSize, lowSize, Finset.sum_ite, Finset.sum_const]

theorem high_moment_constant {m T : ℕ} (high : Fin m → Bool)
    (xlow xhigh : ℕ) :
    DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (fun _ i => if high i = true then xhigh else xlow) =
        T * highSize high * xhigh := by
  unfold DegreeSix.GeneralCP.highMoment
  have ht (t : Fin T) :
      (∑ i : Fin m,
        if sideOfHigh high t i = 1 then
          (if high i = true then xhigh else xlow) else 0) =
      highSize high * xhigh := by
    calc
      _ = ∑ i : Fin m, if high i = true then xhigh else 0 := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : high i = true <;> simp [sideOfHigh, hi]
      _ = highSize high * xhigh := by
        simp only [sum_high_low, Nat.mul_zero, Nat.add_zero]
  simp_rw [ht]
  simp [mul_assoc]

def cpScale {m : ℕ} (T : ℕ) (high : Fin m → Bool) : ℕ :=
  T * lowSize high * highSize high

def lowerLayerDegrees {m T : ℕ} (high : Fin m → Bool)
    (k a : ℕ) : Fin T → Fin m → ℕ :=
  fun _ i => if high i = true then a * lowSize high * k
    else a * highSize high * (T-k)

def upperLayerDegrees {m T : ℕ} (high : Fin m → Bool)
    (k b : ℕ) : Fin T → Fin m → ℕ :=
  fun _ i => if high i = true then b * lowSize high * (k+1)
    else b * highSize high * (T-(k+1))

/-- The existing CP theorem constructs both integer layers after a common
positive scale. Dividing the witnesses by this scale gives the real GH
degree tables; no uniform-cell counting is required. -/
theorem exists_scaled_two_layers {m T : ℕ} (high : Fin m → Bool)
    (k : ℕ) (hk : k < T) (a b : ℕ) :
    let S := cpScale T high
    ∃ A0 A1 : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m),
      DegreeSix.GeneralCP.tensorMass A0 = S*a ∧
      DegreeSix.GeneralCP.tensorMass A1 = S*b ∧
      DegreeSix.GeneralCP.layerSupported (sideOfHigh (T := T) high) k A0 ∧
      DegreeSix.GeneralCP.layerSupported (sideOfHigh (T := T) high) (k+1) A1 ∧
      DegreeSix.GeneralCP.tensorMargin A0 = lowerLayerDegrees (T := T) high k a ∧
      DegreeSix.GeneralCP.tensorMargin A1 = upperLayerDegrees (T := T) high k b := by
  dsimp only
  let S := cpScale T high
  have hrow0 (t : Fin T) :
      (∑ i, lowerLayerDegrees high k a t i) = S*a := by
    change (∑ i : Fin m,
      if high i = true then a*lowSize high*k
      else a*highSize high*(T-k)) = S*a
    rw [sum_high_low]
    have hsub : T-k+k = T := Nat.sub_add_cancel hk.le
    calc
      highSize high*(a*lowSize high*k)+
          lowSize high*(a*highSize high*(T-k)) =
        a*lowSize high*highSize high*((T-k)+k) := by ring
      _ = a*lowSize high*highSize high*T := by rw [hsub]
      _ = S*a := by dsimp [S, cpScale]; ring
  have hrow1 (t : Fin T) :
      (∑ i, upperLayerDegrees high k b t i) = S*b := by
    change (∑ i : Fin m,
      if high i = true then b*lowSize high*(k+1)
      else b*highSize high*(T-(k+1))) = S*b
    rw [sum_high_low]
    have hsub : T-(k+1)+(k+1) = T := Nat.sub_add_cancel (Nat.succ_le_of_lt hk)
    calc
      highSize high*(b*lowSize high*(k+1))+
          lowSize high*(b*highSize high*(T-(k+1))) =
        b*lowSize high*highSize high*((T-(k+1))+(k+1)) := by ring
      _ = b*lowSize high*highSize high*T := by rw [hsub]
      _ = S*b := by dsimp [S, cpScale]; ring
  have hhigh0 : DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (lowerLayerDegrees (T := T) high k a) = k*(S*a) := by
    change DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (fun _ i => if high i = true then a*lowSize high*k
        else a*highSize high*(T-k)) = k*(S*a)
    rw [high_moment_constant]
    dsimp [S, cpScale]
    ring
  have hhigh1 : DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (upperLayerDegrees (T := T) high k b) = (k+1)*(S*b) := by
    change DegreeSix.GeneralCP.highMoment (sideOfHigh (T := T) high)
      (fun _ i => if high i = true then b*lowSize high*(k+1)
        else b*highSize high*(T-(k+1))) = (k+1)*(S*b)
    rw [high_moment_constant]
    dsimp [S, cpScale]
    ring
  exact DegreeSix.GeneralCP.exists_two_layers (S*a) (S*b) k
    (sideOfHigh (T := T) high) (lowerLayerDegrees (T := T) high k a)
    (upperLayerDegrees (T := T) high k b) hrow0 hrow1 hhigh0 hhigh1

def scaledNaturalLayer {m T : ℕ} (S : ℕ)
    (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m)) : RealTensor m T :=
  fun e => (A e : ℝ)/(S : ℝ)

def normalizedCpTensor {m T : ℕ} (S : ℕ)
    (A0 A1 : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m)) :
    RealTensor m T :=
  scaledNaturalLayer S A0 + scaledNaturalLayer S A1

theorem cp_supported_high_count {m T : ℕ} (high : Fin m → Bool)
    (j : ℕ) (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m))
    (hs : DegreeSix.GeneralCP.layerSupported (sideOfHigh high) j A) :
    ∀ e, highCount high e ≠ j → A e = 0 := by
  intro e he
  apply hs e
  rw [high_weight_eq_count]
  exact he

theorem layer_mass_add {m T : ℕ} (A B : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) :
    layerMass (A+B) high j = layerMass A high j + layerMass B high j := by
  simp only [layerMass, Pi.add_apply, Finset.sum_add_distrib]

theorem layer_mass_scaled_natural {m T : ℕ} (high : Fin m → Bool)
    (j S : ℕ) (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m))
    (hs : ∀ e, highCount high e ≠ j → A e = 0) :
    layerMass (scaledNaturalLayer S A) high j =
      (DegreeSix.GeneralCP.tensorMass A : ℝ)/(S : ℝ) := by
  unfold layerMass scaledNaturalLayer
  rw [Finset.sum_filter]
  have hsum : (∑ e : Cell m T,
      if highCount high e = j then (A e : ℝ)/(S : ℝ) else 0) =
      ∑ e, (A e : ℝ)/(S : ℝ) := by
    apply Finset.sum_congr rfl
    intro e _
    by_cases he : highCount high e = j
    · simp [he]
    · simp [he, hs e he]
  rw [hsum, ← Finset.sum_div]
  simp [DegreeSix.GeneralCP.tensorMass]

theorem layer_mass_scaled_natural_other {m T : ℕ} (high : Fin m → Bool)
    (j j' S : ℕ) (hjj' : j ≠ j')
    (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m))
    (hs : ∀ e, highCount high e ≠ j' → A e = 0) :
    layerMass (scaledNaturalLayer S A) high j = 0 := by
  unfold layerMass scaledNaturalLayer
  apply Finset.sum_eq_zero
  intro e he
  have hj : highCount high e = j := (Finset.mem_filter.mp he).2
  rw [hs e (by omega)]
  simp

theorem layer_margin_add {m T : ℕ} (A B : RealTensor m T)
    (high : Fin m → Bool) (j : ℕ) (t : Fin T) (i : Fin m) :
    layerMargin (A+B) high j t i =
      layerMargin A high j t i + layerMargin B high j t i := by
  unfold layerMargin
  rw [← layer_mass_add]
  congr 1
  funext e
  by_cases he : e t = i <;> simp [he]

theorem layer_margin_scaled_natural {m T : ℕ} (high : Fin m → Bool)
    (j S : ℕ) (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m))
    (hs : ∀ e, highCount high e ≠ j → A e = 0)
    (t : Fin T) (i : Fin m) :
    layerMargin (scaledNaturalLayer S A) high j t i =
      (DegreeSix.GeneralCP.tensorMargin A t i : ℝ)/(S : ℝ) := by
  let B : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m) :=
    fun e => if e t = i then A e else 0
  have hB : ∀ e, highCount high e ≠ j → B e = 0 := by
    intro e he
    simp [B, hs e he]
  have h := layer_mass_scaled_natural high j S B hB
  have hfun : (fun e : Cell m T =>
      if e t = i then scaledNaturalLayer S A e else 0) =
      scaledNaturalLayer S B := by
    funext e
    by_cases he : e t = i <;> simp [scaledNaturalLayer, B, he]
  unfold layerMargin
  rw [hfun]
  simpa [B, DegreeSix.GeneralCP.tensorMargin,
    DegreeSix.GeneralCP.tensorMass] using h

theorem layer_margin_scaled_natural_other {m T : ℕ} (high : Fin m → Bool)
    (j j' S : ℕ) (hjj' : j ≠ j')
    (A : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m))
    (hs : ∀ e, highCount high e ≠ j' → A e = 0)
    (t : Fin T) (i : Fin m) :
    layerMargin (scaledNaturalLayer S A) high j t i = 0 := by
  let B : DegreeSix.GeneralCP.NaturalTensor (Fin T) (Fin m) :=
    fun e => if e t = i then A e else 0
  have hB : ∀ e, highCount high e ≠ j' → B e = 0 := by
    intro e he
    simp [B, hs e he]
  have hfun : (fun e : Cell m T =>
      if e t = i then scaledNaturalLayer S A e else 0) =
      scaledNaturalLayer S B := by
    funext e
    by_cases he : e t = i <;> simp [scaledNaturalLayer, B, he]
  unfold layerMargin
  rw [hfun]
  exact layer_mass_scaled_natural_other high j j' S hjj' B hB

private theorem scaled_low0 {m T : ℕ} (high : Fin m → Bool)
    (hT : 0 < T) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k a : ℕ) (hk : k < T) :
    ((a * highSize high * (T-k) : ℕ) : ℝ)/(cpScale T high : ℝ) =
      ((T : ℝ)-(k : ℝ))*(a : ℝ)/((T : ℝ)*(lowSize high : ℝ)) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrne : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  simp only [cpScale, Nat.cast_mul, Nat.cast_sub hk.le]
  field_simp [hTne, hlne, hrne]

private theorem scaled_high0 {m T : ℕ} (high : Fin m → Bool)
    (hT : 0 < T) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k a : ℕ) :
    ((a * lowSize high * k : ℕ) : ℝ)/(cpScale T high : ℝ) =
      (k : ℝ)*(a : ℝ)/((T : ℝ)*(highSize high : ℝ)) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrne : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  simp only [cpScale, Nat.cast_mul]
  field_simp [hTne, hlne, hrne]

private theorem scaled_low1 {m T : ℕ} (high : Fin m → Bool)
    (hT : 0 < T) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k b : ℕ) (hk : k < T) :
    ((b * highSize high * (T-(k+1)) : ℕ) : ℝ)/(cpScale T high : ℝ) =
      ((T : ℝ)-(k : ℝ)-1)*(b : ℝ)/((T : ℝ)*(lowSize high : ℝ)) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrne : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  simp only [cpScale, Nat.cast_mul, Nat.cast_sub (Nat.succ_le_of_lt hk), Nat.cast_succ]
  field_simp [hTne, hlne, hrne]
  ring

private theorem scaled_high1 {m T : ℕ} (high : Fin m → Bool)
    (hT : 0 < T) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k b : ℕ) :
    ((b * lowSize high * (k+1) : ℕ) : ℝ)/(cpScale T high : ℝ) =
      ((k : ℝ)+1)*(b : ℝ)/((T : ℝ)*(highSize high : ℝ)) := by
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (lowSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hl
  have hrne : (highSize high : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  simp only [cpScale, Nat.cast_mul, Nat.cast_add, Nat.cast_one]
  field_simp [hTne, hlne, hrne]

/-- A concrete nonnegative real tensor with the exact GH layer masses and
degrees exists for every natural pair of layer masses. Its entries arise by
division of genuine CP incidence counts, so no symmetry is assumed. -/
theorem exists_real_two_layer_gh {m T : ℕ} (hT : 0 < T)
    (high : Fin m → Bool) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k : ℕ) (hk : k < T) (a b : ℕ) :
    ∃ A : RealTensor m T,
      (∀ e, 0 ≤ A e) ∧
      (∀ e, highCount high e ≠ k → highCount high e ≠ k+1 → A e = 0) ∧
      layerMass A high k = (a : ℝ) ∧
      layerMass A high (k+1) = (b : ℝ) ∧
      (∀ t i, high i ≠ true →
        layerMargin A high k t i =
          ((T : ℝ)-(k : ℝ))*(a : ℝ)/((T : ℝ)*(lowSize high : ℝ))) ∧
      (∀ t i, high i ≠ true →
        layerMargin A high (k+1) t i =
          ((T : ℝ)-(k : ℝ)-1)*(b : ℝ)/((T : ℝ)*(lowSize high : ℝ))) ∧
      (∀ t i, high i = true →
        layerMargin A high k t i =
          (k : ℝ)*(a : ℝ)/((T : ℝ)*(highSize high : ℝ))) ∧
      (∀ t i, high i = true →
        layerMargin A high (k+1) t i =
          ((k : ℝ)+1)*(b : ℝ)/((T : ℝ)*(highSize high : ℝ))) := by
  let S := cpScale T high
  have hSpos : 0 < S := by dsimp [S, cpScale]; positivity
  have hSreal : (S : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hSpos
  obtain ⟨A0, A1, hm0, hm1, hs0, hs1, hd0, hd1⟩ :=
    exists_scaled_two_layers high k hk a b
  have hs0' := cp_supported_high_count high k A0 hs0
  have hs1' := cp_supported_high_count high (k+1) A1 hs1
  let A : RealTensor m T := normalizedCpTensor S A0 A1
  refine ⟨A, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro e
    dsimp [A, normalizedCpTensor, scaledNaturalLayer]
    positivity
  · intro e hk hk1
    simp [A, normalizedCpTensor, scaledNaturalLayer, hs0' e hk, hs1' e hk1]
  · change layerMass (scaledNaturalLayer S A0 + scaledNaturalLayer S A1) high k = _
    rw [layer_mass_add, layer_mass_scaled_natural high k S A0 hs0',
      layer_mass_scaled_natural_other high k (k+1) S (by omega) A1 hs1',
      add_zero, hm0]
    simp only [Nat.cast_mul]
    field_simp [hSreal]
    dsimp [S]
    ring
  · change layerMass (scaledNaturalLayer S A0 + scaledNaturalLayer S A1) high (k+1) = _
    rw [layer_mass_add,
      layer_mass_scaled_natural_other high (k+1) k S (by omega) A0 hs0',
      layer_mass_scaled_natural high (k+1) S A1 hs1', zero_add, hm1]
    simp only [Nat.cast_mul]
    field_simp [hSreal]
    dsimp [S]
    ring
  · intro t i hi
    change layerMargin (scaledNaturalLayer S A0 + scaledNaturalLayer S A1) high k t i = _
    rw [layer_margin_add, layer_margin_scaled_natural high k S A0 hs0' t i,
      layer_margin_scaled_natural_other high k (k+1) S (by omega) A1 hs1' t i,
      add_zero, congrFun (congrFun hd0 t) i]
    simp only [lowerLayerDegrees, ite_eq_right hi]
    exact scaled_low0 high hT hl hr k a hk
  · intro t i hi
    change layerMargin (scaledNaturalLayer S A0 + scaledNaturalLayer S A1) high (k+1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_natural_other high (k+1) k S (by omega) A0 hs0' t i,
      layer_margin_scaled_natural high (k+1) S A1 hs1' t i,
      zero_add, congrFun (congrFun hd1 t) i]
    simp only [upperLayerDegrees, ite_eq_right hi]
    exact scaled_low1 high hT hl hr k b hk
  · intro t i hi
    change layerMargin (scaledNaturalLayer S A0 + scaledNaturalLayer S A1) high k t i = _
    rw [layer_margin_add, layer_margin_scaled_natural high k S A0 hs0' t i,
      layer_margin_scaled_natural_other high k (k+1) S (by omega) A1 hs1' t i,
      add_zero, congrFun (congrFun hd0 t) i]
    simp only [lowerLayerDegrees, ite_eq_left hi]
    exact scaled_high0 high hT hl hr k a
  · intro t i hi
    change layerMargin (scaledNaturalLayer S A0 + scaledNaturalLayer S A1) high (k+1) t i = _
    rw [layer_margin_add,
      layer_margin_scaled_natural_other high (k+1) k S (by omega) A0 hs0' t i,
      layer_margin_scaled_natural high (k+1) S A1 hs1' t i,
      zero_add, congrFun (congrFun hd1 t) i]
    simp only [upperLayerDegrees, ite_eq_left hi]
    exact scaled_high1 high hT hl hr k b

/-- An actual CP-constructed GH reference attains the scalar quotient once
the positive stationary parameter is supplied. This is an existence theorem
for the real tensor itself, not an assumed spectral value. -/
theorem exists_gh_reference_norm {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (high : Fin m → Bool) (hl : 0 < lowSize high) (hr : 0 < highSize high)
    (k : ℕ) (hk : k < T) (a b : ℕ)
    {z : ℝ} (hz : 0 < z)
    (hstationary : (lowSize high : ℝ) *
        ((k : ℝ)*(a : ℝ) + ((k : ℝ)+1)*(b : ℝ)*z) =
      (highSize high : ℝ)*z^T *
        (((T : ℝ)-(k : ℝ))*(a : ℝ) +
          ((T : ℝ)-(k : ℝ)-1)*(b : ℝ)*z)) :
    ∃ A : RealTensor m T,
      (∀ e, 0 ≤ A e) ∧
      (∀ e, highCount high e ≠ k → highCount high e ≠ k+1 → A e = 0) ∧
      layerMass A high k = (a : ℝ) ∧
      layerMass A high (k+1) = (b : ℝ) ∧
      norm A = ((a : ℝ)*z^k+(b : ℝ)*z^(k+1)) /
        ((lowSize high : ℝ)+(highSize high : ℝ)*z^T) ∧
      (∀ w : ℝ, 0 < w →
        ((a : ℝ)*w^k+(b : ℝ)*w^(k+1)) /
          ((lowSize high : ℝ)+(highSize high : ℝ)*w^T) ≤
        ((a : ℝ)*z^k+(b : ℝ)*z^(k+1)) /
          ((lowSize high : ℝ)+(highSize high : ℝ)*z^T)) := by
  obtain ⟨A, hA, hs, ha, hb, hlo0, hlo1, hhi0, hhi1⟩ :=
    exists_real_two_layer_gh hT high hl hr k hk a b
  have hn := two_layer_norm_eq_scalar hm hT A hA high hl hr k hs
    (a : ℝ) (b : ℝ) ha hb hlo0 hlo1 hhi0 hhi1 hz hstationary
  refine ⟨A, hA, hs, ha, hb, hn, ?_⟩
  intro w hw
  have hbound := two_layer_scalar_lower hm hT A high k hs
    (a : ℝ) (b : ℝ) ha hb hw
  simpa only [hn] using hbound

end DegreeSix.GeneralTensor
