import DegreeSix.GeneralTensorGHMasses
import DegreeSix.GeneralTensorGHFiniteMasses
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor

/-- The positive-amplitude two-layer quotient with natural GH masses. -/
def ghScalarQuotient (T k l r a b : ℕ) (z : ℝ) : ℝ :=
  ((a : ℝ) * z ^ k + (b : ℝ) * z ^ (k + 1)) /
    ((l : ℝ) + (r : ℝ) * z ^ T)

/-- Multiplying the derivative of `z^n` by `z` avoids a negative exponent
at the boundary case `n=0`. -/
private theorem gh_pow_derivative_mul (n : ℕ) (z : ℝ) :
    z * ((n : ℝ) * z ^ (n - 1)) = (n : ℝ) * z ^ n := by
  cases n with
  | zero => simp
  | succ n =>
    simp only [Nat.cast_succ, Nat.succ_sub_one, pow_succ]
    ring

/-- The numerator of the quotient derivative, multiplied by `z`, is
exactly `z^k` times GH.4. This identity is valid also when `k=0`. -/
private theorem gh_derivative_numerator_identity (T k l r a b : ℕ) (z : ℝ) :
    z * (((a : ℝ) * ((k : ℝ) * z ^ (k - 1)) +
        (b : ℝ) * (((k + 1 : ℕ) : ℝ) * z ^ k)) *
          ((l : ℝ) + (r : ℝ) * z ^ T) -
        ((a : ℝ) * z ^ k + (b : ℝ) * z ^ (k + 1)) *
          ((r : ℝ) * ((T : ℝ) * z ^ (T - 1)))) =
      z ^ k * ghStationarity T k l r a b z := by
  have hk := gh_pow_derivative_mul k z
  have hT := gh_pow_derivative_mul T z
  have hkp : (((k + 1 : ℕ) : ℝ)) = (k : ℝ) + 1 := by norm_cast
  rw [hkp]
  unfold ghStationarity
  have hka : z * ((a : ℝ) * ((k : ℝ) * z ^ (k - 1))) =
      (a : ℝ) * ((k : ℝ) * z ^ k) := by
    calc
      _ = (a : ℝ) * (z * ((k : ℝ) * z ^ (k - 1))) := by ring
      _ = _ := by rw [hk]
  have hTr : z * ((r : ℝ) * ((T : ℝ) * z ^ (T - 1))) =
      (r : ℝ) * ((T : ℝ) * z ^ T) := by
    calc
      _ = (r : ℝ) * (z * ((T : ℝ) * z ^ (T - 1))) := by ring
      _ = _ := by rw [hT]
  calc
    _ = (z * ((a : ℝ) * ((k : ℝ) * z ^ (k - 1))) +
          (b : ℝ) * ((k : ℝ) + 1) * (z ^ k * z)) *
            ((l : ℝ) + (r : ℝ) * z ^ T) -
          ((a : ℝ) * z ^ k + (b : ℝ) * (z ^ k * z)) *
            (z * ((r : ℝ) * ((T : ℝ) * z ^ (T - 1)))) := by
          rw [pow_succ]
          ring
    _ = ((a : ℝ) * ((k : ℝ) * z ^ k) +
          (b : ℝ) * ((k : ℝ) + 1) * (z ^ k * z)) *
            ((l : ℝ) + (r : ℝ) * z ^ T) -
          ((a : ℝ) * z ^ k + (b : ℝ) * (z ^ k * z)) *
            ((r : ℝ) * ((T : ℝ) * z ^ T)) := by rw [hka, hTr]
    _ = z ^ k * ((l : ℝ) * ((k : ℝ) * (a : ℝ) +
          ((k : ℝ) + 1) * (b : ℝ) * z) -
          (r : ℝ) * z ^ T *
            (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
              ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z)) := by ring

/-- Any global maximum of the true two-layer scalar quotient at a positive
amplitude satisfies the GH.4 stationarity equation, without a presumed root.
The proof differentiates the quotient on its open positive domain. -/
theorem gh_scalar_maximizer_stationary (T k l r a b : ℕ) (z : ℝ)
    (hl : 0 < l) (hz : 0 < z)
    (hmax : ∀ w : ℝ, 0 < w →
      ghScalarQuotient T k l r a b w ≤ ghScalarQuotient T k l r a b z) :
    ghStationarity T k l r a b z = 0 := by
  let N : ℝ → ℝ := fun w => (a : ℝ) * w ^ k + (b : ℝ) * w ^ (k + 1)
  let D : ℝ → ℝ := fun w => (l : ℝ) + (r : ℝ) * w ^ T
  let N' : ℝ := (a : ℝ) * ((k : ℝ) * z ^ (k - 1)) +
    (b : ℝ) * (((k + 1 : ℕ) : ℝ) * z ^ k)
  let D' : ℝ := (r : ℝ) * ((T : ℝ) * z ^ (T - 1))
  have hDpos : 0 < D z := by
    dsimp [D]
    have hl' : 0 < (l : ℝ) := by exact_mod_cast hl
    positivity
  have hN : HasDerivAt N N' z := by
    dsimp [N, N']
    have hkplus : k + 1 - 1 = k := by omega
    convert (((hasDerivAt_pow k z).const_mul (a : ℝ)).add
      ((hasDerivAt_pow (k + 1) z).const_mul (b : ℝ))) using 1
    rw [hkplus]
  have hD : HasDerivAt D D' z := by
    dsimp [D, D']
    convert (hasDerivAt_const z (l : ℝ)).add
      ((hasDerivAt_pow T z).const_mul (r : ℝ)) using 1
    ring
  have hQ : HasDerivAt (ghScalarQuotient T k l r a b)
      ((N' * D z - N z * D') / (D z) ^ 2) z := by
    change HasDerivAt (fun w : ℝ => N w / D w)
      ((N' * D z - N z * D') / (D z) ^ 2) z
    exact hN.fun_div hD (ne_of_gt hDpos)
  have hLocal : IsLocalMax (ghScalarQuotient T k l r a b) z := by
    have hGlobal : IsMaxOn (ghScalarQuotient T k l r a b) (Set.Ioi 0) z := by
      intro w hw
      exact hmax w hw
    exact hGlobal.isLocalMax (Ioi_mem_nhds hz)
  have hzero := hLocal.hasDerivAt_eq_zero hQ
  have hnum : N' * D z - N z * D' = 0 := by
    apply (div_eq_zero_iff).mp at hzero
    exact hzero.resolve_right (pow_ne_zero 2 (ne_of_gt hDpos))
  have hid := gh_derivative_numerator_identity T k l r a b z
  dsimp [N, N', D, D'] at hnum
  rw [hnum, mul_zero] at hid
  exact (mul_eq_zero.mp hid.symm).resolve_left (pow_ne_zero k (ne_of_gt hz))

/-- The real two-layer CP certificate supplies existence of a scalar maximum;
the derivative equation and positive-root uniqueness make it unique. -/
theorem gh_scalar_unique_maximizer (T k l r a b : ℕ)
    (hT : 2 ≤ T) (hk : k < T) (hl : 0 < l) (hr : 0 < r)
    (ha : 0 < a) (hOne : 0 < ghStationarity T k l r a b 1) :
    ∃! z : ℝ, 0 < z ∧
      ∀ w : ℝ, 0 < w →
        ghScalarQuotient T k l r a b w ≤ ghScalarQuotient T k l r a b z := by
  obtain ⟨z, hz1, hroot⟩ :=
    gh_root_exists_gt_one T k l r a b hT hk hl hr ha hOne
  have hz : 0 < z := lt_trans zero_lt_one hz1
  obtain ⟨high, hhigh, hlow⟩ :=
    exists_high_partition (m := l + r) (r := r) (by omega : r ≤ l + r)
  have hm : 0 < l + r := by omega
  have hlhigh : 0 < lowSize high := by rw [hlow]; unfold DegreeSix.GeneralPopulation.IG.lowSize; omega
  have hrhigh : 0 < highSize high := by rw [hhigh]; exact hr
  have hstationary : (lowSize high : ℝ) *
      ((k : ℝ) * (a : ℝ) + ((k : ℝ) + 1) * (b : ℝ) * z) =
      (highSize high : ℝ) * z ^ T *
        (((T : ℝ) - (k : ℝ)) * (a : ℝ) +
          ((T : ℝ) - (k : ℝ) - 1) * (b : ℝ) * z) := by
    rw [hlow, hhigh]
    have hlow' : DegreeSix.GeneralPopulation.IG.lowSize (l + r) r = l := by
      unfold DegreeSix.GeneralPopulation.IG.lowSize
      omega
    rw [hlow']
    unfold ghStationarity at hroot
    linarith
  obtain ⟨A, _, _, _, _, _, hmax⟩ :=
    exists_gh_reference_norm (m := l + r) (T := T) hm (by omega : 0 < T)
      high hlhigh hrhigh k hk a b hz hstationary
  have hmax' : ∀ w : ℝ, 0 < w →
      ghScalarQuotient T k l r a b w ≤ ghScalarQuotient T k l r a b z := by
    intro w hw
    have hlow' : DegreeSix.GeneralPopulation.IG.lowSize (l + r) r = l := by
      unfold DegreeSix.GeneralPopulation.IG.lowSize
      omega
    simpa only [ghScalarQuotient, hhigh, hlow, hlow'] using hmax w hw
  refine ⟨z, ⟨hz, hmax'⟩, ?_⟩
  intro y hy
  exact (gh_root_unique_positive T k l r a b hT hk hl hr ha
    (x := z) (y := y) hz hy.1 hroot
      (gh_scalar_maximizer_stationary T k l r a b y hl hy.1 hy.2)).symm

/-- The exact finite GH layer masses furnish a unique positive scalar
maximizer for every `q ≥ 1`. In particular the upper mass may vanish. -/
theorem finite_gh_unique_scalar_maximizer {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    ∃! z : ℝ, 0 < z ∧
      ∀ w : ℝ, 0 < w →
        ghScalarQuotient T (finiteGHK m T r q) (m - r) r
          (finiteGHA m T r q) (finiteGHB m T r q) w ≤
        ghScalarQuotient T (finiteGHK m T r q) (m - r) r
          (finiteGHA m T r q) (finiteGHB m T r q) z := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hk : finiteGHK m T r q < T :=
    finite_gh_k_lt hT0 hm0 hrm hq0
  have hl : 0 < m - r := by omega
  have ha : 0 < finiteGHA m T r q := finite_gh_a_pos hm0 hq0
  have hOne : 0 < ghStationarity T (finiteGHK m T r q)
      (m - r) r (finiteGHA m T r q) (finiteGHB m T r q) 1 := by
    have hvalue := finite_gh_stationarity_one (T := T) hm0 hq0 hrm
    have hlow : DegreeSix.GeneralPopulation.IG.lowSize m r = m - r := rfl
    rw [hlow] at hvalue
    rw [hvalue]
    exact mul_pos (mul_pos (by exact_mod_cast hT0)
      (by exact_mod_cast hl)) (by exact_mod_cast hr)
  exact gh_scalar_unique_maximizer T (finiteGHK m T r q) (m - r) r
    (finiteGHA m T r q) (finiteGHB m T r q) hT hk hl hr ha hOne

end DegreeSix.GeneralTensor
