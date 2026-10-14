import DegreeSix.GeneralTensorGHIntegerSecondOrderBound
import DegreeSix.GeneralTensorInversePowerBounds

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- Tensorial relative inverse-power deficit. Its equality with a causal
success deficit requires the separate general causal bridge. -/
def tensorRelativeInversePowerDeficit (m T r q : ℕ) : ℝ :=
  (q : ℝ)^4 * (1 - (relaxedMinimum m T q r / integerMinimum m T q r)^T)

/-- Tensorial absolute inverse-power deficit. All powers are natural
powers of real numbers: `1 / L ^ T = (L⁻¹) ^ T`, never a natural inverse. -/
def tensorAbsoluteInversePowerDeficit (m T r q : ℕ) : ℝ :=
  (q : ℝ)^(T+4) *
    (1 / (relaxedMinimum m T q r)^T - 1 / (integerMinimum m T q r)^T)

/-- Explicit unambiguous inverse notation for the absolute deficit. -/
theorem tensor_absolute_inverse_power_notation (m T r q : ℕ) :
    tensorAbsoluteInversePowerDeficit m T r q =
      (q : ℝ)^(T+4) *
        (((relaxedMinimum m T q r)⁻¹)^T - ((integerMinimum m T q r)⁻¹)^T) := by
  simp only [tensorAbsoluteInversePowerDeficit, one_div, inv_pow]

/-- Positivity of every denominator already holds at the explicit strict
size threshold `q ≥ 1`. Both minima are the genuine tensor minima. -/
theorem finite_gh_minima_positive {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) :
    0 < relaxedMinimum m T q r ∧
      relaxedMinimum m T q r ≤ integerMinimum m T q r ∧
      0 < integerMinimum m T q r := by
  have hqpos : (0 : ℝ) < (q : ℝ) := by
    exact_mod_cast (show 0 < q by omega)
  have hL := hqpos.trans (finite_gh_relaxed_minimum_gt_q hm hT hq hr hrm)
  have hLM : relaxedMinimum m T q r ≤ integerMinimum m T q r :=
    relaxed_le_integer (by omega) (by omega)
  exact ⟨hL, hLM, hL.trans_le hLM⟩

/-- A proved second-order scaled limit implies the first-order ratio.
The nonzero size used in the algebra is derived from divergence. -/
theorem first_order_ratio_of_second_order_scaled_limit
    {ι : Type*} {l : Filter ι} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (F : ι → ℝ) (a c : ℝ)
    (hscaled : Tendsto (fun n => (q n : ℝ) * (F n - (q n : ℝ) - a))
      l (𝓝 c)) :
    Tendsto (fun n => F n / (q n : ℝ)) l (𝓝 (1 : ℝ)) := by
  have hinv : Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
    simpa only [Function.comp_def] using
      (tendsto_inv_atTop_zero.comp (tendsto_natCast_atTop_atTop.comp hq) :
        Tendsto ((fun x : ℝ => x⁻¹) ∘ fun n => (q n : ℝ)) l (𝓝 (0 : ℝ)))
  have hlimit : Tendsto (fun n =>
      ((q n : ℝ) * (F n - (q n : ℝ) - a)) * ((q n : ℝ)⁻¹)^2 +
        1 + a * (q n : ℝ)⁻¹) l (𝓝 (1 : ℝ)) := by
    simpa only [zero_pow (by norm_num : (2 : ℕ) ≠ 0), mul_zero,
      zero_add, add_zero] using
      ((hscaled.mul (hinv.pow 2)).add tendsto_const_nhds).add
        (tendsto_const_nhds.mul hinv)
  apply hlimit.congr'
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn
  have hqn : (q n : ℝ) ≠ 0 := by
    exact_mod_cast (show q n ≠ 0 by omega)
  field_simp [hqn]
  ring

/-- Both first-order ratio limits are constructed from the G035 theorems
for the actual relaxed minimum and the minimum over ALL natural tensors.
They are not premises in the global class theorem below. -/
theorem finite_gh_minima_ratio_limits {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => relaxedMinimum m T (q n) r / (q n : ℝ))
      l (𝓝 (1 : ℝ)) ∧
    Tendsto (fun n => integerMinimum m T (q n) r / (q n : ℝ))
      l (𝓝 (1 : ℝ)) := by
  constructor
  · exact first_order_ratio_of_second_order_scaled_limit q hq
      (fun n => relaxedMinimum m T (q n) r)
      ((r : ℝ)/(m : ℝ)) (scalarMeanCorrection m T r)
      (finite_gh_relaxed_second_order_scaled_limit hm hT hr hrm q hq)
  · exact first_order_ratio_of_second_order_scaled_limit q hq
      (fun n => integerMinimum m T (q n) r)
      ((r : ℝ)/(m : ℝ)) (scalarMeanCorrection m T r)
      (finite_gh_integer_second_order_scaled_limit hm hT hr hrm q hq)

/-- Finite-power factorization, valid at `L/M=1` as well. In particular,
there is no division by the norm gap and the zero class constant is included. -/
theorem relative_inverse_power_factorization (T : ℕ) {q L M : ℝ}
    (hM : M ≠ 0) :
    q^4 * (1 - (L/M)^T) =
      (q^3 * (M-L)) * (q/M) * scalarGeometricSum T (L/M) := by
  have hgeom := scalar_geometric_sum_identity T (L/M)
  have hid : 1 - (L/M)^T = (1-L/M) * scalarGeometricSum T (L/M) := by
    nlinarith only [hgeom]
  rw [hid]
  field_simp [hM]

/-- Exact passage from relative to absolute inverse-power deficits.
All nonzero denominator assumptions are displayed. -/
theorem absolute_inverse_power_factorization (T : ℕ) {q L M : ℝ}
    (hL : L ≠ 0) (hM : M ≠ 0) :
    q^(T+4) * (1/L^T - 1/M^T) =
      (q/L)^T * (q^4 * (1-(L/M)^T)) := by
  rw [pow_add, div_pow, div_pow]
  field_simp [hL, hM]

/-- A general finite-power limit transfer. It needs genuine first-order
ratios and eventual positive denominators, but no positive limit gap.
It applies for every natural exponent, including zero. -/
theorem inverse_power_limits_of_scaled_gap {ι : Type*} {l : Filter ι}
    (T : ℕ) (q : ι → ℕ) (hq : Tendsto q l atTop) (L M : ι → ℝ)
    (hLratio : Tendsto (fun n => L n / (q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hMratio : Tendsto (fun n => M n / (q n : ℝ)) l (𝓝 (1 : ℝ)))
    (hpositive : ∀ᶠ n in l, 0 < L n ∧ 0 < M n) {C : ℝ}
    (hgap : Tendsto (fun n => (q n : ℝ)^3 * (M n-L n)) l (𝓝 C)) :
    Tendsto (fun n => (q n : ℝ)^4 * (1-(L n/M n)^T))
      l (𝓝 ((T : ℝ)*C)) ∧
    Tendsto (fun n => (q n : ℝ)^(T+4) * (1/(L n)^T-1/(M n)^T))
      l (𝓝 ((T : ℝ)*C)) := by
  have hqM : Tendsto (fun n => (q n : ℝ)/M n) l (𝓝 (1 : ℝ)) := by
    simpa only [inv_div, inv_one] using
      hMratio.inv₀ (by norm_num : (1 : ℝ) ≠ 0)
  have hqL : Tendsto (fun n => (q n : ℝ)/L n) l (𝓝 (1 : ℝ)) := by
    simpa only [inv_div, inv_one] using
      hLratio.inv₀ (by norm_num : (1 : ℝ) ≠ 0)
  have hratio : Tendsto (fun n => L n/M n) l (𝓝 (1 : ℝ)) := by
    have hdiv := hLratio.div hMratio (by norm_num : (1 : ℝ) ≠ 0)
    have he : (fun n => L n/M n) =ᶠ[l]
        (fun n => (L n/(q n : ℝ))/(M n/(q n : ℝ))) := by
      filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hpositive]
        with n hn hp
      have hqn : (q n : ℝ) ≠ 0 := by
        exact_mod_cast (show q n ≠ 0 by omega)
      field_simp [hqn, ne_of_gt hp.2]
    apply (tendsto_congr' he).mpr
    simpa only [Pi.div_apply, div_self (by norm_num : (1 : ℝ) ≠ 0)] using hdiv
  have hsum : Tendsto (fun n => scalarGeometricSum T (L n/M n))
      l (𝓝 (T : ℝ)) := by
    simpa [scalarGeometricSum] using
      (tendsto_finsetSum (Finset.range T) (fun j _ => hratio.pow j))
  have hrelative : Tendsto (fun n => (q n : ℝ)^4 * (1-(L n/M n)^T))
      l (𝓝 ((T : ℝ)*C)) := by
    have h := (hgap.mul hqM).mul hsum
    have hh : Tendsto (fun n =>
        ((q n : ℝ)^3 * (M n-L n)) * ((q n : ℝ)/M n) *
          scalarGeometricSum T (L n/M n)) l (𝓝 ((T : ℝ)*C)) := by
      simpa only [mul_one, mul_comm C (T : ℝ)] using h
    apply hh.congr'
    filter_upwards [hpositive] with n hn
    exact (relative_inverse_power_factorization T (ne_of_gt hn.2)).symm
  refine ⟨hrelative, ?_⟩
  have hproduct : Tendsto (fun n => ((q n : ℝ)/L n)^T *
      ((q n : ℝ)^4 * (1-(L n/M n)^T))) l (𝓝 ((T : ℝ)*C)) := by
    simpa only [one_pow, one_mul] using (hqL.pow T).mul hrelative
  apply hproduct.congr'
  filter_upwards [hpositive] with n hn
  exact (absolute_inverse_power_factorization T
    (ne_of_gt hn.1) (ne_of_gt hn.2)).symm

/-- Consequences of any proved genuine norm-gap limit. First-order
ratios and strict positive denominators are derived for the actual minima.
The scalar constant may be zero. This is solely a tensorial theorem. -/
theorem finite_gh_minimum_inverse_power_limits {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) {C : ℝ}
    (hgap : Tendsto (fun n => (q n : ℝ)^3 *
      (integerMinimum m T (q n) r - relaxedMinimum m T (q n) r)) l (𝓝 C)) :
    Tendsto (fun n => tensorRelativeInversePowerDeficit m T r (q n))
      l (𝓝 ((T : ℝ)*C)) ∧
    Tendsto (fun n => tensorAbsoluteInversePowerDeficit m T r (q n))
      l (𝓝 ((T : ℝ)*C)) := by
  obtain ⟨hLratio, hMratio⟩ := finite_gh_minima_ratio_limits hm hT hr hrm q hq
  have hpositive : ∀ᶠ n in l,
      0 < relaxedMinimum m T (q n) r ∧ 0 < integerMinimum m T (q n) r := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn
    obtain ⟨hL, _, hM⟩ := finite_gh_minima_positive hm hT hr hrm hn
    exact ⟨hL, hM⟩
  exact inverse_power_limits_of_scaled_gap T q hq
    (fun n => relaxedMinimum m T (q n) r)
    (fun n => integerMinimum m T (q n) r) hLratio hMratio hpositive hgap

end DegreeSix.GeneralTensor
