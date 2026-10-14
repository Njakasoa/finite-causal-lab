import DegreeSix.GeneralTensorGHRootEstimates
import DegreeSix.GeneralTensorEventualCentrality
import DegreeSix.GeneralTensorEventualBalance

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- The uniform scalar test gives the mean-mass lower bound on the actual
relaxed minimum, with no asymptotic assertion. -/
theorem finite_gh_relaxed_minimum_ge_mean {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m) :
    (q : ℝ)+(r : ℝ)/(m : ℝ) ≤ relaxedMinimum m T q r := by
  obtain ⟨z,A,_,_,heq,_,_,_,hmax⟩ := finite_gh_relaxed_minimum hm hT hq hr hrm
  have hm0 : 0 < m := by omega
  have hsum := finite_gh_mass_sum (T := T) (r := r) hm0 (by omega : 0 < q)
  have hcast : finiteGHScalar m T r q 1 =
      ((m*q+r : ℕ) : ℝ)/(m : ℝ) := by
    simp only [finiteGHScalar, one_pow, mul_one]
    rw [← Nat.cast_add, hsum, finiteGHN, ← Nat.cast_add, Nat.sub_add_cancel hrm.le]
  have hmean : ((m*q+r : ℕ) : ℝ)/(m : ℝ)=(q : ℝ)+(r : ℝ)/(m : ℝ) := by
    push_cast
    field_simp
  rw [← hmean, ← hcast, heq]
  exact hmax 1 (by norm_num)

/-- A bounded positive root has a denominator bounded only by the format. -/
theorem finite_gh_denominator_le_format {m T r : ℕ} (hrm : r ≤ m)
    {z : ℝ} (hz : 1 < z) (hz2 : z ≤ 2) :
    ((m-r : ℕ) : ℝ)+(r : ℝ)*z^T ≤ (m : ℝ)*(2 : ℝ)^T := by
  have hp : z^T ≤ (2 : ℝ)^T := by gcongr
  have h2 : 1 ≤ (2 : ℝ)^T := one_le_pow₀ (by norm_num)
  have hlow : (((m-r : ℕ) : ℝ)) ≤ ((m-r : ℕ) : ℝ)*(2 : ℝ)^T := by
    nlinarith [mul_nonneg (Nat.cast_nonneg (m-r)) (sub_nonneg.mpr h2)]
  have hhigh := mul_le_mul_of_nonneg_left hp (Nat.cast_nonneg r : (0 : ℝ) ≤ r)
  rw [Nat.cast_sub hrm] at hlow ⊢
  nlinarith

/-- At explicit numerical thresholds, all near minimizers in the full
natural-entry domain have balanced margins and exact central layer masses.
Neither groups, support nor balance are assumptions on the initial tensor. -/
theorem finite_gh_near_minimizer_structure_at_threshold {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (hA : A ∈ integerDomain m T q r)
    {C ε c : ℝ} (hC : 0 ≤ C) (hε : 0 < ε)
    (hεlo : ε ≤ (r : ℝ)/(m : ℝ))
    (hεhi : (r : ℝ)/(m : ℝ)+
      ((T : ℝ)+2*(T : ℝ)^2*(2 : ℝ)^T)/(q : ℝ) ≤ 1-ε)
    (hc : 0 < c) (hcB : c < 1/((m : ℝ)*(2 : ℝ)^T)) (hcsmall : c ≤ 1/2)
    (hccurv : (4 : ℝ)^(T+1)*c ≤ 1/2)
    (hcost : 2*(4 : ℝ)^(T+1)*c ≤ (ε/((m : ℝ)*(2 : ℝ)^T))/4)
    (hlargeRoot : ((m : ℝ)*(2 : ℝ)^T)*C <
      (1/(((T : ℝ)+1)*(2 : ℝ)^T))^2*(q : ℝ))
    (hlargeGradient : 4*C < (ε/((m : ℝ)*(2 : ℝ)^T))*c*(q : ℝ)^2)
    (hgap : norm (integerToReal A)-relaxedMinimum m T q r ≤ C/(q : ℝ)^3) :
    ∃ high : Fin T → Fin m → Bool,
      (∀ t, highSize (high t)=r) ∧
      (∀ t i, margin (integerToReal A) t i=
        if high t i=true then (q : ℝ)+1 else (q : ℝ)) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
        rowHighCount high e ≠ finiteGHK m T r q+1 → A e=0) ∧
      rowLayerMass (integerToReal A) high (finiteGHK m T r q)=(finiteGHA m T r q : ℝ) ∧
      rowLayerMass (integerToReal A) high (finiteGHK m T r q+1)=(finiteGHB m T r q : ℝ) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hqreal : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq
  have hqpos : (0 : ℝ) < (q : ℝ) := by linarith
  have hmass : mass (integerToReal A)=((m*q+r : ℕ) : ℝ) := by
    rw [integer_to_real_mass]
    exact_mod_cast hA
  obtain ⟨high,hh,hrows⟩ := exists_row_high_groups hrm.le (integerToReal A)
    (fun t i => ⟨naturalMargin A t i, integer_to_real_margin A t i⟩) hmass
  obtain ⟨z,hz,_,hvalue,hupper,hlower,hLambdaUpper⟩ :=
    finite_gh_quantitative_root hm hT hq hr hrm
  have hz2 : z ≤ 2 := by
    have hinv : 1/(q : ℝ) ≤ 1 := (div_le_iff₀ hqpos).2 (by linarith)
    linarith
  have hden := finite_gh_denominator_le_format (T := T) hrm.le hz hz2
  have hcroot : 0 < 1/(((T : ℝ)+1)*(2 : ℝ)^T) := by positivity
  have hcroot1 : 1/(((T : ℝ)+1)*(2 : ℝ)^T) ≤ 1 := by
    have hp : 1 ≤ (2 : ℝ)^T := one_le_pow₀ (by norm_num)
    apply (div_le_iff₀ (by positivity : 0 < ((T : ℝ)+1)*(2 : ℝ)^T)).2
    nlinarith [(Nat.cast_nonneg T : (0 : ℝ) ≤ (T : ℝ))]
  have hab : mass (integerToReal A)=
      (finiteGHA m T r q : ℝ)+(finiteGHB m T r q : ℝ) := by
    rw [hmass]
    have h := finite_gh_mass_sum (T := T) (r := r) hm0 hq0
    unfold finiteGHN at h
    exact_mod_cast h.symm
  have hinc : (finiteGHK m T r q : ℝ)*(finiteGHA m T r q : ℝ)+
      ((finiteGHK m T r q : ℝ)+1)*(finiteGHB m T r q : ℝ)=
      (T : ℝ)*(finiteGHH r q : ℝ) := by
    exact_mod_cast finite_gh_high_incidence (T := T) (r := r) hm0 hq0
  have hscalarGap : norm (integerToReal A)-
      ((finiteGHA m T r q : ℝ)*z^(finiteGHK m T r q)+
        (finiteGHB m T r q : ℝ)*z^(finiteGHK m T r q+1))/
        (((m-r : ℕ) : ℝ)+(r : ℝ)*z^T) ≤ C/(q : ℝ)^3 := by
    simpa only [hvalue, finiteGHScalar] using hgap
  obtain ⟨hrowsExact,hsupport⟩ := integer_inverse_cube_centrality hm0 hT0 hrm.le
    A high hh (finiteGHK m T r q) (finiteGHH r q)
    (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
    hab hinc hrows hqreal hcroot hcroot1 hC hz hlower hden hscalarGap hlargeRoot
  have hsupportR : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → integerToReal A e=0 := by
    intro e he he1
    simp only [integerToReal, hsupport e he he1, Nat.cast_zero]
  obtain ⟨ha,hb⟩ := finite_gh_row_layer_masses_of_support hm0 hT0 hq0
    (integerToReal A) high hsupportR hmass hrowsExact
  have heval : evaluate (integerToReal A) (rowScalarPotential high z)=
      relaxedMinimum m T q r := by
    rw [evaluate_row_scalar hm0 hT0 hrm.le _ high hh (by linarith),
      row_two_layer_numerator _ high (finiteGHK m T r q) hsupportR z,ha,hb,hvalue]
    rfl
  have hRlo : (q : ℝ)+ε ≤ evaluate (integerToReal A) (rowScalarPotential high z) := by
    rw [heval]
    have hmean := finite_gh_relaxed_minimum_ge_mean hm hT hq hr hrm
    linarith
  have hRhi : evaluate (integerToReal A) (rowScalarPotential high z) ≤ (q : ℝ)+1-ε := by
    rw [heval]
    linarith
  have hbalance := central_inverse_cube_margin_balance hm0 hT0 hq hrm A hA high hh
    (finiteGHK m T r q) (finite_gh_k_lt hT0 hm0 hrm hq0) hsupport hrowsExact
    hz hε hden hRlo hRhi hc hcB hcsmall hccurv hcost
    (by simpa only [heval] using hgap) hlargeGradient
  exact ⟨high,hh,hbalance,hsupport,ha,hb⟩

/-- For fixed format and every fixed nonnegative gap constant, all natural
tensors within C/q^3 of the real minimum eventually have the exact balanced
two-layer structure. This does not assert that an integer minimizer has
that gap: the independent construction theorem must supply it. -/
theorem finite_gh_eventual_near_minimizers {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (C : ℝ) (hC : 0 ≤ C) :
    ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
      norm (integerToReal A)-relaxedMinimum m T q r ≤ C/(q : ℝ)^3 →
      ∃ high : Fin T → Fin m → Bool,
        (∀ t, highSize (high t)=r) ∧
        (∀ t i, margin (integerToReal A) t i=
          if high t i=true then (q : ℝ)+1 else (q : ℝ)) ∧
        (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
          rowHighCount high e ≠ finiteGHK m T r q+1 → A e=0) ∧
        rowLayerMass (integerToReal A) high (finiteGHK m T r q)=(finiteGHA m T r q : ℝ) ∧
        rowLayerMass (integerToReal A) high (finiteGHK m T r q+1)=(finiteGHB m T r q : ℝ) := by
  let ρ : ℝ := (r : ℝ)/(m : ℝ)
  let ε : ℝ := min ρ (1-ρ)/2
  let B : ℝ := (m : ℝ)*(2 : ℝ)^T
  let d : ℝ := 1/(((T : ℝ)+1)*(2 : ℝ)^T)
  let K : ℝ := (T : ℝ)+2*(T : ℝ)^2*(2 : ℝ)^T
  have hm0 : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
  have hr0 : (0 : ℝ) < (r : ℝ) := by exact_mod_cast hr
  have hρ0 : 0 < ρ := div_pos hr0 hm0
  have hρ1 : ρ < 1 := by
    apply (div_lt_one hm0).2
    exact_mod_cast hrm
  have hε : 0 < ε := by dsimp [ε]; positivity
  have hεlo : ε ≤ ρ := by
    have he := min_le_left ρ (1-ρ)
    dsimp [ε]
    nlinarith
  have hεhi : ρ+2*ε ≤ 1 := by
    have he := min_le_right ρ (1-ρ)
    dsimp [ε]
    linarith
  have hB : 0 < B := by dsimp [B]; positivity
  have hd : 0 < d := by dsimp [d]; positivity
  obtain ⟨c,hc,hcB,hcsmall,hccurv,hcost⟩ :=
    exists_uniform_tangent_step T (div_pos zero_lt_one hB) (div_pos hε hB)
  obtain ⟨NR,hNR,hrootThreshold⟩ := exists_inverse_cube_threshold (C := C) (B := B) hd
  obtain ⟨NL,hNL⟩ := exists_nat_gt (K/ε)
  obtain ⟨NG,hNG⟩ := exists_nat_gt (4*C/((ε/B)*c))
  let Q : ℕ := max NR (max (NL+1) (NG+1))
  refine ⟨Q, le_trans hNR (le_max_left _ _), ?_⟩
  intro q hq A hA hgap
  have hqNR : NR ≤ q := le_trans (le_max_left _ _) hq
  have hqNL : NL+1 ≤ q := le_trans (le_trans (le_max_left _ _) (le_max_right _ _)) hq
  have hqNG : NG+1 ≤ q := le_trans (le_trans (le_max_right _ _) (le_max_right _ _)) hq
  have hq1 : 1 ≤ q := le_trans hNR hqNR
  have hq0 : (0 : ℝ) < (q : ℝ) := by exact_mod_cast (show 0 < q by omega)
  have hqreal : (1 : ℝ) ≤ (q : ℝ) := by exact_mod_cast hq1
  have hKq : K/(q : ℝ) ≤ ε := by
    have hNq : (NL : ℝ) < (q : ℝ) := by exact_mod_cast (show NL < q by omega)
    have hbound := (div_lt_iff₀ hε).mp (lt_trans hNL hNq)
    apply (div_le_iff₀ hq0).2
    linarith
  have hscalarUpper : ρ+K/(q : ℝ) ≤ 1-ε := by linarith
  have hgc : 0 < (ε/B)*c := mul_pos (div_pos hε hB) hc
  have hgradientThreshold : 4*C < (ε/B)*c*(q : ℝ)^2 := by
    have hNq : (NG : ℝ) < (q : ℝ) := by exact_mod_cast (show NG < q by omega)
    have hbound := (div_lt_iff₀ hgc).mp (lt_trans hNG hNq)
    have hquad : (q : ℝ) ≤ (q : ℝ)^2 := by nlinarith
    have hmul := mul_le_mul_of_nonneg_left hquad hgc.le
    nlinarith
  exact finite_gh_near_minimizer_structure_at_threshold hm hT hq1 hr hrm A hA
    hC hε hεlo hscalarUpper hc hcB hcsmall hccurv hcost
    (hrootThreshold q hqNR) hgradientThreshold hgap

/-- Once the independent integer upper bound is supplied, the preceding
theorem applies to every genuine integer minimizer. The upper-bound
construction is deliberately an explicit separate premise here. -/
theorem finite_gh_eventual_integer_minimizers_of_upper_bound {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (C : ℝ) (hC : 0 ≤ C) (Q0 : ℕ)
    (hupper : ∀ q : ℕ, Q0 ≤ q →
      integerMinimum m T q r-relaxedMinimum m T q r ≤ C/(q : ℝ)^3) :
    ∃ Q : ℕ, 1 ≤ Q ∧ ∀ q : ℕ, Q ≤ q →
      ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
      norm (integerToReal A)=integerMinimum m T q r →
      ∃ high : Fin T → Fin m → Bool,
        (∀ t, highSize (high t)=r) ∧
        (∀ t i, margin (integerToReal A) t i=
          if high t i=true then (q : ℝ)+1 else (q : ℝ)) ∧
        (∀ e, rowHighCount high e ≠ finiteGHK m T r q →
          rowHighCount high e ≠ finiteGHK m T r q+1 → A e=0) ∧
        rowLayerMass (integerToReal A) high (finiteGHK m T r q)=(finiteGHA m T r q : ℝ) ∧
        rowLayerMass (integerToReal A) high (finiteGHK m T r q+1)=(finiteGHB m T r q : ℝ) := by
  obtain ⟨Q1,hQ1,hnear⟩ := finite_gh_eventual_near_minimizers hm hT hr hrm C hC
  refine ⟨max Q0 Q1, le_trans hQ1 (le_max_right _ _), ?_⟩
  intro q hq A hA hmin
  apply hnear q (le_trans (le_max_right _ _) hq) A hA
  rw [hmin]
  exact hupper q (le_trans (le_max_left _ _) hq)

end DegreeSix.GeneralTensor
