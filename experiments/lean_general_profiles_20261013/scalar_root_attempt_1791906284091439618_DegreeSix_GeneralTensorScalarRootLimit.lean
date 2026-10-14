import DegreeSix.GeneralTensorScalarParameters
import DegreeSix.GeneralTensorGHRootEstimates

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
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

end DegreeSix.GeneralTensor
