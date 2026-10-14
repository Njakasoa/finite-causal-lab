import DegreeSix.GeneralTensorNorm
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

end DegreeSix.GeneralTensor
