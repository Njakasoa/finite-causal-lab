import DegreeSix.GeneralTensorGHScalarSecondOrderBound
import DegreeSix.GeneralTensorEventualUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped Topology
open Filter

/-- The common second-order center of the relaxed and natural tensor minima. -/
def scalarSecondOrderCenter (m T r q : ℕ) : ℝ :=
  (q : ℝ) + (r : ℝ)/(m : ℝ) + scalarMeanCorrection m T r/(q : ℝ)

/-- A generic algebraic transfer from an inverse-cubic nonnegative gap. -/
theorem second_order_bound_transfer {q K C M L E : ℝ}
    (hq : 1 ≤ q) (hC : 0 ≤ C)
    (hgap0 : 0 ≤ M-L) (hgap : M-L ≤ C/q^3)
    (hrelaxed : |L-E| ≤ K/q^2) : |M-E| ≤ (K+C)/q^2 := by
  have hq0 : 0 < q := by linarith
  have hp : q^2 ≤ q^3 := by nlinarith [sq_nonneg q]
  have hg : |M-L| ≤ C/q^2 := by
    rw [abs_of_nonneg hgap0]
    exact hgap.trans (div_le_div_of_nonneg_left hC (sq_pos_of_pos hq0) hp)
  calc
    |M-E| = |(M-L)+(L-E)| := by congr 1; ring
    _ ≤ |M-L|+|L-E| := abs_add_le _ _
    _ ≤ C/q^2+K/q^2 := add_le_add hg hrelaxed
    _ = (K+C)/q^2 := by ring

/-- The true relaxed minimum has the stated center; the root is constructed
inside the imported terminal theorem. -/
theorem finite_gh_relaxed_second_order_center_bound {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) :
    |relaxedMinimum m T q r-scalarSecondOrderCenter m T r q| ≤
      (19*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T)/(q : ℝ)^2 := by
  have he : relaxedMinimum m T q r-scalarSecondOrderCenter m T r q =
      relaxedMinimum m T q r-(q : ℝ)-(r : ℝ)/(m : ℝ)-
        scalarMeanCorrection m T r/(q : ℝ) := by
    unfold scalarSecondOrderCenter
    ring
  rw [he]
  exact finite_gh_relaxed_second_order_bound hm hT hr hrm hq

/-- For each fixed format the actual minimum over ALL natural tensors has
an inverse-square controlled expansion, derived from the G033 upper bound.
Neither a central support nor balanced margins are assumed of competitors. -/
theorem finite_gh_eventual_integer_second_order_bound {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ C : ℝ, 0 ≤ C ∧ ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      |integerMinimum m T q r-scalarSecondOrderCenter m T r q| ≤
        (19*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T+C)/(q : ℝ)^2 := by
  obtain ⟨C, hC, Q₀, hQ₀, hupper⟩ := finite_gh_eventual_integer_upper hm hT hr hrm
  refine ⟨C, hC, max Q₀ (2*m*T), le_trans hQ₀ (le_max_left _ _), ?_⟩
  intro q hq
  have hq₀ : Q₀ ≤ q := le_trans (le_max_left _ _) hq
  have hqstable : 2*m*T ≤ q := le_trans (le_max_right _ _) hq
  have hqone : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast le_trans hQ₀ hq₀
  exact second_order_bound_transfer hqone hC
    (integer_gap_nonnegative (by omega) (by omega)) (hupper q hq₀)
    (finite_gh_relaxed_second_order_center_bound hm hT hr hrm hqstable)

/-- An inverse-square value bound yields the centered first-order limit
along any sequence of scales tending to infinity. -/
theorem second_order_scaled_limit_of_bound {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (F : ι → ℝ)
    (a c K : ℝ)
    (hbound : ∀ᶠ n in l,
      |F n - ((q n : ℝ) + a + c / (q n : ℝ))| ≤
        K / (q n : ℝ) ^ 2) :
    Tendsto (fun n => (q n : ℝ) * (F n - (q n : ℝ) - a))
      l (𝓝 c) := by
  have hinv : Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
    simpa only [Function.comp_def] using
      (tendsto_inv_atTop_zero.comp
        (tendsto_natCast_atTop_atTop.comp hq) :
          Tendsto ((fun x : ℝ => x⁻¹) ∘ fun n => (q n : ℝ))
            l (𝓝 (0 : ℝ)))
  have hsmall : Tendsto (fun n => K / (q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, mul_zero] using
      (tendsto_const_nhds.mul hinv :
        Tendsto (fun n => K * (q n : ℝ)⁻¹) l (𝓝 (K * (0 : ℝ))))
  have hzero : Tendsto
      (fun n => (q n : ℝ) * (F n - (q n : ℝ) - a) - c)
      l (𝓝 (0 : ℝ)) := by
    apply tendsto_zero_iff_norm_tendsto_zero.mpr
    apply squeeze_zero' (Eventually.of_forall (fun _ => norm_nonneg _)) ?_ hsmall
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hbound]
      with n hqn hn
    have hqpos : (0 : ℝ) < (q n : ℝ) := by
      exact_mod_cast (show 0 < q n by omega)
    have heq : (q n : ℝ) * (F n - (q n : ℝ) - a) - c =
        (q n : ℝ) * (F n - ((q n : ℝ) + a + c / (q n : ℝ))) := by
      field_simp [ne_of_gt hqpos]
      ring
    rw [Real.norm_eq_abs, heq, abs_mul, abs_of_pos hqpos]
    calc
      (q n : ℝ) * |F n - ((q n : ℝ) + a + c / (q n : ℝ))| ≤
          (q n : ℝ) * (K / (q n : ℝ) ^ 2) :=
        mul_le_mul_of_nonneg_left hn hqpos.le
      _ = K / (q n : ℝ) := by field_simp [ne_of_gt hqpos]
  simpa only [sub_add_cancel, zero_add] using
    hzero.add (tendsto_const_nhds :
      Tendsto (fun _ : ι => c) l (𝓝 c))

/-- The true relaxed tensor minimum has the expected scaled limit for
every divergent sequence of integer scales. -/
theorem finite_gh_relaxed_second_order_scaled_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (q n : ℝ) *
      (relaxedMinimum m T (q n) r - (q n : ℝ) - (r : ℝ)/(m : ℝ)))
      l (𝓝 (scalarMeanCorrection m T r)) := by
  apply second_order_scaled_limit_of_bound q hq
    (fun n => relaxedMinimum m T (q n) r)
    ((r : ℝ)/(m : ℝ)) (scalarMeanCorrection m T r)
    (19*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T)
  filter_upwards [hq.eventually (eventually_ge_atTop (2*m*T : ℕ))]
    with n hqn
  simpa only [scalarSecondOrderCenter] using
    finite_gh_relaxed_second_order_center_bound hm hT hr hrm hqn

/-- The minimum over all natural tensors has the same second-order
coefficient, with no support or profile condition on its competitors. -/
theorem finite_gh_integer_second_order_scaled_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (q n : ℝ) *
      (integerMinimum m T (q n) r - (q n : ℝ) - (r : ℝ)/(m : ℝ)))
      l (𝓝 (scalarMeanCorrection m T r)) := by
  obtain ⟨C, hC, Q, hQ, hbound⟩ :=
    finite_gh_eventual_integer_second_order_bound hm hT hr hrm
  apply second_order_scaled_limit_of_bound q hq
    (fun n => integerMinimum m T (q n) r)
    ((r : ℝ)/(m : ℝ)) (scalarMeanCorrection m T r)
    (19*(m : ℝ)^2*(T : ℝ)^8*(4 : ℝ)^T+C)
  filter_upwards [hq.eventually (eventually_ge_atTop Q)] with n hqn
  simpa only [scalarSecondOrderCenter] using hbound (q n) hqn

end DegreeSix.GeneralTensor
