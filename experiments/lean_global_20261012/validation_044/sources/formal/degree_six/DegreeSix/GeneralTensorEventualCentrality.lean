import DegreeSix.GeneralTensorQuantitativeChord
import DegreeSix.GeneralTensorGHMinimizers

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- An inverse-cube objective error is below both integer defect costs.
The constants and the large-q inequality are explicit; no tensor structure
or differentiability is part of this elementary estimate. -/
theorem inverse_cube_small_defect {q c C B D V δ : ℝ}
    (hq : 1 ≤ q) (hc : 0 < c) (hc1 : c ≤ 1)
    (hC : 0 ≤ C) (hD : 0 ≤ D) (hDB : D ≤ B)
    (hδ : c ≤ q*δ) (hV : V ≤ C/q^3)
    (hlarge : B*C < c^2*q) :
    D*V < δ ∧ D*V < δ^2 := by
  have hq0 : 0 < q := by linarith
  have hq3 : 0 < q^3 := pow_pos hq0 _
  have hδ0 : 0 ≤ δ := by nlinarith
  have hupper : D*V ≤ B*C/q^3 := by
    calc
      D*V ≤ D*(C/q^3) := mul_le_mul_of_nonneg_left hV hD
      _ ≤ B*(C/q^3) := mul_le_mul_of_nonneg_right hDB (by positivity)
      _ = B*C/q^3 := by ring
  have hsq : c^2 ≤ (q*δ)^2 := by nlinarith
  have hsqmul := mul_le_mul_of_nonneg_right hsq hq0.le
  have hsecond : B*C/q^3 < δ^2 := by
    apply (div_lt_iff₀ hq3).2
    nlinarith only [hlarge, hsqmul]
  have hcm : c^2*q ≤ c*q^2 := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hc1) (mul_nonneg hc.le hq0.le),
      mul_nonneg (sub_nonneg.mpr hq) (mul_nonneg hc.le hq0.le)]
  have hδmul := mul_le_mul_of_nonneg_right hδ (sq_nonneg q)
  have hfirst : B*C/q^3 < δ := by
    apply (div_lt_iff₀ hq3).2
    nlinarith only [hlarge, hcm, hδmul]
  exact ⟨lt_of_le_of_lt hupper hfirst, lt_of_le_of_lt hupper hsecond⟩

/-- The fixed-format threshold in the preceding estimate exists as a
natural number. This is a genuine eventually-for-all-q quantifier. -/
theorem exists_inverse_cube_threshold {c C B : ℝ} (hc : 0 < c) :
    ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → B*C < c^2*(q : ℝ) := by
  obtain ⟨N, hN⟩ := exists_nat_gt (B*C/c^2)
  refine ⟨N+1, by omega, ?_⟩
  intro q hq
  have hNq : (N : ℝ) < (q : ℝ) := by exact_mod_cast (show N < q by omega)
  have hc2 : 0 < c^2 := sq_pos_of_pos hc
  have hdiv : B*C/c^2 < (q : ℝ) := lt_trans hN hNq
  simpa only [mul_comm] using (div_lt_iff₀ hc2).mp hdiv

/-- A natural tensor with an inverse-cube norm gap already has exact high
group masses and central support once the root separation and denominator
bounds are supplied. Balance of individual margins is not a premise or
conclusion of this centrality lemma. -/
theorem integer_inverse_cube_centrality {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (A : IntegerTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (k H : ℕ) (a b : ℝ) (hab : mass (integerToReal A) = a+b)
    (hinc : (k : ℝ)*a+((k : ℝ)+1)*b=(T : ℝ)*(H : ℝ))
    (hrows : ∀ t, (H : ℝ) ≤ rowHighGroupMass (integerToReal A) high t)
    {q c C B z : ℝ} (hq : 1 ≤ q) (hc : 0 < c) (hc1 : c ≤ 1)
    (hC : 0 ≤ C) (hz : 1 < z)
    (hrootSeparation : c ≤ q*(z-1))
    (hdenominator : ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T ≤ B)
    (hgap : norm (integerToReal A) -
      (a*z^k+b*z^(k+1))/(((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) ≤ C/q^3)
    (hlarge : B*C < c^2*q) :
    (∀ t, rowHighGroupMass (integerToReal A) high t=(H : ℝ)) ∧
      (∀ e, rowHighCount high e ≠ k → rowHighCount high e ≠ k+1 → A e=0) := by
  have hD : 0 ≤ ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T := by positivity
  have hsmall := inverse_cube_small_defect hq hc hc1 hC hD
    hdenominator hrootSeparation hgap hlarge
  have hpow : 1 ≤ z^k := one_le_pow₀ hz.le
  have hstep : z-1 ≤ z^(k+1)-z^k := by
    rw [pow_succ]
    nlinarith [mul_nonneg (sub_nonneg.mpr hpow) (by linarith : 0 ≤ z-1)]
  exact integer_small_scalar_defect_structure hm hT hrm A high hh k H a b
    hab hinc hrows hz (lt_of_lt_of_le hsmall.1 hstep) hsmall.2

end DegreeSix.GeneralTensor
