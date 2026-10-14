import DegreeSix.GeneralTensorRowLayers
import DegreeSix.GeneralTensorGHMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

private theorem row_gh_low_algebra (TT K L H a b z u w : ℝ)
    (hTT : TT ≠ 0) (hL : L ≠ 0) (hD : L + H * w ≠ 0)
    (hstationary : L * (K * a + (K + 1) * b * z) =
      H * w * ((TT - K) * a + (TT - K - 1) * b * z)) :
    (((TT - K) * a / (TT * L)) * u +
      ((TT - K - 1) * b / (TT * L)) * (u * z)) / (L + H * w) =
      ((a * u + b * (u * z)) / (L + H * w)) * (1 / (L + H * w)) := by
  have hs := congrArg (fun v : ℝ => u * v) hstationary
  field_simp [hTT, hL, hD]
  nlinarith [hs]

private theorem row_gh_high_algebra (TT K L H a b z u w : ℝ)
    (hTT : TT ≠ 0) (hH : H ≠ 0) (hD : L + H * w ≠ 0)
    (hstationary : L * (K * a + (K + 1) * b * z) =
      H * w * ((TT - K) * a + (TT - K - 1) * b * z)) :
    ((K * a / (TT * H)) * u +
      ((K + 1) * b / (TT * H)) * (u * z)) / (L + H * w) =
      ((a * u + b * (u * z)) / (L + H * w)) * (w / (L + H * w)) := by
  have hs := congrArg (fun v : ℝ => u * v) hstationary
  field_simp [hTT, hH, hD]
  nlinarith [hs]

/-- Exact spectral certificate for a tensor with independently selected
high states in each mode. The four layer degrees and GH.4 give equality
for the genuine multilinear norm, including boundary competitors. -/
theorem row_two_layer_norm_eq_scalar {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r) (k : ℕ)
    (hsupport : ∀ e, rowHighCount high e ≠ k →
      rowHighCount high e ≠ k + 1 → A e = 0)
    (a b : ℝ) (ha : rowLayerMass A high k = a)
    (hb : rowLayerMass A high (k + 1) = b)
    (hlo0 : ∀ t i, high t i ≠ true →
      rowLayerMargin A high k t i =
        ((T : ℝ) - (k : ℝ)) * a /
          ((T : ℝ) * ((m - r : ℕ) : ℝ)))
    (hlo1 : ∀ t i, high t i ≠ true →
      rowLayerMargin A high (k + 1) t i =
        ((T : ℝ) - (k : ℝ) - 1) * b /
          ((T : ℝ) * ((m - r : ℕ) : ℝ)))
    (hhi0 : ∀ t i, high t i = true →
      rowLayerMargin A high k t i =
        (k : ℝ) * a / ((T : ℝ) * (r : ℝ)))
    (hhi1 : ∀ t i, high t i = true →
      rowLayerMargin A high (k + 1) t i =
        ((k : ℝ) + 1) * b / ((T : ℝ) * (r : ℝ)))
    {z : ℝ} (hz : 0 < z)
    (hstationary : ((m - r : ℕ) : ℝ) *
      ((k : ℝ) * a + ((k : ℝ) + 1) * b * z) =
        (r : ℝ) * z ^ T *
          (((T : ℝ) - (k : ℝ)) * a +
            ((T : ℝ) - (k : ℝ) - 1) * b * z)) :
    norm A = (a * z ^ k + b * z ^ (k + 1)) /
      (((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T) := by
  let D : ℝ := ((m - r : ℕ) : ℝ) + (r : ℝ) * z ^ T
  let R : ℝ := (a * z ^ k + b * z ^ (k + 1)) / D
  have hDpos : 0 < D := by
    dsimp [D]
    rw [← row_scalar_denominator hrm.le high hh z ⟨0, hT⟩]
    exact scalar_denominator_pos hm _ hz
  have hTne : (T : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hT
  have hlne : (((m - r : ℕ) : ℝ)) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (Nat.sub_pos_of_lt hrm)
  have hrne : (r : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hr
  have hzpow : z ^ (k + 1) = z ^ k * z := pow_succ z k
  have hR : ∀ t i,
      margin (weightedTensor A (rowScalarPotential high z)) t i ≤
        R * (rowScalarPotential high z t i) ^ T := by
    intro t i
    rw [row_weighted_margin_two_layers hm hT hrm.le A high hh k hsupport hz t i,
      row_scalar_potential_pow hm hT hrm.le high hh hz t i]
    by_cases hi : high t i = true
    · rw [hhi0 t i hi, hhi1 t i hi, ite_eq_left hi]
      have h := row_gh_high_algebra (T : ℝ) (k : ℝ)
        ((m - r : ℕ) : ℝ) (r : ℝ) a b z (z ^ k) (z ^ T)
        hTne hrne (ne_of_gt hDpos) hstationary
      simpa only [R, D, hzpow] using h.le
    · rw [hlo0 t i hi, hlo1 t i hi, ite_eq_right hi]
      have h := row_gh_low_algebra (T : ℝ) (k : ℝ)
        ((m - r : ℕ) : ℝ) (r : ℝ) a b z (z ^ k) (z ^ T)
        hTne hlne (ne_of_gt hDpos) hstationary
      simpa only [R, D, hzpow] using h.le
  have hvalue : evaluate A (rowScalarPotential high z) = R := by
    have he : evaluate A (rowScalarPotential high z) =
        (∑ e, A e * z ^ (rowHighCount high e)) / D := by
      unfold evaluate
      simp_rw [row_scalar_product hm hT hrm.le high hh hz, ← mul_div_assoc]
      exact (Finset.sum_div ..).symm
    rw [he, row_two_layer_numerator A high k hsupport z, ha, hb]
  exact weighted_norm_eq hm hT hA (rowScalarPotential high z)
    (row_scalar_potential_pos hm high hz)
    (row_scalar_mem hm hT high hz) R hR hvalue

/-- Balanced real marginals with a separate high set in each mode still
give the exact integer-margin relaxation mass and feasibility. -/
theorem row_two_level_margins_mem_relaxed {m T q r : ℕ}
    (hT : 0 < T) (hrm : r < m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hmargin : ∀ t i,
      margin A t i = if high t i = true then (q : ℝ) + 1 else (q : ℝ)) :
    A ∈ relaxedDomain m T q r := by
  apply (relaxed_iff_integer_margins m T q r A).mpr
  refine ⟨hA, ?_, ?_⟩
  · let t₀ : Fin T := ⟨0, hT⟩
    have hmarg := sum_margins A t₀
    have hsum :
        (∑ i : Fin m,
          if high t₀ i = true then (q : ℝ) + 1 else (q : ℝ)) =
          (highSize (high t₀) : ℝ) * ((q : ℝ) + 1) +
            (lowSize (high t₀) : ℝ) * (q : ℝ) := by
      simp [highSize, lowSize, Finset.sum_ite, Finset.sum_const,
        nsmul_eq_mul]
      ring
    have hlow : lowSize (high t₀) = m - r := by
      have hcard := low_high_sizes (high t₀)
      rw [hh t₀] at hcard
      omega
    simp_rw [hmargin] at hmarg
    rw [hsum, hh t₀, hlow] at hmarg
    rw [← hmarg]
    push_cast [Nat.cast_sub hrm.le]
    ring
  · intro t i
    by_cases hi : high t i = true
    · refine ⟨q + 1, ?_⟩
      simp [hmargin t i, hi]
    · refine ⟨q, ?_⟩
      simp [hmargin t i, hi]

/-- Sufficiency of the GH layer certificate for mode-dependent high groups.
It proves one relaxed minimizer, without classifying all minimizers. -/
theorem finite_gh_row_layer_certificate {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : RealTensor m T) (hA : ∀ e, 0 ≤ A e)
    (high : Fin T → Fin m → Bool)
    (hh : ∀ t, highSize (high t) = r)
    (hsupport : ∀ e,
      rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q + 1 → A e = 0)
    (ha : rowLayerMass A high (finiteGHK m T r q) =
      (finiteGHA m T r q : ℝ))
    (hb : rowLayerMass A high (finiteGHK m T r q + 1) =
      (finiteGHB m T r q : ℝ))
    (hlo0 : ∀ t i, high t i ≠ true →
      rowLayerMargin A high (finiteGHK m T r q) t i =
        ((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * ((m - r : ℕ) : ℝ)))
    (hlo1 : ∀ t i, high t i ≠ true →
      rowLayerMargin A high (finiteGHK m T r q + 1) t i =
        ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) * (finiteGHB m T r q : ℝ) /
          ((T : ℝ) * ((m - r : ℕ) : ℝ)))
    (hhi0 : ∀ t i, high t i = true →
      rowLayerMargin A high (finiteGHK m T r q) t i =
        (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ)))
    (hhi1 : ∀ t i, high t i = true →
      rowLayerMargin A high (finiteGHK m T r q + 1) t i =
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) /
          ((T : ℝ) * (r : ℝ)))
    (hmargin : ∀ t i,
      margin A t i = if high t i = true then (q : ℝ) + 1 else (q : ℝ)) :
    ∃ z : ℝ, 1 < z ∧
      ghStationarity T (finiteGHK m T r q) (m - r) r
        (finiteGHA m T r q) (finiteGHB m T r q) z = 0 ∧
      norm A = finiteGHScalar m T r q z ∧
      A ∈ relaxedDomain m T q r ∧
      IsMinOn norm (relaxedDomain m T q r) A ∧
      relaxedMinimum m T q r = norm A := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  obtain ⟨z, hz, hroot⟩ := finite_gh_root hm hT hq hr hrm
  have hstationary : ((m - r : ℕ) : ℝ) *
      ((finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
        ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) * z) =
        (r : ℝ) * z ^ T *
          (((T : ℝ) - (finiteGHK m T r q : ℝ)) * (finiteGHA m T r q : ℝ) +
            ((T : ℝ) - (finiteGHK m T r q : ℝ) - 1) *
              (finiteGHB m T r q : ℝ) * z) := by
    change ghStationarity T (finiteGHK m T r q) (m - r) r
      (finiteGHA m T r q) (finiteGHB m T r q) z = 0 at hroot
    exact sub_eq_zero.mp hroot
  have hnorm : norm A = finiteGHScalar m T r q z := by
    have h := row_two_layer_norm_eq_scalar hm0 hT0 hr hrm A hA high hh
      (finiteGHK m T r q) hsupport
      (finiteGHA m T r q : ℝ) (finiteGHB m T r q : ℝ)
      ha hb hlo0 hlo1 hhi0 hhi1 (lt_trans zero_lt_one hz) hstationary
    simpa only [finiteGHScalar] using h
  have hmem : A ∈ relaxedDomain m T q r :=
    row_two_level_margins_mem_relaxed hT0 hrm A hA high hh hmargin
  have hab : (finiteGHA m T r q : ℝ) + (finiteGHB m T r q : ℝ) =
      ((m * q + r : ℕ) : ℝ) := by
    have h := finite_gh_mass_sum (T := T) (r := r) hm0 hq0
    unfold finiteGHN at h
    exact_mod_cast h
  have hinc : (finiteGHK m T r q : ℝ) * (finiteGHA m T r q : ℝ) +
      ((finiteGHK m T r q : ℝ) + 1) * (finiteGHB m T r q : ℝ) =
        ((T * r * (q + 1) : ℕ) : ℝ) := by
    have h := finite_gh_high_incidence (T := T) (r := r) hm0 hq0
    unfold finiteGHH at h
    have h' : finiteGHK m T r q * finiteGHA m T r q +
        (finiteGHK m T r q + 1) * finiteGHB m T r q =
          T * r * (q + 1) := by simpa only [mul_assoc] using h
    exact_mod_cast h'
  have hmin : IsMinOn norm (relaxedDomain m T q r) A := by
    intro B hB
    obtain ⟨hB0, hBmass, hBint⟩ :=
      (relaxed_iff_integer_margins m T q r B).mp hB
    change norm A ≤ norm B
    rw [hnorm]
    exact integral_margins_scalar_lower hm0 hT0 hrm.le B hB0 hBint hBmass
      (finiteGHK m T r q) (finiteGHA m T r q : ℝ)
      (finiteGHB m T r q : ℝ) hab hinc hz.le
  have heq : relaxedMinimum m T q r = norm A := by
    obtain ⟨B, hB, _, hBvalue⟩ := relaxed_minimum_attained hm0 hT0
    exact le_antisymm (relaxed_minimum_le hm0 hT0 hmem)
      (by rw [hBvalue]; exact hmin hB)
  exact ⟨z, hz, hroot, hnorm, hmem, hmin, heq⟩

end DegreeSix.GeneralTensor
