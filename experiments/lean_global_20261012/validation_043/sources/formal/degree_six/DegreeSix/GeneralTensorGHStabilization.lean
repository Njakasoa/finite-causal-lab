import DegreeSix.GeneralTensorGHFiniteMasses

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open DegreeSix.GeneralPopulation.IG

/-- Above the fixed-format threshold, the finite GH layer index agrees
with floor(T*r/m), including when T*r/m is itself an integer. -/
theorem finite_gh_index_stabilizes {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) :
    finiteGHK m T r q = layerIndex m T r := by
  let k := layerIndex m T r
  let h := layerRemainder m T r
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hk : k < T := layer_index_lt hm0 hT0 hrm
  have hh : h < m := layer_remainder_lt hm0
  have hdiv : T*r=k*m+h := layer_division m T r
  have hsub : (T-k)+k=T := Nat.sub_add_cancel hk.le
  have hid : T*(r*(q+1)) = k*(m*q+r)+h*q+r*(T-k) := by
    nlinarith [congrArg (fun v : ℕ => v*(q+1)) hdiv,
      congrArg (fun v : ℕ => r*v) hsub]
  have hlow : k*(m*q+r) ≤ T*(r*(q+1)) := by omega
  have hrt : r*(T-k) ≤ m*T := by
    exact le_trans (Nat.mul_le_mul_left r (Nat.sub_le T k))
      (Nat.mul_le_mul_right T hrm.le)
  have hmq : (h+1)*q ≤ m*q := Nat.mul_le_mul_right q (by omega)
  have hqmt : m*T ≤ q := by nlinarith [Nat.zero_le (m*T)]
  have hhigh : T*(r*(q+1)) < (k+1)*(m*q+r) := by
    nlinarith [hid]
  exact Nat.div_eq_of_lt_le hlow hhigh

/-- Exact finite incidence decomposition before taking the quotient. -/
theorem finite_gh_stable_incidence_decomposition {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r < m) (q : ℕ) :
    T*(r*(q+1)) = layerIndex m T r*(m*q+r) +
      layerRemainder m T r*q+r*(T-layerIndex m T r) := by
  have hk := layer_index_lt hm hT hrm
  have hd := layer_division m T r
  have hs := Nat.sub_add_cancel hk.le
  nlinarith [congrArg (fun v : ℕ => v*(q+1)) hd,
    congrArg (fun v : ℕ => r*v) hs]

/-- The upper mass is affine in q after index stabilization. A zero
remainder gives a bounded, nonzero upper layer rather than a vanished one. -/
theorem finite_gh_upper_mass_stabilizes {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) :
    finiteGHB m T r q = layerRemainder m T r*q+r*(T-layerIndex m T r) := by
  have hk := finite_gh_index_stabilizes hm hT hr hrm hq
  have hd : finiteGHK m T r q*finiteGHN m r q+finiteGHB m T r q =
      T*finiteGHH r q := by
    simpa only [finiteGHK, finiteGHB, Nat.mul_comm] using
      (Nat.div_add_mod (T*finiteGHH r q) (finiteGHN m r q))
  rw [hk] at hd
  have he := finite_gh_stable_incidence_decomposition
    (by omega : 0 < m) (by omega : 0 < T) hrm q
  change layerIndex m T r*(m*q+r)+finiteGHB m T r q=T*(r*(q+1)) at hd
  omega

/-- The dominant lower layer has mass at least q/2. -/
theorem finite_gh_lower_mass_ge_half_q {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) : q ≤ 2*finiteGHA m T r q := by
  have hq0 : 0 < q := by nlinarith
  have hs := finite_gh_mass_sum (T := T) (r := r) (by omega : 0 < m) hq0
  change finiteGHA m T r q+finiteGHB m T r q=m*q+r at hs
  have hb := finite_gh_upper_mass_stabilizes hm hT hr hrm hq
  have hh : layerRemainder m T r+1 ≤ m :=
    Nat.succ_le_of_lt (layer_remainder_lt (by omega : 0 < m))
  have hprod := Nat.mul_le_mul_right q hh
  have hcost : r*(T-layerIndex m T r) ≤ m*T :=
    le_trans (Nat.mul_le_mul_left r (Nat.sub_le T _))
      (Nat.mul_le_mul_right T hrm.le)
  nlinarith

/-- If the limiting fractional layer weight is nonzero, the upper layer
also has mass at least q. -/
theorem finite_gh_upper_mass_ge_q {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2*m*T ≤ q) (hh : 0 < layerRemainder m T r) :
    q ≤ finiteGHB m T r q := by
  rw [finite_gh_upper_mass_stabilizes hm hT hr hrm hq]
  have hp := Nat.mul_le_mul_right q (Nat.succ_le_of_lt hh)
  simpa only [Nat.one_mul] using
    (le_trans hp (Nat.le_add_right (layerRemainder m T r*q)
      (r*(T-layerIndex m T r))))

end DegreeSix.GeneralTensor
