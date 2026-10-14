import DegreeSix.GeneralTensorWrongMarginGap
import DegreeSix.GeneralTensorGHIntegerDomain

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- Exact group masses turn the two one-sided coordinate bounds into
individual balance. This statement does not use stationarity. -/
theorem margin_bounds_force_balance {m T r q : ℕ} (hrm : r < m)
    (A : RealTensor m T) (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t)=r)
    (hmass : mass A=((m*q+r : ℕ) : ℝ))
    (hhighsum : ∀ t, (∑ i, if high t i=true then margin A t i else 0)=
      (finiteGHH r q : ℝ))
    (hlowle : ∀ t i, high t i ≠ true → margin A t i ≤ (q : ℝ))
    (hhighge : ∀ t i, high t i=true → (q : ℝ)+1 ≤ margin A t i) :
    ∀ t i, margin A t i=if high t i=true then (q : ℝ)+1 else (q : ℝ) := by
  have hhighconst (t : Fin T) :
      (∑ i : Fin m, if high t i = true then (q : ℝ) + 1 else 0) =
        (finiteGHH r q : ℝ) := by
    calc
      _ = (highSize (high t) : ℝ) * ((q : ℝ) + 1) := by
        simp [highSize, Finset.sum_ite, Finset.sum_const, nsmul_eq_mul]
        ring
      _ = (finiteGHH r q : ℝ) := by
        rw [hh t]
        simp only [finiteGHH, Nat.cast_mul, Nat.cast_add, Nat.cast_one]
  have hlowconst (t : Fin T) :
      (∑ i : Fin m, if high t i = true then 0 else (q : ℝ)) =
        ((m - r : ℕ) : ℝ) * (q : ℝ) := by
    have hlowcount : lowSize (high t) = m - r := by
      have hcount := low_high_sizes (high t)
      rw [hh t] at hcount
      omega
    calc
      _ = (lowSize (high t) : ℝ) * (q : ℝ) := by
        simp [lowSize, Finset.sum_ite, Finset.sum_const, nsmul_eq_mul]
      _ = _ := by rw [hlowcount]
  have hlowsum (t : Fin T) :
      (∑ i : Fin m, if high t i = true then 0 else margin A t i) =
        ((m - r : ℕ) : ℝ) * (q : ℝ) := by
    have hsplit : mass A =
        (∑ i : Fin m, if high t i = true then margin A t i else 0) +
          (∑ i : Fin m, if high t i = true then 0 else margin A t i) := by
      rw [← sum_margins A t, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro i _
      by_cases hi : high t i = true <;> simp [hi]
    have hmassreal : mass A =
        (m : ℝ) * (q : ℝ) + (r : ℝ) := by
      rw [hmass]
      push_cast
      ring
    have hHreal : (finiteGHH r q : ℝ) =
        (r : ℝ) * ((q : ℝ) + 1) := by
      simp [finiteGHH, Nat.cast_mul, Nat.cast_add]
    have hml : (m : ℝ) = ((m - r : ℕ) : ℝ) + (r : ℝ) := by
      exact_mod_cast (Nat.sub_add_cancel hrm.le).symm
    rw [hhighsum t] at hsplit
    nlinarith only [hsplit, hmassreal, hHreal, hml]
  intro t i
  by_cases hi : high t i = true
  · have hpoint (j : Fin m) :
        (if high t j = true then (q : ℝ) + 1 else 0) ≤
          (if high t j = true then margin A t j else 0) := by
      by_cases hj : high t j = true
      · simpa [hj] using hhighge t j hj
      · simp [hj]
    have heqsum :
        (∑ j : Fin m, if high t j = true then (q : ℝ) + 1 else 0) =
          (∑ j : Fin m, if high t j = true then margin A t j else 0) :=
      (hhighconst t).trans (hhighsum t).symm
    have heq := (Finset.sum_eq_sum_iff_of_le
      (s := (Finset.univ : Finset (Fin m)))
      (fun j _ => hpoint j)).1 heqsum i (Finset.mem_univ _)
    simpa [hi] using heq.symm
  · have hpoint (j : Fin m) :
        (if high t j = true then 0 else margin A t j) ≤
          (if high t j = true then 0 else (q : ℝ)) := by
      by_cases hj : high t j = true
      · simp [hj]
      · simpa [hj] using hlowle t j hj
    have heqsum :
        (∑ j : Fin m, if high t j = true then 0 else margin A t j) =
          (∑ j : Fin m, if high t j = true then 0 else (q : ℝ)) :=
      (hlowsum t).trans (hlowconst t).symm
    have heq := (Finset.sum_eq_sum_iff_of_le
      (s := (Finset.univ : Finset (Fin m)))
      (fun j _ => hpoint j)).1 heqsum i (Finset.mem_univ _)
    simpa [hi] using heq

/-- An explicit denominator bound keeps every scalar amplitude uniformly
positive, independently of which high group was chosen in each mode. -/
theorem row_scalar_coordinate_lower {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hrm : r ≤ m)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t)=r)
    {z B : ℝ} (hz : 1 < z)
    (hden : ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T ≤ B)
    (t : Fin T) (i : Fin m) :
    1/B ≤ rowScalarPotential high z t i := by
  let D : ℝ := ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T
  let x := rowScalarPotential high z
  have hz0 : 0 < z := by linarith
  have hD : 0 < D := by
    dsimp [D]
    rw [← row_scalar_denominator hrm high hh z ⟨0,hT⟩]
    exact scalar_denominator_pos hm _ hz0
  have hB : 0 < B := lt_of_lt_of_le hD hden
  have hx := row_scalar_mem hm hT high hz0
  have hp := row_scalar_potential_pow hm hT hrm high hh hz0 t i
  have hnum : 1 ≤ (if high t i=true then z^T else (1 : ℝ)) := by
    split_ifs <;> simp [one_le_pow₀ hz.le]
  have hpge : 1/D ≤ (x t i)^T := by
    rw [hp]
    exact div_le_div_of_nonneg_right hnum hD.le
  have hpow : (x t i)^T ≤ x t i := by
    have hsmall : (x t i)^(T-1) ≤ 1 :=
      pow_le_one₀ (hx.1 t i) (unit_coordinate_bounds hT hx t i).2
    have heq : (x t i)^T=x t i*(x t i)^(T-1) := by
      rw [← pow_succ', Nat.sub_add_cancel hT]
    rw [heq]
    nlinarith [mul_le_mul_of_nonneg_left hsmall (hx.1 t i)]
  have hdiv : 1/B ≤ 1/D := by
    apply (div_le_div_iff₀ hB hD).2
    simpa using hden
  exact hdiv.trans (hpge.trans hpow)

/-- Positive format-dependent parameters permit an actual admissible
step for both signs of the coordinate derivative. -/
theorem exists_uniform_tangent_step (T : ℕ) {η g : ℝ}
    (hη : 0 < η) (hg : 0 < g) :
    ∃ c : ℝ, 0 < c ∧ c < η ∧ c ≤ 1/2 ∧
      (4 : ℝ)^(T+1)*c ≤ 1/2 ∧
      2*(4 : ℝ)^(T+1)*c ≤ g/4 := by
  let K : ℝ := (4 : ℝ)^(T+1)
  let c : ℝ := min (η/2) (min (1/(2*K)) (g/(8*K)))
  have hK : 0 < K := by positivity
  have hK1 : 1 ≤ K := one_le_pow₀ (by norm_num)
  have hc : 0 < c := by dsimp [c]; positivity
  have hcη : c ≤ η/2 := min_le_left _ _
  have hcK : c ≤ 1/(2*K) := (min_le_right _ _).trans (min_le_left _ _)
  have hcg : c ≤ g/(8*K) := (min_le_right _ _).trans (min_le_right _ _)
  have hcurv : K*c ≤ 1/2 := by
    have h := (le_div_iff₀ (by positivity : 0 < 2*K)).mp hcK
    nlinarith
  have hcost : 2*K*c ≤ g/4 := by
    have h := (le_div_iff₀ (by positivity : 0 < 8*K)).mp hcg
    nlinarith
  refine ⟨c, hc, by linarith, ?_, hcurv, hcost⟩
  nlinarith [mul_nonneg (sub_nonneg.mpr hK1) hc.le]

/-- A true inverse-cube gap is incompatible with the uniform inverse-q
gain supplied by an actual normalized-coordinate perturbation. -/
theorem inverse_cube_gap_excludes_tangent {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (x : Potential m T) (hx : x ∈ unitDomain m T)
    (q : ℕ) (hq : 1 ≤ q) (C g c : ℝ)
    (hg : 0 < g) (hc : 0 < c)
    (hcx : ∀ t i, c < x t i) (hcsmall : c ≤ 1/2)
    (hccurv : (4 : ℝ)^(T+1)*c ≤ 1/2)
    (hcost : 2*(4 : ℝ)^(T+1)*c ≤ g/4)
    (hF : evaluate A x ≤ 2*(q : ℝ))
    (hgap : norm A-evaluate A x ≤ C/(q : ℝ)^3)
    (hlarge : 4*C < g*c*(q : ℝ)^2) :
    ∀ t i, |modeSlope A x t i-evaluate A x*(x t i)^(T-1)| < g := by
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hsmall : C/(q : ℝ)^3 < g*c/(4*(q : ℝ)) := by
    apply (div_lt_iff₀ (pow_pos hq0 3)).2
    have heq : (g*c/(4*(q : ℝ)))*(q : ℝ)^3 = g*c*(q : ℝ)^2/4 := by
      field_simp
    rw [heq]
    linarith
  intro t i
  by_contra h
  have hgain := tangent_norm_gain_inv_q hm hT A hA x hx t i q hq
    2 g c hg hc (hcx t i) hcsmall hccurv hF hcost (le_of_not_gt h)
  linarith

/-- Every individual integer margin is balanced when a central near
minimizer has exact high-group sums and the stated quantitative thresholds.
The proof uses a genuine norm improvement, never stationarity of the test. -/
theorem central_inverse_cube_margin_balance {m T r q : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hq : 1 ≤ q) (hrm : r < m)
    (A : IntegerTensor m T) (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t)=r)
    (k : ℕ) (hk : k < T)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 → A e=0)
    (hrows : ∀ t, rowHighGroupMass (integerToReal A) high t=(finiteGHH r q : ℝ))
    {z ε B C c : ℝ} (hz : 1 < z) (hε : 0 < ε)
    (hden : ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T ≤ B)
    (hRlow : (q : ℝ)+ε ≤ evaluate (integerToReal A) (rowScalarPotential high z))
    (hRhigh : evaluate (integerToReal A) (rowScalarPotential high z) ≤ (q : ℝ)+1-ε)
    (hc : 0 < c) (hcB : c < 1/B) (hcsmall : c ≤ 1/2)
    (hccurv : (4 : ℝ)^(T+1)*c ≤ 1/2)
    (hcost : 2*(4 : ℝ)^(T+1)*c ≤ (ε/B)/4)
    (hgap : norm (integerToReal A)-
      evaluate (integerToReal A) (rowScalarPotential high z) ≤ C/(q : ℝ)^3)
    (hlarge : 4*C < (ε/B)*c*(q : ℝ)^2) :
    ∀ t i, margin (integerToReal A) t i =
      if high t i=true then (q : ℝ)+1 else (q : ℝ) := by
  let R := evaluate (integerToReal A) (rowScalarPotential high z)
  have hA0 : ∀ e, 0 ≤ integerToReal A e := fun e => Nat.cast_nonneg _
  have hsupportR : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k+1 → integerToReal A e=0 := by
    intro e he he1
    simp only [integerToReal, hsupport e he he1, Nat.cast_zero]
  have hD : 0 < ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T := by
    rw [← row_scalar_denominator hrm.le high hh z ⟨0,hT⟩]
    exact scalar_denominator_pos hm _ (by linarith)
  have hB : 0 < B := lt_of_lt_of_le hD hden
  have hqreal : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hF : R ≤ 2*(q : ℝ) := by dsimp [R]; linarith
  have hsmall := inverse_cube_gap_excludes_tangent hm hT (integerToReal A) hA0
    (rowScalarPotential high z) (row_scalar_mem hm hT high (by linarith))
    q hq C (ε/B) c (div_pos hε hB) hc
    (fun t i => lt_of_lt_of_le hcB (row_scalar_coordinate_lower hm hT hrm.le
      high hh hz hden t i)) hcsmall hccurv hcost hF hgap hlarge
  have hlow : ∀ t i, high t i ≠ true → margin (integerToReal A) t i ≤ (q : ℝ) := by
    intro t i hi
    by_contra h
    have hn : q < naturalMargin A t i := by
      have hh' := lt_of_not_ge h
      rw [integer_to_real_margin] at hh'
      exact_mod_cast hh'
    have hw : (q : ℝ)+1 ≤ margin (integerToReal A) t i := by
      rw [integer_to_real_margin]
      exact_mod_cast (show q+1 ≤ naturalMargin A t i by omega)
    have hbad := wrong_margin_tangent_gap hm hT hrm.le (integerToReal A) hA0
      high hh k hk hsupportR hz hε hden hRlow hRhigh t i (Or.inl ⟨hi,hw⟩)
    exact (not_lt_of_ge hbad) (hsmall t i)
  have hhigh : ∀ t i, high t i=true → (q : ℝ)+1 ≤ margin (integerToReal A) t i := by
    intro t i hi
    by_contra h
    have hn : naturalMargin A t i < q+1 := by
      have hh' := lt_of_not_ge h
      rw [integer_to_real_margin] at hh'
      exact_mod_cast hh'
    have hw : margin (integerToReal A) t i ≤ (q : ℝ) := by
      rw [integer_to_real_margin]
      exact_mod_cast (show naturalMargin A t i ≤ q by omega)
    have hbad := wrong_margin_tangent_gap hm hT hrm.le (integerToReal A) hA0
      high hh k hk hsupportR hz hε hden hRlow hRhigh t i (Or.inr ⟨hi,hw⟩)
    exact (not_lt_of_ge hbad) (hsmall t i)
  have hmass : mass (integerToReal A)=((m*q+r : ℕ) : ℝ) := by
    rw [integer_to_real_mass]
    exact_mod_cast hA
  exact margin_bounds_force_balance hrm (integerToReal A) high hh hmass hrows hlow hhigh

end DegreeSix.GeneralTensor
