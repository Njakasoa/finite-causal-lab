import DegreeSix.GeneralCausalCalendarTensor
import DegreeSix.GeneralTensorScalarReference

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
variable {m T : ℕ} {L : Type*} [Fintype L]

/-- Incidence AM–GM for every positive horizon, with zero weights allowed. -/
theorem calendar_incidence_amgm (hT : 0 < T) (u x : Fin T → ℝ)
    (hu : ∀ t, 0 ≤ u t) (hx : ∀ t, 0 ≤ x t)
    (r : ℝ) (hr : 0 ≤ r) (hprod : r ^ T ≤ ∏ t, u t) :
    (T : ℝ) * r * (∏ t, x t) ≤ ∑ t, u t * (x t) ^ T := by
  let v : Fin T → ℝ := fun t => (u t) ^ ((T : ℝ)⁻¹)
  have hv : ∀ t, 0 ≤ v t := fun t => Real.rpow_nonneg (hu t) _
  have hvpow (t : Fin T) : (v t) ^ T = u t :=
    DegreeSix.GeneralTensor.power_root hT (hu t)
  have hpow : (∏ t, v t) ^ T = ∏ t, u t := by
    rw [← Finset.prod_pow]
    simp_rw [hvpow]
  have hrle : r ≤ ∏ t, v t :=
    (pow_le_pow_iff_left₀ hr (Finset.prod_nonneg (fun t _ => hv t))
      (Nat.ne_of_gt hT)).mp (by rw [hpow]; exact hprod)
  have hTreal : 0 ≤ (T : ℝ) := Nat.cast_nonneg _
  have hamgm := DegreeSix.GeneralTensor.product_le_average_powers hT
    (fun t => v t * x t) (fun t => mul_nonneg (hv t) (hx t))
  calc
    (T : ℝ) * r * (∏ t, x t) ≤
        (T : ℝ) * (∏ t, v t) * (∏ t, x t) :=
      mul_le_mul_of_nonneg_right (mul_le_mul_of_nonneg_left hrle hTreal)
        (Finset.prod_nonneg (fun t _ => hx t))
    _ = (T : ℝ) * (∏ t, v t * x t) := by
      rw [Finset.prod_mul_distrib, mul_assoc]
    _ ≤ ∑ t, (v t * x t) ^ T := hamgm
    _ = ∑ t, u t * (x t) ^ T := by simp_rw [mul_pow, hvpow]

theorem calendar_mode_weighted_sum_le_one (f : Calendar T L (Fin m))
    (b : CalendarEmissions T L (Fin m))
    (p : DegreeSix.GeneralTensor.Potential m T)
    (hp : p ∈ DegreeSix.GeneralTensor.unitDomain m T) (t : Fin T) :
    (∑ i, b t (f t i) i * (p t (f t i)) ^ T) ≤ 1 := by
  calc
    _ ≤ ∑ i, ∑ s, b t s i * (p t s) ^ T := by
      apply Finset.sum_le_sum
      intro i _
      exact Finset.single_le_sum
        (fun s _ => mul_nonneg ((b t s).nonnegative i) (pow_nonneg (hp.1 t s) _))
        (Finset.mem_univ (f t i))
    _ = ∑ s, (p t s) ^ T := by
      rw [Finset.sum_comm]
      apply Finset.sum_congr rfl
      intro s _
      rw [← Finset.sum_mul, (b t s).normalized, one_mul]
    _ = 1 := hp.2 t

/-- Necessary bound for every finite calendar, without a block-support
condition or positivity of any emission. The norm uses independent modes. -/
theorem calendar_spectral_bound (hm : 0 < m) (hT : 0 < T)
    (f : Calendar T L (Fin m)) (b : CalendarEmissions T L (Fin m))
    (r : ℝ) (hr : 0 ≤ r) (hs : ∀ i, r ^ T ≤ calendarSuccess f b i) :
    r * DegreeSix.GeneralTensor.norm (tensor f) ≤ 1 := by
  obtain ⟨p, hp, _, he⟩ := DegreeSix.GeneralTensor.norm_maximizer hm hT (tensor f)
  have h : (T : ℝ) * r * DegreeSix.GeneralTensor.evaluate (tensor f) p ≤
      ∑ t, ∑ i, b t (f t i) i * (p t (f t i)) ^ T := by
    rw [calendar_evaluate, Finset.mul_sum, Finset.sum_comm]
    apply Finset.sum_le_sum
    intro i _
    exact calendar_incidence_amgm hT (fun t => b t (f t i) i)
      (fun t => p t (f t i)) (fun t => (b t (f t i)).nonnegative i)
      (fun t => hp.1 t (f t i)) r hr (hs i)
  have hsum : (∑ t, ∑ i, b t (f t i) i * (p t (f t i)) ^ T) ≤ (T : ℝ) := by
    calc
      _ ≤ ∑ _t : Fin T, (1 : ℝ) :=
        Finset.sum_le_sum (fun t _ => calendar_mode_weighted_sum_le_one f b p hp t)
      _ = (T : ℝ) := by simp
  rw [← he] at h
  have hTreal : 0 < (T : ℝ) := by exact_mod_cast hT
  have hh : (T : ℝ) * (r * DegreeSix.GeneralTensor.norm (tensor f)) ≤
      (T : ℝ) * 1 := by nlinarith only [h, hsum]
  exact (mul_le_mul_iff_right₀ hTreal).mp hh

/-- Every common lower bound on all label successes is bounded by the
inverse `T`-th power of the calendar's genuine tensor norm. -/
theorem calendar_success_le_inverse_norm_power [Nonempty L]
    (hm : 0 < m) (hT : 0 < T) (f : Calendar T L (Fin m))
    (b : CalendarEmissions T L (Fin m)) (s : ℝ) (hs : 0 ≤ s)
    (hsuccess : ∀ i, s ≤ calendarSuccess f b i) :
    s ≤ 1 / (DegreeSix.GeneralTensor.norm (tensor f)) ^ T := by
  let r : ℝ := s ^ ((T : ℝ)⁻¹)
  have hr : 0 ≤ r := Real.rpow_nonneg hs _
  have hrpow : r ^ T = s := DegreeSix.GeneralTensor.power_root hT hs
  have hb := calendar_spectral_bound hm hT f b r hr (by
    intro i
    rw [hrpow]
    exact hsuccess i)
  have hn := calendar_tensor_norm_positive hm hT f
  have hdiv : r ≤ 1 / DegreeSix.GeneralTensor.norm (tensor f) :=
    (le_div_iff₀ hn).mpr hb
  have hp := pow_le_pow_left₀ hr hdiv T
  simpa only [hrpow, div_pow, one_pow] using hp

end DegreeSix.GeneralCausal
