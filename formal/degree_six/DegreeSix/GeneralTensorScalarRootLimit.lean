import DegreeSix.GeneralTensorScalarParameters
import DegreeSix.GeneralTensorGHRootEstimates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open scoped Topology
open Filter
open DegreeSix.GeneralPopulation.IG

/-- The finite geometric sum, with an identity valid even at `z=1`. -/
def scalarGeometricSum (T : ℕ) (z : ℝ) : ℝ :=
  ∑ j ∈ Finset.range T, z ^ j

theorem scalar_geometric_sum_identity (T : ℕ) (z : ℝ) :
    (z - 1) * scalarGeometricSum T z = z ^ T - 1 := by
  induction T with
  | zero => simp [scalarGeometricSum]
  | succ T ih =>
      calc
        (z - 1) * scalarGeometricSum (T + 1) z =
            (z - 1) * scalarGeometricSum T z + (z - 1) * z ^ T := by
              simp only [scalarGeometricSum, Finset.sum_range_succ]
              ring
        _ = (z ^ T - 1) + (z - 1) * z ^ T := by rw [ih]
        _ = z ^ (T + 1) - 1 := by rw [pow_succ]; ring

/-- Finite-q root algebra after eliminating both layer masses through the
low and high incidence identities. No asymptotic argument is used here. -/
private theorem root_geometric_algebra
    (T : ℕ) (K L H A B Q z : ℝ)
    (hQ : Q ≠ 0)
    (hlo : (T - K) * A + (T - K - 1) * B = T * L * Q)
    (hhi : K * A + (K + 1) * B = T * H * (Q + 1))
    (hroot : L * (K * A + (K + 1) * B * z) =
      H * z ^ T * ((T - K) * A + (T - K - 1) * B * z)) :
    T * L * H = Q * (z - 1) *
      (T * L * H * scalarGeometricSum T z +
        (B / Q) * (H * z ^ T * (T - K - 1) - L * (K + 1))) := by
  have hroot2 :
      L * (T * H * (Q + 1) + (K + 1) * B * (z - 1)) =
        H * z ^ T * (T * L * Q + (T - K - 1) * B * (z - 1)) := by
    calc
      _ = L * (K * A + (K + 1) * B * z) := by rw [← hhi]; ring
      _ = H * z ^ T * ((T - K) * A + (T - K - 1) * B * z) := hroot
      _ = _ := by rw [← hlo]; ring
  have hgeom := scalar_geometric_sum_identity T z
  have hroot3 : T * L * H =
      Q * T * L * H * (z ^ T - 1) +
        (z - 1) * B *
          (H * z ^ T * (T - K - 1) - L * (K + 1)) := by
    nlinarith only [hroot2]
  have hcore : T * L * H = (z - 1) *
      (Q * T * L * H * scalarGeometricSum T z +
        B * (H * z ^ T * (T - K - 1) - L * (K + 1))) := by
    calc
      _ = Q * T * L * H * (z ^ T - 1) +
          (z - 1) * B *
            (H * z ^ T * (T - K - 1) - L * (K + 1)) := hroot3
      _ = _ := by rw [← hgeom]; ring
  calc
    T * L * H = (z - 1) *
        (Q * T * L * H * scalarGeometricSum T z +
          B * (H * z ^ T * (T - K - 1) - L * (K + 1))) := hcore
    _ = Q * (z - 1) *
        (T * L * H * scalarGeometricSum T z +
          (B / Q) * (H * z ^ T * (T - K - 1) - L * (K + 1))) := by
            field_simp

/-- An exact equation for the positive finite GH root. It remains valid
for `k=0`, `k=T-1`, and a zero upper-layer remainder. -/
theorem finite_gh_root_geometric_identity {m T r q : ℕ}
    (hm : 2 ≤ m) (_hT : 2 ≤ T) (hq : 1 ≤ q)
    (_hr : 0 < r) (hrm : r < m)
    (z : ℝ)
    (hroot : ghStationarity T (finiteGHK m T r q)
      (m-r) r (finiteGHA m T r q) (finiteGHB m T r q) z = 0) :
    (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) =
      (q : ℝ) * (z - 1) *
        ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
            scalarGeometricSum T z +
          ((finiteGHB m T r q : ℝ) / (q : ℝ)) *
            ((r : ℝ) * z ^ T *
                ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) -
              ((m-r : ℕ) : ℝ) * ((finiteGHK m T r q : ℝ) + 1))) := by
  have hinc := finite_gh_incidence_sums (T := T) (r := r)
    (show 0 < m by omega) (show 0 < q by omega) hrm
  dsimp at hinc
  have hroot' : ((m-r : ℕ) : ℝ) *
      ((finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) * z) =
      (r : ℝ) * z ^ T *
        (((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ) +
          ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
            (finiteGHB m T r q : ℝ) * z) := by
    simpa only [ghStationarity, sub_eq_zero] using hroot
  exact root_geometric_algebra T (finiteGHK m T r q : ℝ)
    ((m-r : ℕ) : ℝ) (r : ℝ) (finiteGHA m T r q : ℝ)
    (finiteGHB m T r q : ℝ) (q : ℝ) z
    (by exact_mod_cast (show q ≠ 0 by omega)) hinc.1 hinc.2 hroot'

/-- The limiting bracket in the exact root equation is precisely the
positive integer variance numerator, including a zero remainder. -/
theorem scalar_root_bracket_eq_variance_numerator {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r < m) :
    (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) * (T : ℝ) +
      (layerRemainder m T r : ℝ) *
        ((r : ℝ) * ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
          ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1)) =
      (scalarVarianceNumerator m T r : ℝ) := by
  rw [scalar_variance_numerator_formula hm hT hrm,
    Nat.cast_sub hrm.le]
  linear_combination
    (layerRemainder m T r : ℝ) * layer_division_real m T r

/-- The affine upper mass gives an exact stabilized quotient. -/
theorem finite_gh_upper_mass_quotient_stabilizes {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) :
    (finiteGHB m T r q : ℝ) / (q : ℝ) =
      (layerRemainder m T r : ℝ) +
        (r * (T - layerIndex m T r) : ℕ) / (q : ℝ) := by
  rw [finite_gh_upper_mass_stabilizes hm hT hr hrm hq]
  have hqpos : 0 < q := lt_of_lt_of_le
    (Nat.mul_pos (Nat.mul_pos (by omega : 0 < 2) (by omega : 0 < m))
      (by omega : 0 < T)) hq
  have hqne : (q : ℝ) ≠ 0 := by
    exact_mod_cast (ne_of_gt hqpos)
  push_cast
  field_simp [hqne]

/-- Any family of true positive GH roots tends to one as the format is
held fixed and the integer scale tends to infinity. -/
theorem finite_gh_root_tends_to_one {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) (z : ι → ℝ)
    (hdata : ∀ᶠ n in l, 1 < z n ∧
      ghStationarity T (finiteGHK m T r (q n)) (m-r) r
        (finiteGHA m T r (q n)) (finiteGHB m T r (q n)) (z n) = 0 ∧
      finiteGHScalar m T r (q n) (z n) = relaxedMinimum m T (q n) r) :
    Tendsto z l (𝓝 (1 : ℝ)) := by
  have hi : Tendsto (fun n => 1 / (q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [one_div, Function.comp_def] using
      (tendsto_inv_atTop_zero.comp
        (tendsto_natCast_atTop_atTop.comp hq) :
          Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)))
  have hu : Tendsto (fun n => 1 + 1 / (q n : ℝ)) l (𝓝 (1 : ℝ)) := by
    simpa only [add_zero] using tendsto_const_nhds.add hi
  apply tendsto_const_nhds.squeeze' hu
  · filter_upwards [hdata] with n hn
    exact hn.1.le
  · filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hdata]
      with n hqn hn
    exact (finite_gh_root_lt_one_add_inv hm hT hqn hr hrm
      (z n) hn.1 hn.2.1 hn.2.2).le

/-- The stable upper-layer mass divided by q tends to the real remainder.
The bounded carry term also covers the zero-remainder case. -/
theorem finite_gh_upper_mass_quotient_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (finiteGHB m T r (q n) : ℝ) / (q n : ℝ))
      l (𝓝 (layerRemainder m T r : ℝ)) := by
  have hi : Tendsto (fun n => 1 / (q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [one_div, Function.comp_def] using
      (tendsto_inv_atTop_zero.comp
        (tendsto_natCast_atTop_atTop.comp hq) :
          Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)))
  have hc : Tendsto (fun n =>
      (r * (T - layerIndex m T r) : ℕ) / (q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, one_mul, mul_zero] using
      (tendsto_const_nhds.mul hi :
        Tendsto (fun n =>
          (r * (T - layerIndex m T r) : ℕ) * (1 / (q n : ℝ)))
          l (𝓝 ((r * (T - layerIndex m T r) : ℕ) * (0 : ℝ))))
  have hst : (fun n => (finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) =ᶠ[l]
      (fun n => (layerRemainder m T r : ℝ) +
        (r * (T - layerIndex m T r) : ℕ) / (q n : ℝ)) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (2*m*T : ℕ))]
      with n hqn
    exact finite_gh_upper_mass_quotient_stabilizes hm hT hr hrm hqn
  apply Tendsto.congr' hst.symm
  simpa only [add_zero] using tendsto_const_nhds.add hc

/-- True fixed-format GH roots have the scalar first-order slope. The only
root information required is stationarity and its actual relaxed value;
the reciprocal interval and stabilization are derived above. -/
theorem finite_gh_root_slope_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) (z : ι → ℝ)
    (hdata : ∀ᶠ n in l, 1 < z n ∧
      ghStationarity T (finiteGHK m T r (q n)) (m-r) r
        (finiteGHA m T r (q n)) (finiteGHB m T r (q n)) (z n) = 0 ∧
      finiteGHScalar m T r (q n) (z n) = relaxedMinimum m T (q n) r) :
    Tendsto (fun n => (q n : ℝ) * (z n - 1)) l
      (𝓝 (scalarRootSlope m T r)) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hzlim := finite_gh_root_tends_to_one hm hT hr hrm q hq z hdata
  have hblim := finite_gh_upper_mass_quotient_limit hm hT hr hrm q hq
  have hsum : Tendsto (fun n => scalarGeometricSum T (z n)) l
      (𝓝 (T : ℝ)) := by
    simpa [scalarGeometricSum] using
      (tendsto_finsetSum (Finset.range T) (fun j _ => hzlim.pow j))
  have hinner : Tendsto (fun n =>
      (r : ℝ) * (z n) ^ T *
          ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
        ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1)) l
      (𝓝 ((r : ℝ) *
          ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
        ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1))) := by
    simpa only [one_pow, mul_one] using
      (((tendsto_const_nhds.mul (hzlim.pow T)).mul tendsto_const_nhds).sub
        tendsto_const_nhds)
  have hfixed : Tendsto (fun n =>
      (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
          scalarGeometricSum T (z n) +
        ((finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) *
          ((r : ℝ) * (z n) ^ T *
              ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
            ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1))) l
      (𝓝 (scalarVarianceNumerator m T r : ℝ)) := by
    have hraw :=
      (hsum.const_mul ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ))).add
        (hblim.mul hinner)
    have heq := scalar_root_bracket_eq_variance_numerator hm0 hT0 hrm
    simpa only [heq] using hraw
  have hBeq : (fun n =>
      (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
          scalarGeometricSum T (z n) +
        ((finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) *
          ((r : ℝ) * (z n) ^ T *
              ((T : ℝ) - (finiteGHK m T r (q n) : ℝ) - 1) -
            ((m-r : ℕ) : ℝ) * ((finiteGHK m T r (q n) : ℝ) + 1))) =ᶠ[l]
      (fun n =>
      (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
          scalarGeometricSum T (z n) +
        ((finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) *
          ((r : ℝ) * (z n) ^ T *
              ((T : ℝ) - (layerIndex m T r : ℝ) - 1) -
            ((m-r : ℕ) : ℝ) * ((layerIndex m T r : ℝ) + 1))) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (2*m*T : ℕ))]
      with n hqn
    rw [finite_gh_index_stabilizes hm hT hr hrm hqn]
  have hB := hfixed.congr' hBeq.symm
  have hVpos := scalar_variance_numerator_pos hm0 hT hr hrm
  have hVne : (scalarVarianceNumerator m T r : ℝ) ≠ 0 := by
    exact_mod_cast (ne_of_gt hVpos)
  have hratio :=
    (tendsto_const_nhds.div hB hVne :
      Tendsto (fun n =>
        ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ)) /
          ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
              scalarGeometricSum T (z n) +
            ((finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) *
              ((r : ℝ) * (z n) ^ T *
                  ((T : ℝ) - (finiteGHK m T r (q n) : ℝ) - 1) -
                ((m-r : ℕ) : ℝ) * ((finiteGHK m T r (q n) : ℝ) + 1)))) l
        (𝓝 (((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ)) /
          (scalarVarianceNumerator m T r : ℝ))))
  have hidentity : (fun n => (q n : ℝ) * (z n - 1)) =ᶠ[l]
      (fun n =>
        ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ)) /
          ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
              scalarGeometricSum T (z n) +
            ((finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) *
              ((r : ℝ) * (z n) ^ T *
                  ((T : ℝ) - (finiteGHK m T r (q n) : ℝ) - 1) -
                ((m-r : ℕ) : ℝ) * ((finiteGHK m T r (q n) : ℝ) + 1)))) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hdata]
      with n hqn hn
    have heq := finite_gh_root_geometric_identity hm hT hqn hr hrm
      (z n) hn.2.1
    have hC : (0 : ℝ) < (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) := by
      have hl : 0 < m-r := by omega
      positivity
    have hBne : (T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ) *
          scalarGeometricSum T (z n) +
        ((finiteGHB m T r (q n) : ℝ) / (q n : ℝ)) *
          ((r : ℝ) * (z n) ^ T *
              ((T : ℝ) - (finiteGHK m T r (q n) : ℝ) - 1) -
            ((m-r : ℕ) : ℝ) * ((finiteGHK m T r (q n) : ℝ) + 1)) ≠ 0 := by
      intro hzero
      rw [hzero, mul_zero] at heq
      linarith
    exact (eq_div_iff hBne).2 heq.symm
  have hquotient :
      ((T : ℝ) * ((m-r : ℕ) : ℝ) * (r : ℝ)) /
          (scalarVarianceNumerator m T r : ℝ) =
        scalarRootSlope m T r := by
    have hmne : (m : ℝ) ≠ 0 := by exact_mod_cast (ne_of_gt hm0)
    unfold scalarRootSlope scalarFirstDerivative scalarVariance
    field_simp [hmne, hVne]
  rw [← hquotient]
  exact hratio.congr' hidentity.symm

/-- A definite choice of the true positive GH root at every positive scale.
The arbitrary value at q=0 is outside the eventual asymptotic regime. -/
def finiteGHPositiveRoot {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ) : ℝ :=
  if hq : 1 ≤ q then
    Classical.choose (finite_gh_quantitative_root hm hT hq hr hrm)
  else 1

theorem finite_gh_positive_root_spec {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 1 ≤ q) :
    1 < finiteGHPositiveRoot hm hT hr hrm q ∧
      ghStationarity T (finiteGHK m T r q) (m-r) r
        (finiteGHA m T r q) (finiteGHB m T r q)
        (finiteGHPositiveRoot hm hT hr hrm q) = 0 ∧
      finiteGHScalar m T r q (finiteGHPositiveRoot hm hT hr hrm q) =
        relaxedMinimum m T q r := by
  have hs := Classical.choose_spec
    (finite_gh_quantitative_root hm hT hq hr hrm)
  dsimp [finiteGHPositiveRoot]
  rw [dite_eq_left hq]
  exact ⟨hs.1, hs.2.1, hs.2.2.1.symm⟩

/-- The constructed GH roots satisfy the scalar slope along any divergent
sequence of positive integer scales, including the zero-remainder formats. -/
theorem finite_gh_positive_root_slope_limit {ι : Type*} {l : Filter ι}
    {m T r : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m)
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (q n : ℝ) *
        (finiteGHPositiveRoot hm hT hr hrm (q n) - 1)) l
      (𝓝 (scalarRootSlope m T r)) := by
  apply finite_gh_root_slope_limit hm hT hr hrm q hq
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))]
    with n hqn
  exact finite_gh_positive_root_spec hm hT hr hrm hqn

end DegreeSix.GeneralTensor
