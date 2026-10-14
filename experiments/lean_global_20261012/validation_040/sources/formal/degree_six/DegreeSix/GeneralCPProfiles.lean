import DegreeSix.GeneralCPLayers
import DegreeSix.GeneralIGIntegralDegrees

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCP
open scoped BigOperators
open DegreeSix.GeneralPopulation
open DegreeSix.GeneralPopulation.CP
open DegreeSix.GeneralPopulation.IG

variable {Mode Label : Type*} [Fintype Mode] [DecidableEq Mode]
  [Fintype Label] [DecidableEq Label]

/-- Real degree data realized by actual natural central tensors. Integer
masses, individual margins, and both supports are part of the conclusion. -/
def RealDegreeFeasible (a b : ℝ) (k : ℕ) (side : Mode → Label → Fin 2)
    (total : Mode → Label → ℕ) (D : Mode → Label → ℝ) : Prop :=
  ∃ A0 A1 : NaturalTensor Mode Label,
    (tensorMass A0 : ℝ) = a ∧ (tensorMass A1 : ℝ) = b ∧
    layerSupported side k A0 ∧ layerSupported side (k + 1) A1 ∧
    (∀ t i, (tensorMargin A0 t i : ℝ) = D t i) ∧
    (∀ t i, tensorMargin A0 t i + tensorMargin A1 t i = total t i)

omit [DecidableEq Mode] [DecidableEq Label] in
theorem cast_high_moment (side : Mode → Label → Fin 2) (d : Mode → Label → ℕ) :
    (highMoment side d : ℝ) =
      ∑ t, ∑ i, if side t i = 1 then (d t i : ℝ) else 0 := by
  classical
  simp [highMoment]

/-- CP finite in real coordinates: integrality and bounds are checked before
constructing natural tensors. A real relaxation is not silently rounded. -/
theorem real_degrees_feasible_iff (a b k : ℕ) (side : Mode → Label → Fin 2)
    (total : Mode → Label → ℕ) (D : Mode → Label → ℝ)
    (htotalrow : ∀ t, (∑ i, total t i) = a + b)
    (htotalhigh : highMoment side total = k * a + (k + 1) * b) :
    RealDegreeFeasible (a : ℝ) (b : ℝ) k side total D ↔
      (∀ t i, IntegerValued (D t i) ∧ 0 ≤ D t i ∧ D t i ≤ (total t i : ℝ)) ∧
      (∀ t, (∑ i, D t i) = (a : ℝ)) ∧
      (∑ t, ∑ i, if side t i = 1 then D t i else 0) = (k : ℝ) * (a : ℝ) := by
  classical
  constructor
  · rintro ⟨A0, A1, ha, hb, hs0, hs1, hd, ht⟩
    have ha' : tensorMass A0 = a := by exact_mod_cast ha
    have hb' : tensorMass A1 = b := by exact_mod_cast hb
    have hcrit := (central_realizable_iff a b k side total (tensorMargin A0)
      htotalrow htotalhigh).mp ⟨A0, A1, ha', hb', hs0, hs1, rfl, ht⟩
    refine ⟨?_, ?_, ?_⟩
    · intro t i
      rw [← hd]
      refine ⟨⟨(tensorMargin A0 t i : ℤ), by simp⟩, by positivity, ?_⟩
      exact_mod_cast hcrit.1 t i
    · intro t
      simp only [← hd, ← Nat.cast_sum, hcrit.2.1 t]
    · have he := congrArg (fun x : ℕ => (x : ℝ)) hcrit.2.2
      rw [cast_high_moment] at he
      simpa [hd] using he
  · rintro ⟨hD, hrow, hhigh⟩
    have hn (t : Mode) (i : Label) : ∃ n : ℕ, (n : ℝ) = D t i :=
      DegreeSix.GeneralPopulation.IG.nonnegative_integer_has_natural (hD t i).1 (hD t i).2.1
    choose d hd using hn
    have hbound (t : Mode) (i : Label) : d t i ≤ total t i := by
      have he := (hD t i).2.2
      rw [← hd] at he
      exact_mod_cast he
    have hrow' (t : Mode) : (∑ i, d t i) = a := by
      have he := hrow t
      simp only [← hd, ← Nat.cast_sum] at he
      exact_mod_cast he
    have hhigh' : highMoment side d = k * a := by
      have he : (highMoment side d : ℝ) = (k : ℝ) * (a : ℝ) := by
        rw [cast_high_moment]
        simpa only [hd] using hhigh
      exact_mod_cast he
    obtain ⟨A0, A1, ha, hb, hs0, hs1, hm, ht⟩ :=
      (central_realizable_iff a b k side total d htotalrow htotalhigh).mpr
        ⟨hbound, hrow', hhigh'⟩
    refine ⟨A0, A1, by exact_mod_cast ha, by exact_mod_cast hb, hs0, hs1, ?_, ht⟩
    intro t i
    rw [hm, hd]

/-- The exact finite-q relaxed degree at each typed vertex. -/
def igRelaxedDegree (m T r q : ℕ) (side : Fin T → Fin m → Fin 2)
    (t : Fin T) (i : Fin m) : ℝ :=
  if side t i = 1 then relaxedHighDegree m T r q else relaxedLowDegree m T r q

/-- Centered profile data in the lower central layer. -/
def igProfileDegree (m T r q : ℕ) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ) (t : Fin T) (i : Fin m) : ℝ :=
  igRelaxedDegree m T r q side t i + δ t i

/-- All memory/interface assumptions remain in the causal model; this is
only an integer tensor feasibility assertion, at fixed m,T,r,q. -/
def IGProfileFeasible (m T r q : ℕ) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ) : Prop :=
  RealDegreeFeasible (finiteLowerMass m T r q) (finiteUpperMass m T r q)
    (layerIndex m T r) side (fun t i => q + (side t i).val)
    (igProfileDegree m T r q side δ)

/-- Two-type summation from the exact number of high labels, without any
nonempty-type premise. -/
theorem typed_constant_sum {m r : ℕ} (side : Fin m → Fin 2)
    (hside : (∑ i, (side i).val) = r) (x0 x1 : ℝ) :
    (∑ i, if side i = 1 then x1 else x0) =
      (m : ℝ) * x0 + (r : ℝ) * (x1 - x0) := by
  have hsideR : (∑ i, ((side i).val : ℝ)) = (r : ℝ) := by exact_mod_cast hside
  calc
    _ = (∑ i, (x0 + ((side i).val : ℝ) * (x1 - x0))) := by
      apply Finset.sum_congr rfl
      intro i _
      generalize side i = a
      fin_cases a <;> simp
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.sum_mul, hsideR]; simp

theorem ig_relaxed_row_total {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (t : Fin T) :
    (∑ i, igRelaxedDegree m T r q side t i) = finiteLowerMass m T r q := by
  calc
    _ = (m : ℝ) * relaxedLowDegree m T r q +
        (r : ℝ) * (relaxedHighDegree m T r q - relaxedLowDegree m T r q) :=
      typed_constant_sum (side t) (hside t) _ _
    _ = (lowSize m r : ℝ) * relaxedLowDegree m T r q +
        (r : ℝ) * relaxedHighDegree m T r q := by rw [low_size_real hrm]; ring
    _ = _ := relaxed_degree_row_total hT hr hrm q

theorem ig_relaxed_high_total {m T r : ℕ} (hT : 0 < T) (hr : 0 < r)
    (q : ℕ) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) :
    (∑ t, ∑ i, if side t i = 1 then igRelaxedDegree m T r q side t i else 0) =
      (layerIndex m T r : ℝ) * finiteLowerMass m T r q := by
  have ht (t : Fin T) :
      (∑ i, if side t i = 1 then igRelaxedDegree m T r q side t i else 0) =
        (r : ℝ) * relaxedHighDegree m T r q := by
    calc
      _ = (∑ i, if side t i = 1 then relaxedHighDegree m T r q else 0) := by
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : side t i = 1 <;> simp [igRelaxedDegree, hi]
      _ = _ := by simpa using (typed_constant_sum (side t) (hside t) 0
          (relaxedHighDegree m T r q))
  simp_rw [ht]
  simpa [mul_assoc] using relaxed_degree_global_high (m := m) hT hr q

theorem ig_total_row {m T r : ℕ} (q : ℕ) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (t : Fin T) :
    (∑ i, (q + (side t i).val)) = m * q + r := by
  simp only [Finset.sum_add_distrib, Finset.sum_const, Finset.card_univ,
    Fintype.card_fin, smul_eq_mul, hside]

theorem ig_total_high {m T r : ℕ} (q : ℕ) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) :
    highMoment side (fun t i => q + (side t i).val) = T * r * (q + 1) := by
  have ht (t : Fin T) : (∑ i, if side t i = 1 then q + (side t i).val else 0) =
      r * (q + 1) := by
    calc
      _ = ∑ i, (side t i).val * (q + 1) := by
        apply Finset.sum_congr rfl
        intro i _
        generalize side t i = a
        fin_cases a <;> simp
      _ = _ := by rw [← Finset.sum_mul, hside]
  unfold highMoment
  simp_rw [ht]
  simp [mul_assoc]

omit [DecidableEq Mode] [DecidableEq Label] in
theorem real_high_add (side : Mode → Label → Fin 2) (D E : Mode → Label → ℝ) :
    (∑ t, ∑ i, if side t i = 1 then D t i + E t i else 0) =
      (∑ t, ∑ i, if side t i = 1 then D t i else 0) +
      (∑ t, ∑ i, if side t i = 1 then E t i else 0) := by
  classical
  symm
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  by_cases hi : side t i = 1 <;> simp [hi]

theorem ig_profile_centering_iff {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (δ : Fin T → Fin m → ℝ) :
    ((∀ t, (∑ i, igProfileDegree m T r q side δ t i) = finiteLowerMass m T r q) ∧
      (∑ t, ∑ i, if side t i = 1 then igProfileDegree m T r q side δ t i else 0) =
        (layerIndex m T r : ℝ) * finiteLowerMass m T r q) ↔
    (∀ t, (∑ i, δ t i) = 0) ∧
      (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0 := by
  have hrow (t : Fin T) : (∑ i, igProfileDegree m T r q side δ t i) =
      finiteLowerMass m T r q + ∑ i, δ t i := by
    simp only [igProfileDegree, Finset.sum_add_distrib,
      ig_relaxed_row_total hT hr hrm q side hside t]
  have hhigh :
      (∑ t, ∑ i, if side t i = 1 then igProfileDegree m T r q side δ t i else 0) =
      (layerIndex m T r : ℝ) * finiteLowerMass m T r q +
        (∑ t, ∑ i, if side t i = 1 then δ t i else 0) := by
    unfold igProfileDegree
    rw [real_high_add, ig_relaxed_high_total hT hr q side hside]
  constructor
  · rintro ⟨hr0, hh0⟩
    refine ⟨fun t => ?_, ?_⟩
    · have he := hrow t
      rw [hr0] at he
      linarith
    · rw [hh0] at hhigh
      linarith
  · rintro ⟨hr0, hh0⟩
    constructor
    · intro t
      rw [hrow, hr0, add_zero]
    · rw [hhigh, hh0, add_zero]

/-- CP.1 for the true IG relaxed degrees, with the finite nonnegative-mass
hypotheses explicitly separated from the eventual parameter threshold.
No tensor realization is among the assumptions. -/
theorem ig_profile_feasible_iff {m T r : ℕ} (_hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m) (q : ℕ) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (δ : Fin T → Fin m → ℝ)
    (ha0 : 0 ≤ finiteLowerMass m T r q) (hb0 : 0 ≤ finiteUpperMass m T r q) :
    IGProfileFeasible m T r q side δ ↔
      (∀ t i, IntegerValued (igProfileDegree m T r q side δ t i) ∧
        0 ≤ igProfileDegree m T r q side δ t i ∧
        igProfileDegree m T r q side δ t i ≤ (q : ℝ) + (side t i).val) ∧
      (∀ t, (∑ i, δ t i) = 0) ∧
      (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0 := by
  have hT0 : 0 < T := by omega
  obtain ⟨a, ha⟩ := DegreeSix.GeneralPopulation.IG.nonnegative_integer_has_natural
    (finite_lower_mass_integer m T r q) ha0
  obtain ⟨b, hb⟩ := DegreeSix.GeneralPopulation.IG.nonnegative_integer_has_natural
    (finite_upper_mass_integer m T r q) hb0
  have hab : a + b = m * q + r := by
    have he := finite_layer_mass_sum m T r q
    rw [← ha, ← hb] at he
    exact_mod_cast he
  have hhi : layerIndex m T r * a + (layerIndex m T r + 1) * b = T * r * (q + 1) := by
    have he := finite_high_incidence_identity m T r q
    rw [← ha, ← hb] at he
    exact_mod_cast he
  have htotalrow (t : Fin T) : (∑ i, (q + (side t i).val)) = a + b := by
    rw [ig_total_row q side hside, hab]
  have htotalhigh : highMoment side (fun t i => q + (side t i).val) =
      layerIndex m T r * a + (layerIndex m T r + 1) * b := by
    rw [ig_total_high q side hside, hhi]
  have hreal := real_degrees_feasible_iff a b (layerIndex m T r) side
    (fun t i => q + (side t i).val) (igProfileDegree m T r q side δ) htotalrow htotalhigh
  have hcenter := ig_profile_centering_iff hT0 hr hrm q side hside δ
  constructor
  · intro h
    have hf : RealDegreeFeasible (a : ℝ) (b : ℝ) (layerIndex m T r) side
        (fun t i => q + (side t i).val) (igProfileDegree m T r q side δ) := by
      rw [ha, hb]
      exact h
    obtain ⟨hbound, hrow, hhigh⟩ := hreal.mp hf
    rw [ha] at hrow hhigh
    refine ⟨?_, (hcenter.mp ⟨hrow, hhigh⟩).1, (hcenter.mp ⟨hrow, hhigh⟩).2⟩
    intro t i
    simpa only [Nat.cast_add] using hbound t i
  · rintro ⟨hbound, hrow, hhigh⟩
    obtain ⟨hrow', hhigh'⟩ := hcenter.mpr ⟨hrow, hhigh⟩
    rw [← ha] at hrow' hhigh'
    have hf := hreal.mpr ⟨fun t i => by simpa only [Nat.cast_add] using hbound t i,
      hrow', hhigh'⟩
    rw [ha, hb] at hf
    exact hf

/-- The standard common threshold supplies the mass conditions of CP finite. -/
theorem ig_profile_feasible_iff_of_large {m T r q : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m) (hq : 2 * m * T ≤ q)
    (side : Fin T → Fin m → Fin 2) (hside : ∀ t, (∑ i, (side t i).val) = r)
    (δ : Fin T → Fin m → ℝ) :
    IGProfileFeasible m T r q side δ ↔
      (∀ t i, IntegerValued (igProfileDegree m T r q side δ t i) ∧
        0 ≤ igProfileDegree m T r q side δ t i ∧
        igProfileDegree m T r q side δ t i ≤ (q : ℝ) + (side t i).val) ∧
      (∀ t, (∑ i, δ t i) = 0) ∧
      (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0 := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  obtain ⟨ha, hb⟩ := finite_layer_masses_nonnegative hm0 hT0 hr hrm hq
  exact ig_profile_feasible_iff hm hT hr hrm q side hside δ ha hb

/-- Lower-layer slope of one actual typed vertex. -/
def igVertexSlope (m T r : ℕ) (side : Fin T → Fin m → Fin 2)
    (t : Fin T) (i : Fin m) : ℝ :=
  if side t i = 1 then highSlope0 m T r else lowSlope0 m T r

/-- Intercept including the fixed centered charge. Zero/unit slopes retain
this intercept; it is never silently replaced by zero. -/
def igVertexIntercept (m T r : ℕ) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ) (t : Fin T) (i : Fin m) : ℝ :=
  (if side t i = 1 then highDegreeOffset m T r else lowDegreeOffset m T r) + δ t i

theorem ig_profile_degree_affine {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ) (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (t : Fin T) (i : Fin m) :
    igProfileDegree m T r q side δ t i =
      igVertexSlope m T r side t i * (q : ℝ) + igVertexIntercept m T r side δ t i := by
  by_cases hi : side t i = 1
  · simp only [igProfileDegree, igRelaxedDegree, igVertexSlope, igVertexIntercept, hi,
      ite_true, relaxed_high_degree_affine hT hr q]
    ring
  · simp only [igProfileDegree, igRelaxedDegree, igVertexSlope, igVertexIntercept, hi,
      ite_false, relaxed_low_degree_affine hT hrm q]
    ring

theorem ig_vertex_slope_bounds {m T r : ℕ} (hm : 0 < m) (hT : 0 < T)
    (hr : 0 < r) (hrm : r < m) (side : Fin T → Fin m → Fin 2) (t : Fin T) (i : Fin m) :
    igVertexSlope m T r side t i ∈ Set.Icc 0 1 := by
  have h := layer_slopes_unit_interval hm hT hr hrm
  by_cases hi : side t i = 1
  · simpa only [igVertexSlope, hi, ite_true] using h.2.1
  · simpa only [igVertexSlope, hi, ite_false] using h.1

/-- A single realized source index preserves exactly the persistent CP bounds.
In particular slope=1 only bounds the intercept above by the side indicator. -/
theorem ig_persistent_bounds_from_feasible {m T r q : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (δ : Fin T → Fin m → ℝ)
    (ha : 0 ≤ finiteLowerMass m T r q) (hb : 0 ≤ finiteUpperMass m T r q)
    (hfeas : IGProfileFeasible m T r q side δ) :
    (∀ t i, igVertexSlope m T r side t i = 0 → 0 ≤ igVertexIntercept m T r side δ t i) ∧
    (∀ t i, igVertexSlope m T r side t i = 1 →
      igVertexIntercept m T r side δ t i ≤ (side t i).val) := by
  have hT0 : 0 < T := by omega
  have h := ((ig_profile_feasible_iff hm hT hr hrm q side hside δ ha hb).mp hfeas).1
  have hp (t : Fin T) (i : Fin m) :=
    persistent_bounds_of_one_index q (by
      rw [← ig_profile_degree_affine hT0 hr hrm q side δ t i]
      exact ⟨(h t i).2.1, (h t i).2.2⟩)
  exact ⟨fun t i => (hp t i).1, fun t i => (hp t i).2⟩

/-- CP.4 sufficiency for every sufficiently large member of a whole residue
class. Only the slope-period integrality is assumed, not a feasible seed.
All persistent zero/unit-slope inequalities remain explicit. -/
theorem ig_profile_eventually_realizable {m T r P s : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m) (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (δ : Fin T → Fin m → ℝ)
    (hperiod : ∀ t i, IntegerValued (igVertexSlope m T r side t i * (P : ℝ)))
    (hresidue : ∀ t i, IntegerValued
      (igVertexSlope m T r side t i * (s : ℝ) + igVertexIntercept m T r side δ t i))
    (hzero : ∀ t i, igVertexSlope m T r side t i = 0 →
      0 ≤ igVertexIntercept m T r side δ t i)
    (hone : ∀ t i, igVertexSlope m T r side t i = 1 →
      igVertexIntercept m T r side δ t i ≤ (side t i).val)
    (hcenter : ∀ t, (∑ i, δ t i) = 0)
    (hhigh : (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q % P = s → IGProfileFeasible m T r q side δ := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  let u : Fin T × Fin m → ℝ := fun x => igVertexSlope m T r side x.1 x.2
  let v : Fin T × Fin m → ℝ := fun x => igVertexIntercept m T r side δ x.1 x.2
  let σ : Fin T × Fin m → ℝ := fun x => (side x.1 x.2).val
  have hu (x : Fin T × Fin m) : u x ∈ Set.Icc 0 1 :=
    ig_vertex_slope_bounds hm0 hT0 hr hrm side x.1 x.2
  obtain ⟨Q, hQ⟩ := (finite_affine_bounds_iff u v σ hu).mpr
    ⟨fun x => hzero x.1 x.2, fun x => hone x.1 x.2⟩
  refine ⟨max Q (2 * m * T), ?_⟩
  intro q hq hmod
  have hlarge : 2 * m * T ≤ q := (le_max_right _ _).trans hq
  apply (ig_profile_feasible_iff_of_large hm hT hr hrm hlarge side hside δ).mpr
  refine ⟨?_, hcenter, hhigh⟩
  intro t i
  rw [ig_profile_degree_affine hT0 hr hrm q side δ t i]
  exact ⟨(affine_integer_residue_iff (hperiod t i) hmod).mpr (hresidue t i),
    hQ q ((le_max_left _ _).trans hq) (t, i)⟩

/-- A positive-period residue class contains an index above every prescribed
natural threshold. This prevents vacuous eventual-feasibility assertions. -/
theorem exists_large_residue (P s Q : ℕ) (hP : 0 < P) (hs : s < P) :
    ∃ q : ℕ, Q ≤ q ∧ q % P = s := by
  refine ⟨s + P * Q, ?_, ?_⟩
  · nlinarith
  · simp [Nat.add_mod, Nat.mod_eq_of_lt hs]

/-- Full CP.4 equivalence on a nonempty unbounded residue class. All centered
charges, per-vertex integrality, and both persistent bounds are explicit. -/
theorem ig_profile_eventually_realizable_iff {m T r P s : ℕ} (hm : 2 ≤ m) (hT : 2 ≤ T)
    (hr : 0 < r) (hrm : r < m) (hP : 0 < P) (hs : s < P)
    (side : Fin T → Fin m → Fin 2) (hside : ∀ t, (∑ i, (side t i).val) = r)
    (δ : Fin T → Fin m → ℝ)
    (hperiod : ∀ t i, IntegerValued (igVertexSlope m T r side t i * (P : ℝ))) :
    (∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q % P = s → IGProfileFeasible m T r q side δ) ↔
      (∀ t, (∑ i, δ t i) = 0) ∧
      (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0 ∧
      (∀ t i, IntegerValued
        (igVertexSlope m T r side t i * (s : ℝ) + igVertexIntercept m T r side δ t i)) ∧
      (∀ t i, igVertexSlope m T r side t i = 0 →
        0 ≤ igVertexIntercept m T r side δ t i) ∧
      (∀ t i, igVertexSlope m T r side t i = 1 →
        igVertexIntercept m T r side δ t i ≤ (side t i).val) := by
  have hT0 : 0 < T := by omega
  constructor
  · rintro ⟨Q, hQ⟩
    obtain ⟨q, hq, hmod⟩ := exists_large_residue P s (max Q (2 * m * T)) hP hs
    have hlarge : 2 * m * T ≤ q := (le_max_right _ _).trans hq
    have hfeas := hQ q ((le_max_left _ _).trans hq) hmod
    obtain ⟨hbound, hcenter, hhigh⟩ :=
      (ig_profile_feasible_iff_of_large hm hT hr hrm hlarge side hside δ).mp hfeas
    have hp (t : Fin T) (i : Fin m) := persistent_bounds_of_one_index q (by
      rw [← ig_profile_degree_affine hT0 hr hrm q side δ t i]
      exact ⟨(hbound t i).2.1, (hbound t i).2.2⟩)
    refine ⟨hcenter, hhigh, ?_, fun t i => (hp t i).1, fun t i => (hp t i).2⟩
    intro t i
    apply (affine_integer_residue_iff (hperiod t i) hmod).mp
    rw [← ig_profile_degree_affine hT0 hr hrm q side δ t i]
    exact (hbound t i).1
  · rintro ⟨hcenter, hhigh, hresidue, hzero, hone⟩
    exact ig_profile_eventually_realizable hm hT hr hrm side hside δ hperiod
      hresidue hzero hone hcenter hhigh

/-- The concrete sufficient period from the true IG formulas applies to
every vertex, even when one of the two slopes vanishes. -/
theorem ig_vertex_sufficient_period {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (side : Fin T → Fin m → Fin 2) :
    0 < T * lowSize m r * T * r ∧
      ∀ t i, IntegerValued (igVertexSlope m T r side t i *
        (T * lowSize m r * T * r : ℕ)) := by
  obtain ⟨hP, hl, hh⟩ := sufficient_degree_period hT hr hrm
  refine ⟨hP, ?_⟩
  intro t i
  by_cases hi : side t i = 1
  · simpa only [igVertexSlope, hi, ite_true] using hh
  · simpa only [igVertexSlope, hi, ite_false] using hl

/-- h=0 makes both lower-layer slopes one. It does not assert zero charges. -/
theorem zero_remainder_vertex_slopes {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (hh : layerRemainder m T r = 0) (side : Fin T → Fin m → Fin 2) :
    ∀ t i, igVertexSlope m T r side t i = 1 := by
  obtain ⟨hl, hh', _, _⟩ := zero_remainder_slopes hT hr hrm hh
  intro t i
  by_cases hi : side t i = 1
  · simpa only [igVertexSlope, hi, ite_true] using hh'
  · simpa only [igVertexSlope, hi, ite_false] using hl

omit [DecidableEq Mode] [DecidableEq Label] in
theorem zero_nonnegative_type_charges (side : Mode → Label → Fin 2) (a : Fin 2)
    (δ : Mode → Label → ℝ)
    (hn : ∀ t i, side t i = a → 0 ≤ δ t i)
    (hs : (∑ t, ∑ i, if side t i = a then δ t i else 0) = 0) :
    ∀ t i, side t i = a → δ t i = 0 := by
  classical
  have hnn (t : Mode) (i : Label) : 0 ≤ (if side t i = a then δ t i else 0) := by
    split <;> simp_all
  intro t i hi
  have hle1 := Finset.single_le_sum (fun i _ => hnn t i) (Finset.mem_univ i)
  have hle2 : (∑ i, if side t i = a then δ t i else 0) ≤
      (∑ t, ∑ i, if side t i = a then δ t i else 0) :=
    Finset.single_le_sum (fun t _ => Finset.sum_nonneg (fun i _ => hnn t i))
      (Finset.mem_univ t)
  rw [hs] at hle2
  rw [ite_eq_left hi] at hle1
  exact le_antisymm (hle1.trans hle2) (hn t i hi)

/-- At k=0 the lower-layer high charges vanish, by their nonnegative
persistent bound and their zero global high sum. -/
theorem zero_index_high_charges {m T r : ℕ} (hk : layerIndex m T r = 0)
    (side : Fin T → Fin m → Fin 2) (δ : Fin T → Fin m → ℝ)
    (hzero : ∀ t i, igVertexSlope m T r side t i = 0 →
      0 ≤ igVertexIntercept m T r side δ t i)
    (hhigh : (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0) :
    ∀ t i, side t i = 1 → δ t i = 0 := by
  apply zero_nonnegative_type_charges side 1 δ ?_ hhigh
  intro t i hi
  have hu : igVertexSlope m T r side t i = 0 := by
    simp [igVertexSlope, hi, zero_index_high_lower_slope hk]
  have hn := hzero t i hu
  simpa [igVertexIntercept, hi, highDegreeOffset, hk] using hn

omit [DecidableEq Mode] [DecidableEq Label] in
theorem binary_real_charge_total (side : Mode → Label → Fin 2) (δ : Mode → Label → ℝ) :
    (∑ t, ∑ i, if side t i = 0 then δ t i else 0) +
      (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = ∑ t, ∑ i, δ t i := by
  classical
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro t _
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  generalize side t i = a
  fin_cases a <;> simp

/-- At k=T-1 every lower-layer low charge vanishes. The proof uses the
persistent upper bound together with both centering conditions. -/
theorem last_index_low_charges {m T r : ℕ} (hT : 0 < T) (hrm : r < m)
    (hk : layerIndex m T r = T - 1) (side : Fin T → Fin m → Fin 2)
    (δ : Fin T → Fin m → ℝ)
    (hone : ∀ t i, igVertexSlope m T r side t i = 1 →
      igVertexIntercept m T r side δ t i ≤ (side t i).val)
    (hcenter : ∀ t, (∑ i, δ t i) = 0)
    (hhigh : (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0) :
    ∀ t i, side t i = 0 → δ t i = 0 := by
  have hkR : (layerIndex m T r : ℝ) + 1 - (T : ℝ) = 0 := by
    rw [hk, Nat.cast_sub (Nat.succ_le_of_lt hT), Nat.cast_one]
    ring
  have hlo : lowDegreeOffset m T r = 0 := by
    simp [lowDegreeOffset, hkR]
  have hu0 : lowSlope0 m T r = 1 := by
    have he := low_slopes_sum hT hrm
    rw [last_index_low_upper_slope hT hk, add_zero] at he
    exact he
  have hlow : (∑ t, ∑ i, if side t i = 0 then δ t i else 0) = 0 := by
    have he := binary_real_charge_total side δ
    rw [hhigh, add_zero] at he
    simpa only [hcenter, Finset.sum_const_zero] using he
  have hn (t : Fin T) (i : Fin m) (hi : side t i = 0) : δ t i ≤ 0 := by
    have hu : igVertexSlope m T r side t i = 1 := by simp [igVertexSlope, hi, hu0]
    have he := hone t i hu
    simpa [igVertexIntercept, hi, hlo] using he
  have hs : (∑ t, ∑ i, if side t i = 0 then -δ t i else 0) = 0 := by
    calc
      _ = -(∑ t, ∑ i, if side t i = 0 then δ t i else 0) := by
        rw [← Finset.sum_neg_distrib]
        apply Finset.sum_congr rfl
        intro t _
        rw [← Finset.sum_neg_distrib]
        apply Finset.sum_congr rfl
        intro i _
        by_cases hi : side t i = 0 <;> simp [hi]
      _ = 0 := by rw [hlow, neg_zero]
  have hz := zero_nonnegative_type_charges side 0 (fun t i => -δ t i)
    (fun t i hi => neg_nonneg.mpr (hn t i hi)) hs
  intro t i hi
  exact neg_eq_zero.mp (hz t i hi)

/-- A single exact integer degree seed supplies both persistent bounds and
residue integrality for the eventual CP construction. No feasible tensor is
assumed here: the seed consists only of integer degree data and centering. -/
theorem ig_profile_eventually_of_degree_seed {m T r P s q0 : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) (hP : 0 < P)
    (side : Fin T → Fin m → Fin 2) (hside : ∀ t, (∑ i, (side t i).val) = r)
    (δ : Fin T → Fin m → ℝ)
    (hperiod : ∀ t i, IntegerValued (igVertexSlope m T r side t i * (P : ℝ)))
    (hmod : q0 % P = s)
    (hseed : ∀ t i, IntegerValued (igProfileDegree m T r q0 side δ t i) ∧
      0 ≤ igProfileDegree m T r q0 side δ t i ∧
      igProfileDegree m T r q0 side δ t i ≤ (q0 : ℝ) + (side t i).val)
    (hcenter : ∀ t, (∑ i, δ t i) = 0)
    (hhigh : (∑ t, ∑ i, if side t i = 1 then δ t i else 0) = 0) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q % P = s → IGProfileFeasible m T r q side δ := by
  have hT0 : 0 < T := by omega
  have hs : s < P := by rw [← hmod]; exact Nat.mod_lt q0 hP
  have hp (t : Fin T) (i : Fin m) := persistent_bounds_of_one_index q0 (by
    rw [← ig_profile_degree_affine hT0 hr hrm q0 side δ t i]
    exact ⟨(hseed t i).2.1, (hseed t i).2.2⟩)
  apply (ig_profile_eventually_realizable_iff hm hT hr hrm hP hs side hside δ hperiod).mpr
  refine ⟨hcenter, hhigh, ?_, fun t i => (hp t i).1, fun t i => (hp t i).2⟩
  intro t i
  apply (affine_integer_residue_iff (hperiod t i) hmod).mp
  rw [← ig_profile_degree_affine hT0 hr hrm q0 side δ t i]
  exact (hseed t i).1

/-- Persistence on the original residue class from one realized profile.
The seed may be below the common sufficient threshold: its exact natural
masses supply the nonnegative-mass hypotheses of CP finite. -/
theorem ig_profile_eventually_of_feasible_seed {m T r P s q0 : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) (hP : 0 < P)
    (side : Fin T → Fin m → Fin 2) (hside : ∀ t, (∑ i, (side t i).val) = r)
    (δ : Fin T → Fin m → ℝ)
    (hperiod : ∀ t i, IntegerValued (igVertexSlope m T r side t i * (P : ℝ)))
    (hmod : q0 % P = s) (hseed : IGProfileFeasible m T r q0 side δ) :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q % P = s → IGProfileFeasible m T r q side δ := by
  have hseedCopy := hseed
  obtain ⟨A0, A1, ha, hb, _⟩ := hseedCopy
  have ha0 : 0 ≤ finiteLowerMass m T r q0 := by rw [← ha]; positivity
  have hb0 : 0 ≤ finiteUpperMass m T r q0 := by rw [← hb]; positivity
  obtain ⟨hbound, hcenter, hhigh⟩ :=
    (ig_profile_feasible_iff hm hT hr hrm q0 side hside δ ha0 hb0).mp hseed
  exact ig_profile_eventually_of_degree_seed hm hT hr hrm hP side hside δ hperiod
    hmod hbound hcenter hhigh

end DegreeSix.GeneralCP
