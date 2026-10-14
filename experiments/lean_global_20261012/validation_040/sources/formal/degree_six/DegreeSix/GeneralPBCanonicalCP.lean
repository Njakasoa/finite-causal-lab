import DegreeSix.GeneralPBCanonicalProfile
import DegreeSix.GeneralCPProfiles
import DegreeSix.GeneralPBReturnCentered

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBCanonical
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG
open DegreeSix.GeneralCP

/-- The typed side of an actual four-category canonical profile. -/
def canonicalSide {T m : ℕ} (g : Fin T → Fin m → Fin 4) :
    Fin T → Fin m → Fin 2 := fun t i => categorySide (g t i)

/-- The lower-layer charge of that same profile, using the true fractional degrees. -/
def canonicalCharge {T m : ℕ} (fL fH : ℝ) (g : Fin T → Fin m → Fin 4) :
    Fin T → Fin m → ℝ := fun t i => Canonical.categoryCharge fL fH (g t i)

/-- The true IG degree of each category is exactly its natural canonical degree. -/
theorem canonical_ig_profile_degree {m T r q : ℕ}
    (g : Fin T → Fin m → Fin 4) (t : Fin T) (i : Fin m) :
    igProfileDegree m T r q (canonicalSide g)
      (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
        (degreeFraction (relaxedHighDegree m T r q)) g) t i =
      (categoryDegree (degreeFloor (relaxedLowDegree m T r q))
        (degreeFloor (relaxedHighDegree m T r q)) (g t i) : ℝ) := by
  generalize hc : g t i = c
  fin_cases c <;>
    simp [hc, igProfileDegree, igRelaxedDegree, canonicalSide, canonicalCharge,
      categorySide, Canonical.categoryCharge, categoryDegree, degreeFraction] <;> ring

/-- The four actual category counts determine the number of high labels. -/
theorem canonical_side_count_of_counts {m T l r K J : ℕ}
    (g : Fin T → Fin m → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c =
      (Canonical.categoryCount T l r K J t c : ℝ))
    (hj : ∀ t, Canonical.highMark T J t ≤ r) (t : Fin T) :
    (∑ i, (canonicalSide g t i).val) = r := by
  have he : (∑ i, ((canonicalSide g t i).val : ℝ)) = (r : ℝ) := by
    simp only [canonicalSide]
    rw [← Partitions.sum_counts (g t) (fun c => ((categorySide c).val : ℝ))]
    simp only [hg]
    rw [Fin.sum_univ_four]
    simp only [categorySide, Matrix.cons_val, Fin.val_zero, Nat.cast_zero,
      mul_zero, zero_add]
    simp only [Canonical.categoryCount, Matrix.cons_val, Fin.val_one, Nat.cast_one,
      mul_one]
    rw [Nat.cast_sub (hj t)]
    ring
  exact_mod_cast he

/-- Modewise centering follows from the derived fractional count identities. -/
theorem canonical_charge_centered_of_counts {m T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH)
    (g : Fin T → Fin m → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c =
      (Canonical.categoryCount T l r K J t c : ℝ)) (t : Fin T) :
    (∑ i, canonicalCharge fL fH g t i) = 0 := by
  simp only [canonicalCharge]
  rw [← Partitions.sum_counts (g t) (Canonical.categoryCharge fL fH)]
  simp only [hg]
  exact Canonical.fractional_charge_centered hT hfL hfH hK hJ t

/-- Global high-side centering comes from the exact high-mark total J. -/
theorem canonical_high_charge_centered_of_counts {m T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH)
    (hj : ∀ t, Canonical.highMark T J t ≤ r)
    (g : Fin T → Fin m → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c =
      (Canonical.categoryCount T l r K J t c : ℝ)) :
    (∑ t, ∑ i, if canonicalSide g t i = 1 then
        canonicalCharge fL fH g t i else 0) = 0 := by
  have hs (t : Fin T) :
      (∑ i, if canonicalSide g t i = 1 then
          canonicalCharge fL fH g t i else 0) =
        (Canonical.highMark T J t : ℝ) - (r : ℝ) * fH := by
    calc
      _ = (∑ i, if categorySide (g t i) = 1 then
          Canonical.categoryCharge fL fH (g t i) else 0) := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : categorySide (g t i) = 1 <;>
          simp [canonicalSide, canonicalCharge, hi]
      _ = _ := by
        rw [← Partitions.sum_counts (g t)
          (fun c => if categorySide c = 1 then Canonical.categoryCharge fL fH c else 0)]
        simp only [hg]
        rw [Fin.sum_univ_four]
        simp [categorySide, Canonical.categoryCharge, Canonical.categoryCount,
          Nat.cast_sub (hj t)]
        ring
  simp only [hs, Finset.sum_sub_distrib, ← Nat.cast_sum, Canonical.high_mark_sum hT J,
    Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  nlinarith [hJ]

/-- Canonical counts and actual degree bounds give an integer CP seed.
The tensor realization is concluded from CP finite; it is not assumed. -/
theorem canonical_ig_feasible_of_counts {m T r q K J : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q)
    (g : Fin T → Fin m → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c =
      (Canonical.categoryCount T (lowSize m r) r K J t c : ℝ))
    (hK : (K : ℝ) = (lowSize m r : ℝ) *
        degreeFraction (relaxedLowDegree m T r q) +
      (r : ℝ) * degreeFraction (relaxedHighDegree m T r q))
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) *
      degreeFraction (relaxedHighDegree m T r q))
    (hb : ∀ t i, categoryDegree (degreeFloor (relaxedLowDegree m T r q))
      (degreeFloor (relaxedHighDegree m T r q)) (g t i) ≤
      q + (categorySide (g t i)).val) :
    IGProfileFeasible m T r q (canonicalSide g)
      (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
        (degreeFraction (relaxedHighDegree m T r q)) g) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hd := relaxed_degrees_nonnegative hm0 hT0 hr hrm hq
  have hfL := degree_fraction_bounds hd.1
  have hfH := degree_fraction_bounds hd.2
  have hj (t : Fin T) : Canonical.highMark T J t ≤ r :=
    (Canonical.fractional_count_bounds hT0 hfL hfH hK hJ t).1
  have hside : ∀ t, (∑ i, (canonicalSide g t i).val) = r :=
    fun t => canonical_side_count_of_counts g hg hj t
  have hcenter : ∀ t, (∑ i,
      canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
        (degreeFraction (relaxedHighDegree m T r q)) g t i) = 0 :=
    fun t => canonical_charge_centered_of_counts hT0 hfL hfH hK hJ g hg t
  have hhigh : (∑ t, ∑ i, if canonicalSide g t i = 1 then
      canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
        (degreeFraction (relaxedHighDegree m T r q)) g t i else 0) = 0 :=
    canonical_high_charge_centered_of_counts hT0 hJ hj g hg
  apply (ig_profile_feasible_iff_of_large hm hT hr hrm hq
    (canonicalSide g) hside
    (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
      (degreeFraction (relaxedHighDegree m T r q)) g)).mpr
  refine ⟨?_, hcenter, hhigh⟩
  intro t i
  rw [canonical_ig_profile_degree]
  refine ⟨⟨(categoryDegree (degreeFloor (relaxedLowDegree m T r q))
    (degreeFloor (relaxedHighDegree m T r q)) (g t i) : ℤ), by norm_num⟩,
      by positivity, ?_⟩
  exact_mod_cast hb t i

/-- Category counts are unchanged by the cardinality identification. -/
theorem count_fin_congr {T n m : ℕ} (h : n = m)
    (g : Fin T → Fin n → Fin 4) (t : Fin T) (c : Fin 4) :
    Partitions.count (fun i : Fin m => g t ((finCongr h).symm i)) c =
      Partitions.count (g t) c := by
  simp only [Partitions.count_eq_indicator]
  exact (finCongr h).symm.sum_comp
    (fun v : Fin n => if g t v = c then (1 : ℝ) else 0)

/-- A balanced, exactly bounded quotient yields one genuine canonical CP seed.
The permutation and bijections identify this seed with the actual quotient. -/
theorem ig_balanced_quotient_cp_seed {m T r q a : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q)
    (ha : (a : ℝ) = finiteLowerMass m T r q)
    (H : Fin T → ℕ) (hbal : ∀ s t, H s ≤ H t + 1)
    (hsum : (∑ t, H t) = layerIndex m T r * a)
    (hbound : ∀ t (i : Fin (lowSize m r) ⊕ Fin r),
      quotientProfileDegree (lowSize m r) r a (H t) i ≤
        q + (labelSide i).val) :
    let l := lowSize m r
    let dL := relaxedLowDegree m T r q
    let dH := relaxedHighDegree m T r q
    let pL := degreeFloor dL
    let pH := degreeFloor dH
    let fL := degreeFraction dL
    let fH := degreeFraction dH
    let K := totalMark l r a pL pH
    let J := highTotalMark T r (layerIndex m T r * a) pH
    let j := modeMark r pH H
    ∃ gcan : Fin T → Fin m → Fin 4,
      ∃ π : Equiv.Perm (Fin T),
        ∃ e : Fin T → (Fin l ⊕ Fin r) ≃ Fin m,
          (∀ t c, Partitions.count (gcan t) c =
            (Canonical.categoryCount T l r K J t c : ℝ)) ∧
          (∀ t i, gcan (π t) (e t i) = quotientCategory l r K (j t) i) ∧
          (∀ t i, quotientProfileDegree l r a (H t) i =
            categoryDegree pL pH (gcan (π t) (e t i))) ∧
          (∀ t i, (quotientProfileDegree l r a (H t) i : ℝ) -
            (if labelSide i = 0 then dL else dH) =
              Canonical.categoryCharge fL fH (gcan (π t) (e t i))) ∧
          (∀ t, (∑ i, (canonicalSide gcan t i).val) = r) ∧
          IGProfileFeasible m T r q (canonicalSide gcan) (canonicalCharge fL fH gcan) := by
  dsimp only
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨hK, hJ, π, g, e, _, hcan, hcat, hdeg, hcharge⟩ :=
    ig_balanced_quotient_canonical hm0 hT0 hr hrm hq ha H hbal hsum
  have hlm : lowSize m r + r = m := Nat.sub_add_cancel hrm.le
  let E : Fin (lowSize m r + r) ≃ Fin m := finCongr hlm
  let gcan : Fin T → Fin m → Fin 4 := fun t i => g t (E.symm i)
  let ecan : Fin T → (Fin (lowSize m r) ⊕ Fin r) ≃ Fin m :=
    fun t => (e t).trans E
  have hgcan (t : Fin T) (c : Fin 4) : Partitions.count (gcan t) c =
      (Canonical.categoryCount T (lowSize m r) r
        (totalMark (lowSize m r) r a
          (degreeFloor (relaxedLowDegree m T r q))
          (degreeFloor (relaxedHighDegree m T r q)))
        (highTotalMark T r (layerIndex m T r * a)
          (degreeFloor (relaxedHighDegree m T r q))) t c : ℝ) := by
    change Partitions.count (fun i : Fin m => g t (E.symm i)) c = _
    rw [show E = finCongr hlm from rfl, count_fin_congr hlm g t c]
    exact hcan t c
  have hboundG : ∀ t v,
      categoryDegree (degreeFloor (relaxedLowDegree m T r q))
        (degreeFloor (relaxedHighDegree m T r q)) (g t v) ≤
        q + (categorySide (g t v)).val := by
    have hqbound := canonical_degree_bounds_of_quotient H
      (modeMark r (degreeFloor (relaxedHighDegree m T r q)) H)
      π g e hcat hdeg (fun _ => 0) (fun s => q + s.val)
      (fun t i => ⟨Nat.zero_le _, hbound t i⟩)
    exact fun t v => (hqbound t v).2
  have hboundCan : ∀ t i,
      categoryDegree (degreeFloor (relaxedLowDegree m T r q))
        (degreeFloor (relaxedHighDegree m T r q)) (gcan t i) ≤
        q + (categorySide (gcan t i)).val :=
    fun t i => hboundG t (E.symm i)
  have hsideCan : ∀ t, (∑ i, (canonicalSide gcan t i).val) = r := by
    intro t
    apply canonical_side_count_of_counts gcan hgcan
    intro u
    exact (Canonical.fractional_count_bounds hT0
      (degree_fraction_bounds (relaxed_degrees_nonnegative hm0 hT0 hr hrm hq).1)
      (degree_fraction_bounds (relaxed_degrees_nonnegative hm0 hT0 hr hrm hq).2)
      hK hJ u).1
  have hseed : IGProfileFeasible m T r q (canonicalSide gcan)
      (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
        (degreeFraction (relaxedHighDegree m T r q)) gcan) :=
    canonical_ig_feasible_of_counts hm hT hr hrm hq gcan hgcan hK hJ hboundCan
  refine ⟨gcan, π, ecan, hgcan, ?_, ?_, ?_, hsideCan, hseed⟩
  · intro t i
    simpa only [gcan, ecan, Equiv.trans_apply, Equiv.symm_apply_apply] using hcat t i
  · intro t i
    simpa only [gcan, ecan, Equiv.trans_apply, Equiv.symm_apply_apply] using hdeg t i
  · intro t i
    simpa only [gcan, ecan, Equiv.trans_apply, Equiv.symm_apply_apply] using hcharge t i

/-- One quotient seed persists on the explicit sufficient residue period.
The same canonical side and charge profile are retained at every later index. -/
theorem ig_balanced_quotient_cp_eventually {m T r q a : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q)
    (ha : (a : ℝ) = finiteLowerMass m T r q)
    (H : Fin T → ℕ) (hbal : ∀ s t, H s ≤ H t + 1)
    (hsum : (∑ t, H t) = layerIndex m T r * a)
    (hbound : ∀ t (i : Fin (lowSize m r) ⊕ Fin r),
      quotientProfileDegree (lowSize m r) r a (H t) i ≤
        q + (labelSide i).val) :
    let P := T * lowSize m r * T * r
    ∃ gcan : Fin T → Fin m → Fin 4,
      IGProfileFeasible m T r q (canonicalSide gcan)
        (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
          (degreeFraction (relaxedHighDegree m T r q)) gcan) ∧
      ∃ Q : ℕ, ∀ q' : ℕ, Q ≤ q' → q' % P = q % P →
        IGProfileFeasible m T r q' (canonicalSide gcan)
          (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
            (degreeFraction (relaxedHighDegree m T r q)) gcan) := by
  dsimp only
  obtain ⟨gcan, _, _, _, _, _, _, hside, hseed⟩ :=
    ig_balanced_quotient_cp_seed hm hT hr hrm hq ha H hbal hsum hbound
  have hT0 : 0 < T := by omega
  obtain ⟨hP, hperiod⟩ := ig_vertex_sufficient_period hT0 hr hrm (canonicalSide gcan)
  refine ⟨gcan, hseed, ?_⟩
  exact ig_profile_eventually_of_feasible_seed hm hT hr hrm hP
    (canonicalSide gcan) hside
    (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
      (degreeFraction (relaxedHighDegree m T r q)) gcan)
    hperiod rfl hseed

/-- The complete PB return supplies the actual balanced quotient required
above. Thus every finite feasible IG profile has a canonical CP profile
that persists along the explicit residue class. -/
theorem ig_profile_return_canonical_cp_eventually {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hq : 2 * m * T ≤ q)
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (hseed : IGProfileFeasible m T r q side δ)
    (allowed : Fin 2 × (Fin T → Fin 2) → Prop)
    (ha : ∀ (π : Equiv.Perm (Fin T)) z,
      allowed (cellPermutation π z) ↔ allowed z)
    {horizon : ℝ} (hh : 1 ≤ horizon) :
    let P := T * lowSize m r * T * r
    ∃ gcan : Fin T → Fin m → Fin 4,
      IGProfileFeasible m T r q (canonicalSide gcan)
        (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
          (degreeFraction (relaxedHighDegree m T r q)) gcan) ∧
      ∃ Q : ℕ, ∀ q' : ℕ, Q ≤ q' → q' % P = q % P →
        IGProfileFeasible m T r q' (canonicalSide gcan)
          (canonicalCharge (degreeFraction (relaxedLowDegree m T r q))
            (degreeFraction (relaxedHighDegree m T r q)) gcan) := by
  have hT0 : 0 < T := by omega
  obtain ⟨a, H, ha0, _, hbal, hsum, hbound, _⟩ :=
    PBReturn.ig_profile_return_sum hT0 hr hrm side δ hside hseed allowed ha hh
  exact ig_balanced_quotient_cp_eventually hm hT hr hrm hq ha0 H hbal hsum hbound

end DegreeSix.GeneralPopulation.PBCanonical
