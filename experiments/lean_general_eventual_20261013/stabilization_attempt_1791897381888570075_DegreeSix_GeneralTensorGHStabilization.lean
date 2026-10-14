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

end DegreeSix.GeneralTensor
