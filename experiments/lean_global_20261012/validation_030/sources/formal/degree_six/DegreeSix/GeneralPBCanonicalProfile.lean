import DegreeSix.GeneralPBCanonicalIdentification

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBCanonical
open scoped BigOperators

/-- The four counts of the returned profile before the modes are reordered. -/
def rowCount (l r K j : ℕ) : Fin 4 → ℕ := ![l - (K - j), K - j, r - j, j]

/-- Labels retain their original low/high side. Marking is a count, including
the empty and fully marked cases. -/
def quotientCategory (l r K j : ℕ) : Fin l ⊕ Fin r → Fin 4 :=
  Sum.elim (fun i => if i.val < K - j then 1 else 0)
    (fun i => if i.val < j then 3 else 2)

def quotientProfileDegree (l r a H : ℕ) : Fin l ⊕ Fin r → ℕ :=
  Sum.elim (BlockQuotient.quotientDegree l (a - H))
    (BlockQuotient.quotientDegree r H)

def categoryDegree (pL pH : ℕ) : Fin 4 → ℕ := ![pL, pL + 1, pH, pH + 1]

def categorySide : Fin 4 → Fin 2 := ![0, 0, 1, 1]

def labelSide {l r : ℕ} : Fin l ⊕ Fin r → Fin 2 := Sum.elim (fun _ => 0) (fun _ => 1)

theorem category_side_quotient (l r K j : ℕ) (i : Fin l ⊕ Fin r) :
    categorySide (quotientCategory l r K j i) = labelSide i := by
  cases i with
  | inl i => simp only [quotientCategory, Sum.elim_inl, labelSide]; split_ifs <;> rfl
  | inr i => simp only [quotientCategory, Sum.elim_inr, labelSide]; split_ifs <;> rfl

theorem finite_initial_segment_sum (n j : ℕ) (hj : j ≤ n) (a b : ℝ) :
    (∑ i : Fin n, if i.val < j then a else b) =
      (j : ℝ) * a + ((n - j : ℕ) : ℝ) * b := by
  have hmark : ((Finset.univ : Finset (Fin n)).filter (fun i => i.val < j)).card = j := by
    rw [Fin.card_filter_val_lt, Nat.min_eq_right hj]
  have hunmark : ((Finset.univ : Finset (Fin n)).filter (fun i => ¬i.val < j)).card = n - j := by
    have h := Finset.card_filter_add_card_filter_not
      (s := (Finset.univ : Finset (Fin n))) (fun i => i.val < j)
    rw [hmark, Finset.card_univ, Fintype.card_fin] at h
    omega
  rw [Finset.sum_ite]
  simp only [Finset.sum_const, nsmul_eq_mul, hmark, hunmark]

theorem two_valued_category_count (n j : ℕ) (hj : j ≤ n) (a b c : Fin 4) :
    Partitions.count (fun i : Fin n => if i.val < j then b else a) c =
      (j : ℝ) * (if b = c then 1 else 0) +
        ((n - j : ℕ) : ℝ) * (if a = c then 1 else 0) := by
  rw [Partitions.count_eq_indicator]
  have he : ∀ i : Fin n,
      (if (if i.val < j then b else a) = c then (1 : ℝ) else 0) =
        if i.val < j then (if b = c then (1 : ℝ) else 0)
          else (if a = c then (1 : ℝ) else 0) := by
    intro i
    by_cases hi : i.val < j <;> simp only [hi, ite_true, ite_false]
  simp_rw [he]
  exact finite_initial_segment_sum n j hj _ _

theorem sum_category_count {I J : Type*} [Fintype I] [Fintype J]
    (g : I → Fin 4) (h : J → Fin 4) (c : Fin 4) :
    Partitions.count (Sum.elim g h) c = Partitions.count g c + Partitions.count h c := by
  simp only [Partitions.count_eq_indicator, Fintype.sum_sum_type,
    Sum.elim_inl, Sum.elim_inr]
  congr 1

/-- These are the actual category counts of the quotient on the original
l+r labels, rather than an independent construction of canonical counts. -/
theorem quotient_category_count (l r K j : ℕ) (hjr : j ≤ r) (hjl : K - j ≤ l)
    (c : Fin 4) :
    Partitions.count (quotientCategory l r K j) c = (rowCount l r K j c : ℝ) := by
  unfold quotientCategory
  rw [sum_category_count, two_valued_category_count l (K - j) hjl,
    two_valued_category_count r j hjr]
  fin_cases c <;> norm_num [rowCount]

theorem row_count_canonical {T l r K J j : ℕ} (t : Fin T)
    (hj : Canonical.highMark T J t = j) :
    rowCount l r K j = Canonical.categoryCount T l r K J t := by
  rw [← hj]
  rfl

/-- Both natural-degree quotients are exactly the original floor/ceiling
degrees represented by the four actual categories. -/
theorem quotient_degree_category {l r K j pL pH a H : ℕ}
    (hjr : j ≤ r) (hjl : K - j ≤ l)
    (hH : H = r * pH + j) (hL : a - H = l * pL + (K - j))
    (i : Fin l ⊕ Fin r) :
    quotientProfileDegree l r a H i =
      categoryDegree pL pH (quotientCategory l r K j i) := by
  cases i with
  | inl i =>
    simp only [quotientProfileDegree, Sum.elim_inl, hL,
      quotient_degree_marked l pL (K - j) hjl i, quotientCategory]
    split_ifs <;> rfl
  | inr i =>
    simp only [quotientProfileDegree, Sum.elim_inr, hH,
      quotient_degree_marked r pH j hjr i, quotientCategory]
    split_ifs <;> rfl

/-- Subtracting the actual relaxed degree gives exactly the canonical charge
on each returned original label. -/
theorem quotient_charge_category {l r K j pL pH a H : ℕ} (fL fH : ℝ)
    (hjr : j ≤ r) (hjl : K - j ≤ l)
    (hH : H = r * pH + j) (hL : a - H = l * pL + (K - j))
    (i : Fin l ⊕ Fin r) :
    (quotientProfileDegree l r a H i : ℝ) -
        (if labelSide i = 0 then (pL : ℝ) + fL else (pH : ℝ) + fH) =
      Canonical.categoryCharge fL fH (quotientCategory l r K j i) := by
  rw [quotient_degree_category hjr hjl hH hL]
  cases i with
  | inl i =>
    simp only [quotientCategory, Sum.elim_inl, labelSide]
    split_ifs <;> norm_num [categoryDegree, Canonical.categoryCharge]
  | inr i =>
    simp only [quotientCategory, Sum.elim_inr, labelSide]
    split_ifs <;> norm_num [categoryDegree, Canonical.categoryCharge]

/-- Equal category histograms give a real bijection preserving categories.
The labels may have any finite type; absent categories need no representatives. -/
theorem category_equiv_of_counts {I J : Type*} [Fintype I] [Fintype J]
    (g : I → Fin 4) (h : J → Fin 4)
    (hcount : ∀ c, Partitions.count g c = Partitions.count h c) :
    ∃ e : I ≃ J, ∀ i, h (e i) = g i := by
  classical
  have hc : ∀ c, Fintype.card {i : I // g i = c} = Fintype.card {j : J // h j = c} := by
    intro c
    rw [Fintype.card_subtype, Fintype.card_subtype]
    have hh := hcount c
    unfold Partitions.count Partitions.fiber at hh
    exact_mod_cast hh
  let e : ∀ c, {i : I // g i = c} ≃ {j : J // h j = c} :=
    fun c => Fintype.equivOfCardEq (hc c)
  exact ⟨Equiv.ofFiberEquiv e, fun i => Equiv.ofFiberEquiv_map e i⟩

/-- An arbitrary returned labeled profile with the derived four counts is
carried onto a canonical profile by one mode permutation and per-mode label
bijections. This is an identification, not merely a fresh realization. -/
theorem arbitrary_profile_canonical_equiv {I : Type*} [Fintype I]
    {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH)
    (j : Fin T → ℕ) (hbal : ∀ s t, j s ≤ j t + 1) (hsum : (∑ t, j t) = J)
    (g : Fin T → I → Fin 4)
    (hg : ∀ t c, Partitions.count (g t) c = (rowCount l r K (j t) c : ℝ)) :
    ∃ π : Equiv.Perm (Fin T), ∃ gcan : Fin T → Fin (l + r) → Fin 4,
      ∃ e : Fin T → I ≃ Fin (l + r),
      (∀ t, Canonical.highMark T J (π t) = j t) ∧
      (∀ t c, Partitions.count (gcan t) c = (Canonical.categoryCount T l r K J t c : ℝ)) ∧
      (∀ t i, gcan (π t) (e t i) = g t i) := by
  classical
  obtain ⟨π, hπ⟩ := balanced_mode_permutation hT j hbal hsum
  obtain ⟨gcan, hcan⟩ := Canonical.exists_canonical_partition hT hfL hfH hK hJ
  have he : ∀ t, ∃ e : I ≃ Fin (l + r), ∀ i, gcan (π t) (e i) = g t i := by
    intro t
    apply category_equiv_of_counts (g t) (gcan (π t))
    intro c
    rw [hg, hcan, ← row_count_canonical (π t) (hπ t)]
  choose e he using he
  exact ⟨π, gcan, e, hπ, hcan, he⟩

/-- The actual two-sided quotient of an arbitrary balanced clone is sent to
the canonical profile, preserving every degree and charge on every label.
Its two fractional integral identities are conclusions from the source totals. -/
theorem balanced_quotient_canonical {T l r a N pL pH : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (ha : (a : ℝ) = (l : ℝ) * ((pL : ℝ) + fL) +
      (r : ℝ) * ((pH : ℝ) + fH))
    (hN : (N : ℝ) = (T : ℝ) * (r : ℝ) * ((pH : ℝ) + fH))
    (H : Fin T → ℕ) (hbal : ∀ s t, H s ≤ H t + 1) (hsum : (∑ t, H t) = N) :
    let K := totalMark l r a pL pH
    let J := highTotalMark T r N pH
    let j := modeMark r pH H
    (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH ∧
      (J : ℝ) = (T : ℝ) * (r : ℝ) * fH ∧
      ∃ π : Equiv.Perm (Fin T), ∃ gcan : Fin T → Fin (l + r) → Fin 4,
        ∃ e : Fin T → (Fin l ⊕ Fin r) ≃ Fin (l + r),
        (∀ t, Canonical.highMark T J (π t) = j t) ∧
        (∀ t c, Partitions.count (gcan t) c = (Canonical.categoryCount T l r K J t c : ℝ)) ∧
        (∀ t i, gcan (π t) (e t i) = quotientCategory l r K (j t) i) ∧
        (∀ t i, quotientProfileDegree l r a (H t) i =
          categoryDegree pL pH (gcan (π t) (e t i))) ∧
        (∀ t i, (quotientProfileDegree l r a (H t) i : ℝ) -
            (if labelSide i = 0 then (pL : ℝ) + fL else (pH : ℝ) + fH) =
          Canonical.categoryCharge fL fH (gcan (π t) (e t i))) := by
  dsimp only
  obtain ⟨hK, hJ, _, _, hbounds, _, _, _⟩ :=
    balanced_relaxed_identification hT hfL hfH ha hN H hbal hsum
  have hbase := (integral_mark_data hfL.1 hfH.1 ha hN).2.1
  obtain ⟨_, hjbal, hjsum⟩ := balanced_mark_data hT H hbal hsum hbase
  have hg : ∀ t c,
      Partitions.count (quotientCategory l r (totalMark l r a pL pH) (modeMark r pH H t)) c =
        (rowCount l r (totalMark l r a pL pH) (modeMark r pH H t) c : ℝ) := by
    intro t c
    exact quotient_category_count _ _ _ _ (hbounds t).1 (hbounds t).2.2.1 c
  obtain ⟨π, gcan, e, hπ, hcan, he⟩ :=
    arbitrary_profile_canonical_equiv hT hfL hfH hK hJ (modeMark r pH H) hjbal hjsum _ hg
  refine ⟨hK, hJ, π, gcan, e, hπ, hcan, he, ?_, ?_⟩
  · intro t i
    rw [he t i]
    exact quotient_degree_category (hbounds t).1 (hbounds t).2.2.1
      (hbounds t).2.2.2.1 (hbounds t).2.2.2.2 i
  · intro t i
    rw [he t i]
    exact quotient_charge_category fL fH (hbounds t).1 (hbounds t).2.2.1
      (hbounds t).2.2.2.1 (hbounds t).2.2.2.2 i

/-- Bounds inherited from the balanced clone survive the exact identification.
The statement uses only existing quotient degrees and the actual bijections. -/
theorem canonical_degree_bounds_of_quotient {T l r K pL pH a : ℕ}
    (H j : Fin T → ℕ) (π : Equiv.Perm (Fin T))
    (gcan : Fin T → Fin (l + r) → Fin 4)
    (e : Fin T → (Fin l ⊕ Fin r) ≃ Fin (l + r))
    (hcat : ∀ t i, gcan (π t) (e t i) = quotientCategory l r K (j t) i)
    (hdeg : ∀ t i, quotientProfileDegree l r a (H t) i =
      categoryDegree pL pH (gcan (π t) (e t i)))
    (L U : Fin 2 → ℕ)
    (hbounds : ∀ t i, L (labelSide i) ≤ quotientProfileDegree l r a (H t) i ∧
      quotientProfileDegree l r a (H t) i ≤ U (labelSide i)) :
    ∀ t v, L (categorySide (gcan t v)) ≤ categoryDegree pL pH (gcan t v) ∧
      categoryDegree pL pH (gcan t v) ≤ U (categorySide (gcan t v)) := by
  intro t v
  let s := π.symm t
  let i := (e s).symm v
  have hc : gcan t v = quotientCategory l r K (j s) i := by
    simpa only [s, i, Equiv.apply_symm_apply] using hcat s i
  have hd : quotientProfileDegree l r a (H s) i = categoryDegree pL pH (gcan t v) := by
    simpa only [s, i, Equiv.apply_symm_apply] using hdeg s i
  have hs : categorySide (gcan t v) = labelSide i := by
    rw [hc, category_side_quotient]
  rw [hs, ← hd]
  exact hbounds s i

/-- Low marked counts are the floor or ceiling of their actual relaxed
average, derived from the high total and the same row conservation law. -/
theorem low_mark_floor_ceil {T l r K J : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (hK : (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH)
    (hJ : (J : ℝ) = (T : ℝ) * (r : ℝ) * fH)
    (j : Fin T → ℕ) (hbal : ∀ s t, j s ≤ j t + 1) (hsum : (∑ t, j t) = J)
    (t : Fin T) : K - j t = ⌊(l : ℝ) * fL⌋₊ ∨ K - j t = ⌈(l : ℝ) * fL⌉₊ := by
  obtain ⟨π, hπ⟩ := balanced_mode_permutation hT j hbal hsum
  have hbound : ∀ u, j u ≤ K := by
    intro u
    have h := (Canonical.fractional_count_bounds hT hfL hfH hK hJ (π u)).2.1
    simpa only [hπ u] using h
  have hlowbal : ∀ s t, K - j s ≤ K - j t + 1 := by
    intro s t
    have h := hbal t s
    omega
  have hlowsum : (∑ u, (K - j u)) = T * K - J := by
    rw [Finset.sum_tsub_distrib Finset.univ (fun u _ => hbound u)]
    simp [hsum]
  have hJK : J ≤ T * K := (Canonical.fractional_integral_constraints hT hfL hfH hK hJ).2.1
  have hlowreal : ((T * K - J : ℕ) : ℝ) = (T : ℝ) * ((l : ℝ) * fL) := by
    rw [Nat.cast_sub hJK, Nat.cast_mul, hK, hJ]
    ring
  exact balanced_average_floor_ceil hT (mul_nonneg (Nat.cast_nonneg l) hfL.1)
    (fun u => K - j u) hlowbal hlowsum hlowreal t

/-- A zero-size returned category is absent, without a representative or
an extra label introduced during the identification. -/
theorem quotient_category_empty {l r K j : ℕ} (hjr : j ≤ r) (hjl : K - j ≤ l)
    (c : Fin 4) (hzero : rowCount l r K j c = 0) :
    (Finset.univ.filter (fun i : Fin l ⊕ Fin r => quotientCategory l r K j i = c)) = ∅ := by
  apply Finset.card_eq_zero.mp
  have h := quotient_category_count l r K j hjr hjl c
  rw [hzero, Nat.cast_zero] at h
  unfold Partitions.count Partitions.fiber at h
  exact_mod_cast h

/-- The quadratic norm is transported from the actual returned quotient to
the canonical profile, rather than asserted only for a separately built table. -/
theorem balanced_quotient_quadratic_sum {T l r a N pL pH : ℕ} {fL fH : ℝ}
    (hT : 0 < T) (hfL : 0 ≤ fL ∧ fL < 1) (hfH : 0 ≤ fH ∧ fH < 1)
    (ha : (a : ℝ) = (l : ℝ) * ((pL : ℝ) + fL) +
      (r : ℝ) * ((pH : ℝ) + fH))
    (hN : (N : ℝ) = (T : ℝ) * (r : ℝ) * ((pH : ℝ) + fH))
    (H : Fin T → ℕ) (hbal : ∀ s t, H s ≤ H t + 1) (hsum : (∑ t, H t) = N) :
    (∑ t : Fin T, ∑ i : Fin l ⊕ Fin r,
      ((quotientProfileDegree l r a (H t) i : ℝ) -
        (if labelSide i = 0 then (pL : ℝ) + fL else (pH : ℝ) + fH)) ^ 2) =
      (T : ℝ) * ((l : ℝ) * fL * (1 - fL) + (r : ℝ) * fH * (1 - fH)) := by
  obtain ⟨hK, hJ, π, gcan, e, _, hcan, _, _, hcharge⟩ :=
    balanced_quotient_canonical hT hfL hfH ha hN H hbal hsum
  calc
    _ = ∑ t : Fin T, ∑ i : Fin l ⊕ Fin r,
        (Canonical.categoryCharge fL fH (gcan (π t) (e t i))) ^ 2 := by
      apply Finset.sum_congr rfl
      intro t _
      apply Finset.sum_congr rfl
      intro i _
      rw [hcharge t i]
    _ = ∑ t : Fin T, ∑ v : Fin (l + r),
        (Canonical.categoryCharge fL fH (gcan (π t) v)) ^ 2 := by
      apply Finset.sum_congr rfl
      intro t _
      exact (e t).sum_comp (fun v => (Canonical.categoryCharge fL fH (gcan (π t) v)) ^ 2)
    _ = ∑ t : Fin T, ∑ v : Fin (l + r),
        (Canonical.categoryCharge fL fH (gcan t v)) ^ 2 :=
      Equiv.sum_comp π (fun t => ∑ v : Fin (l + r), (Canonical.categoryCharge fL fH (gcan t v)) ^ 2)
    _ = _ := Canonical.labeled_canonical_quadratic_sum hT hfL hfH hK hJ gcan hcan

/-- End-to-end identification using the actual IG degrees and the conserved
integer total ka. No integer/fraction identities for K or J are assumed. -/
theorem ig_balanced_quotient_canonical {m T r q a : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m) (hq : 2 * m * T ≤ q)
    (ha : (a : ℝ) = IG.finiteLowerMass m T r q)
    (H : Fin T → ℕ) (hbal : ∀ s t, H s ≤ H t + 1)
    (hsum : (∑ t, H t) = IG.layerIndex m T r * a) :
    let l := IG.lowSize m r
    let dL := IG.relaxedLowDegree m T r q
    let dH := IG.relaxedHighDegree m T r q
    let pL := degreeFloor dL
    let pH := degreeFloor dH
    let fL := degreeFraction dL
    let fH := degreeFraction dH
    let K := totalMark l r a pL pH
    let J := highTotalMark T r (IG.layerIndex m T r * a) pH
    let j := modeMark r pH H
    (K : ℝ) = (l : ℝ) * fL + (r : ℝ) * fH ∧
      (J : ℝ) = (T : ℝ) * (r : ℝ) * fH ∧
      ∃ π : Equiv.Perm (Fin T), ∃ gcan : Fin T → Fin (l + r) → Fin 4,
        ∃ e : Fin T → (Fin l ⊕ Fin r) ≃ Fin (l + r),
        (∀ t, Canonical.highMark T J (π t) = j t) ∧
        (∀ t c, Partitions.count (gcan t) c = (Canonical.categoryCount T l r K J t c : ℝ)) ∧
        (∀ t i, gcan (π t) (e t i) = quotientCategory l r K (j t) i) ∧
        (∀ t i, quotientProfileDegree l r a (H t) i =
          categoryDegree pL pH (gcan (π t) (e t i))) ∧
        (∀ t i, (quotientProfileDegree l r a (H t) i : ℝ) -
            (if labelSide i = 0 then dL else dH) =
          Canonical.categoryCharge fL fH (gcan (π t) (e t i))) := by
  dsimp only
  have hd := IG.relaxed_degrees_nonnegative hm hT hr hrm hq
  have hrow : (a : ℝ) = (IG.lowSize m r : ℝ) *
      ((degreeFloor (IG.relaxedLowDegree m T r q) : ℝ) + degreeFraction (IG.relaxedLowDegree m T r q)) +
      (r : ℝ) * ((degreeFloor (IG.relaxedHighDegree m T r q) : ℝ) +
        degreeFraction (IG.relaxedHighDegree m T r q)) := by
    rw [← degree_decomposition, ← degree_decomposition, ha]
    exact (IG.relaxed_degree_row_total hT hr hrm q).symm
  have hhigh : ((IG.layerIndex m T r * a : ℕ) : ℝ) = (T : ℝ) * (r : ℝ) *
      ((degreeFloor (IG.relaxedHighDegree m T r q) : ℝ) + degreeFraction (IG.relaxedHighDegree m T r q)) := by
    rw [← degree_decomposition, Nat.cast_mul, ha]
    exact (IG.relaxed_degree_global_high (m := m) hT hr q).symm
  have h := balanced_quotient_canonical hT (degree_fraction_bounds hd.1)
    (degree_fraction_bounds hd.2) hrow hhigh H hbal hsum
  simpa only [← degree_decomposition] using h

end DegreeSix.GeneralPopulation.PBCanonical
