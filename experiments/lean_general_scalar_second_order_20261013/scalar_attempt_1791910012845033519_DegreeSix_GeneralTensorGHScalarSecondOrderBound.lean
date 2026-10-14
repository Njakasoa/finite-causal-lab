import DegreeSix.GeneralTensorScalarCubicRemainder

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- A real-algebra version of the centered finite GH numerator identity.
It is valid at any increment, independently of stationarity. -/
private theorem scalar_centered_numerator_algebra
    (M R TT K H A B B0 V Q d : ℝ) (k T : ℕ)
    (hk : K = (k : ℝ)) (hT : TT = (T : ℝ))
    (hmass : A + B = M * Q + R)
    (hupper : B = H * Q + B0)
    (hdivision : TT * R = K * M + H)
    (hcarry : B0 = R * (TT - K))
    (hvariance : V = TT ^ 2 * R * (M - R) - H * (M - H)) :
    M * (A * (1 + d) ^ k + B * (1 + d) ^ (k + 1)) -
        (M * Q + R) * (M - R + R * (1 + d) ^ T) =
      TT * R * (M - R) * d - V / 2 * Q * d ^ 2 +
        (M * K * (K - 1) * R + 2 * M * K * B0 -
          R ^ 2 * TT * (TT - 1)) / 2 * d ^ 2 +
        M * (A * scalarCubicRemainder k d +
          B * scalarCubicRemainder (k + 1) d) -
        (M * Q + R) * R * scalarCubicRemainder T d := by
  have ha : A = M * Q + R - B := by linarith
  have hh : H = TT * R - K * M := by linarith
  have hb0 : B0 = R * (TT - K) := hcarry
  subst A
  subst B
  subst H
  subst V
  subst K
  subst TT
  subst B0
  unfold scalarCubicRemainder
  rw [Nat.cast_succ]
  ring

end DegreeSix.GeneralTensor
