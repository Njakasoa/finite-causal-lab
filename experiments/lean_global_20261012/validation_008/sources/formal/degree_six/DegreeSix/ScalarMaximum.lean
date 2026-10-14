import DegreeSix.TensorMinima
import DegreeSix.ScalarAsymptotics
import Mathlib.Topology.Order.IntermediateValue

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling

def scalarNumerator (q t : ℝ) : ℝ := (2*q-10)*t+(14*q+20)*t^2
def scalarDenominator (t : ℝ) : ℝ := 6+10*t^3
def scalarQuotient (q t : ℝ) : ℝ := scalarNumerator q t/scalarDenominator t

theorem scalar_denominator_positive {t : ℝ} (ht : 0≤t) : 0<scalarDenominator t := by
  unfold scalarDenominator
  positivity

theorem scalar_stationarity_at_one (q : ℝ) : scalarStationarity q 1=180 := by
  unfold scalarStationarity
  ring

theorem scalar_stationarity_right_negative {q : ℝ} (hq : 1≤q) :
    scalarStationarity q (1+1/q)<0 := by
  have hqp : 0<q := by linarith
  have hu : (0 : ℝ)≤1/q := le_of_lt (one_div_pos.mpr hqp)
  have hu' : (1/q : ℝ)≤1 := (div_le_one hqp).mpr hq
  have he := scalarError_bounds (h := 1) (u := 1/q)
    (by norm_num) (by norm_num) hu hu'
  have hm := mul_le_mul_of_nonneg_left he.2 hu
  have hs := stationarity_rescaled q 1 (ne_of_gt hqp)
  nlinarith

/-- The parameter is constructed by continuity and endpoint signs; neither
    stationarity nor existence of a scalar maximizer is imported. -/
theorem scalar_root_exists {q : ℝ} (hq : 6≤q) :
    ∃ r : ℝ, 1<r ∧ r≤1+1/q ∧ scalarStationarity q r=0 := by
  have hq1 : 1≤q := by linarith
  have hqp : 0<q := by linarith
  have hab : (1 : ℝ)≤1+1/q := le_add_of_nonneg_right (one_div_pos.mpr hqp).le
  have hc : ContinuousOn (scalarStationarity q) (Set.Icc 1 (1+1/q)) := by
    apply Continuous.continuousOn
    unfold scalarStationarity
    fun_prop
  have hz : (0 : ℝ)∈Set.Icc (scalarStationarity q (1+1/q)) (scalarStationarity q 1) := by
    exact ⟨(scalar_stationarity_right_negative hq1).le,
      by rw [scalar_stationarity_at_one]; norm_num⟩
  obtain ⟨r,hr,he⟩ := intermediate_value_Icc' hab hc hz
  refine ⟨r,?_,hr.2,he⟩
  have hn : r≠1 := by
    intro h
    subst r
    rw [scalar_stationarity_at_one] at he
    norm_num at he
  exact lt_of_le_of_ne hr.1 (Ne.symm hn)

/-- Exact double-root factorization of the quotient comparison. This
    proves global optimality without assuming a derivative sign. -/
theorem scalar_comparison_identity (q r t : ℝ) :
    r*(scalarNumerator q r*scalarDenominator t-scalarNumerator q t*scalarDenominator r)=
      (t-r)^2*(10*r*scalarNumerator q r*t+6*(2*q-10)+6*(14*q+20)*r)-
        scalarStationarity q r*t*(t-r) := by
  unfold scalarNumerator scalarDenominator scalarStationarity
  ring

theorem scalar_comparison_factor_positive {q r t : ℝ} (hq : 6≤q) (hr : 0<r) (ht : 0<t) :
    0<10*r*scalarNumerator q r*t+6*(2*q-10)+6*(14*q+20)*r := by
  have ha : 0<2*q-10 := by linarith
  have hb : 0<14*q+20 := by linarith
  unfold scalarNumerator
  positivity

theorem scalar_quotient_maximum {q r : ℝ} (hq : 6≤q) (hr : 0<r)
    (hS : scalarStationarity q r=0) (t : ℝ) (ht : 0<t) :
    scalarQuotient q t≤scalarQuotient q r := by
  have hd := scalar_denominator_positive ht.le
  have hdr := scalar_denominator_positive hr.le
  apply (div_le_div_iff₀ hd hdr).mpr
  have hi := scalar_comparison_identity q r t
  rw [hS,zero_mul,zero_mul,sub_zero] at hi
  have hn := mul_nonneg (sq_nonneg (t-r))
    (scalar_comparison_factor_positive hq hr ht).le
  nlinarith

theorem scalar_quotient_strict_maximum {q r : ℝ} (hq : 6≤q) (hr : 0<r)
    (hS : scalarStationarity q r=0) (t : ℝ) (ht : 0<t) (hne : t≠r) :
    scalarQuotient q t<scalarQuotient q r := by
  have hd := scalar_denominator_positive ht.le
  have hdr := scalar_denominator_positive hr.le
  apply (div_lt_div_iff₀ hd hdr).mpr
  have hi := scalar_comparison_identity q r t
  rw [hS,zero_mul,zero_mul,sub_zero] at hi
  have hn := mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr hne))
    (scalar_comparison_factor_positive hq hr ht)
  nlinarith

theorem scalar_positive_root_unique {q r t : ℝ} (hq : 6≤q) (hr : 0<r) (ht : 0<t)
    (hSr : scalarStationarity q r=0) (hSt : scalarStationarity q t=0) : t=r := by
  by_contra hne
  have hlt := scalar_quotient_strict_maximum hq hr hSr t ht hne
  have hle := scalar_quotient_maximum hq ht hSt r hr
  exact (not_lt_of_ge hle) hlt

end DegreeSix.Tensor
