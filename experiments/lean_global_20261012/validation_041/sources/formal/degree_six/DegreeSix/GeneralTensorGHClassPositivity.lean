import DegreeSix.GeneralTensorIGEnergyPositivity
import DegreeSix.GeneralTensorGHClassEnergyAttainment
import DegreeSix.GeneralTensorIGOrientedIncrement
import DegreeSix.GeneralTensorGHIntegerMinimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology

/-- Centering is forced by the actual structured natural witness of a seed.
Membership in the bounded numerator family alone is not used as centering. -/
theorem gh_class_seed_profile_centered {m T r P s : ℕ} {D : ℝ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    {high : Fin T → Fin m → Bool} {δ : Potential m T}
    (hseed : ghClassSeedProfile m T r P s D high δ) :
    amplitudeCenteredGeneral δ := by
  obtain ⟨_, q, A, hq, _, hA, hs, hδ⟩ := hseed
  have hq1 : 1 ≤ q := by nlinarith
  have ha := (gh_amplitude_layer_masses hm hT hr hrm hq1 A hA
    high hs.1 hs.2.1 hs.2.2).1
  rw [← hδ]
  intro t
  exact centered_layer_deviation_sum_zero (by omega) (by omega)
    (by omega) hr hrm A high hs.1 ha t

/-- Every genuine seeded orientation has a feasible IG fiber. The witness
is the existing canonical reference transported by independent permutations;
neither an energy minimizer nor positive cells on all support are assumed. -/
theorem gh_class_seed_fiber_nonempty {m T r P s : ℕ} {D : ℝ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    {high : Fin T → Fin m → Bool} {δ : Potential m T}
    (hseed : ghClassSeedProfile m T r P s D high δ) :
    ∃ B : RealTensor m T, ghIGLimitFeasible m T r high B := by
  let t₀ : Fin T := ⟨0, by omega⟩
  have hh := gh_class_seed_high_sizes hseed
  obtain ⟨σ, B, H, _, _, _, _, _, hB, _⟩ :=
    ig_oriented_canonical_increment_exists hm hT hr hrm high (high t₀)
      hh (hh t₀)
  exact ⟨B, hB⟩

/-- The nested infimum is genuinely +infinity if no seeded feasible pair
exists. Empty fibers do not supply artificial minimizers. -/
theorem gh_class_variational_eq_top_of_no_seeded_feasible
    {m T r P s : ℕ} (D : ℝ)
    (hempty : ¬ ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
      (B : RealTensor m T), ghClassSeedProfile m T r P s D high δ ∧
        ghIGLimitFeasible m T r high B) :
    ghClassVariationalMinimum m T r P s D = ⊤ := by
  apply top_unique
  unfold ghClassVariationalMinimum
  apply le_iInf
  intro p
  apply le_iInf
  intro B
  exact False.elim (hempty ⟨p.1.1, p.1.2, B.1, p.2, B.2⟩)

/-- Nonemptiness follows from the actual value of the infimum. It is not
an extra hypothesis in the zero classification below. -/
theorem gh_class_seeded_feasible_of_variational_ne_top
    {m T r P s : ℕ} (D : ℝ)
    (hfinite : ghClassVariationalMinimum m T r P s D ≠ ⊤) :
    ∃ (high : Fin T → Fin m → Bool) (δ : Potential m T)
      (B : RealTensor m T), ghClassSeedProfile m T r P s D high δ ∧
        ghIGLimitFeasible m T r high B := by
  by_contra hempty
  exact hfinite (gh_class_variational_eq_top_of_no_seeded_feasible D hempty)

/-- The class infimum vanishes exactly when a genuine zero-profile seed
occurs in the same class and bounded family. Infimum attainment and fiber
nonemptiness are both derived; singular and disconnected supports remain
allowed, and a seed is never postulated to minimize the integer norm. -/
theorem gh_class_variational_eq_zero_iff_zero_seed {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) (D : ℝ) :
    ghClassVariationalMinimum m T r P s D = 0 ↔
      ∃ high : Fin T → Fin m → Bool,
        ghClassSeedProfile m T r P s D high (fun _ _ => 0) := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  constructor
  · intro hzero
    have hne : ghClassVariationalMinimum m T r P s D ≠ ⊤ := by
      rw [hzero]
      exact EReal.zero_ne_top
    obtain ⟨high, δ, B, hseed, hB, heq⟩ :=
      gh_class_variational_minimum_attained D
        (gh_class_seeded_feasible_of_variational_ne_top D hne)
    have hδ : δ = (fun _ _ => 0) :=
      (ig_profile_energy_eq_zero_iff hm0 hT0 B hB.1 δ
        (gh_class_seed_profile_centered hm hT hr hrm hseed)
        (scalarRootSlope m T r) (scalar_root_slope_pos hm0 hT hr hrm)).mp
          (heq.symm.trans hzero)
    rw [hδ] at hseed
    exact ⟨high, hseed⟩
  · rintro ⟨high, hseed⟩
    obtain ⟨B, hB⟩ := gh_class_seed_fiber_nonempty hm hT hr hrm hseed
    apply le_antisymm _ (gh_class_variational_nonneg hm0 hT0 D)
    have hle := gh_class_variational_le_test D high (fun _ _ => 0) hseed B hB
    rwa [ig_profile_energy_zero_profile hm0 hT0 B hB.1] at hle

/-- Failure of every genuinely seeded zero profile makes the extended
class value strictly positive; an empty class is included as +infinity. -/
theorem gh_class_variational_pos_iff_no_zero_seed {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) (D : ℝ) :
    0 < ghClassVariationalMinimum m T r P s D ↔
      ¬ ∃ high : Fin T → Fin m → Bool,
        ghClassSeedProfile m T r P s D high (fun _ _ => 0) := by
  rw [← gh_class_variational_eq_zero_iff_zero_seed hm hT hr hrm D]
  exact ⟨fun hp hz => (ne_of_gt hp) hz,
    fun hz => lt_of_le_of_ne (gh_class_variational_nonneg (by omega) (by omega) D)
      (Ne.symm hz)⟩

/-- A full finite GH profile on natural cells gives a structured tensor
with zero centered profile, in its actual independently oriented labels. -/
theorem gh_natural_row_profile_structure_zero {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (_hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T)
    (hprofile : finiteGHRowLayerProfile m T r q (integerToReal A)) :
    ∃ high : Fin T → Fin m → Bool,
      ghMinimizerStructure m T r q A high ∧
      (fun t i => centeredLayerDeviation r q A high t i) = (fun _ _ => 0) := by
  obtain ⟨high, _, hh, hmargin, hs, _, _, hlo, _, hhi, _⟩ := hprofile
  have hk : finiteGHK m T r q ≤ T :=
    (finite_gh_k_lt (by omega) (by omega) hrm (by omega)).le
  refine ⟨high, ⟨hh, ?_, ?_⟩, ?_⟩
  · intro t i
    have he := hmargin t i
    rw [integer_to_real_margin] at he
    by_cases hi : high t i = true
    · simp only [hi, ite_true] at he ⊢
      exact_mod_cast he
    · simp only [hi] at he ⊢
      exact_mod_cast he
  · intro e he he1
    have hz := hs e he he1
    change (A e : ℝ) = 0 at hz
    exact_mod_cast hz
  · funext t i
    unfold centeredLayerDeviation ghLowerLayerDegree
    by_cases hi : high t i = true
    · rw [ite_eq_left hi, hhi t i hi, sub_self]
    · rw [ite_eq_right hi, hlo t i hi, Nat.cast_sub hk, sub_self]

/-- Conversely, the actual GH structure and zero centered profile supply
all finite layer degrees and hence a genuine relaxed minimizer. -/
theorem gh_structured_zero_profile_relaxed_minimizer {m T r q : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hq : 1 ≤ q)
    (hr : 0 < r) (hrm : r < m)
    (A : IntegerTensor m T) (hA : A ∈ integerDomain m T q r)
    (high : Fin T → Fin m → Bool)
    (hs : ghMinimizerStructure m T r q A high)
    (hzero : (fun t i => centeredLayerDeviation r q A high t i) =
      (fun _ _ => 0)) :
    norm (integerToReal A) = relaxedMinimum m T q r := by
  have hm0 : 0 < m := by omega
  have hT0 : 0 < T := by omega
  have hq0 : 0 < q := by omega
  have hk := (finite_gh_k_lt hT0 hm0 hrm hq0).le
  have hmargin : ∀ t i, margin (integerToReal A) t i =
      if high t i = true then (q : ℝ)+1 else (q : ℝ) := by
    intro t i
    rw [integer_to_real_margin, hs.2.1]
    split_ifs <;> simp
  have hsupport : ∀ e, rowHighCount high e ≠ finiteGHK m T r q →
      rowHighCount high e ≠ finiteGHK m T r q+1 → integerToReal A e = 0 := by
    intro e he he1
    simp [integerToReal, hs.2.2 e he he1]
  obtain ⟨ha, hb⟩ := gh_amplitude_layer_masses hm hT hr hrm hq A hA
    high hs.1 hs.2.1 hs.2.2
  have hlo : ∀ t i, rowLayerMargin (integerToReal A) high
      (finiteGHK m T r q) t i = ghLowerLayerDegree m T r q high t i := by
    intro t i
    exact sub_eq_zero.mp (congrFun (congrFun hzero t) i)
  have hup : ∀ t i, rowLayerMargin (integerToReal A) high
      (finiteGHK m T r q+1) t i = ghUpperLayerDegree m T r q high t i := by
    intro t i
    have he := row_two_layer_margin (integerToReal A) high
      (finiteGHK m T r q) hsupport t i
    rw [hmargin, hlo] at he
    rw [gh_upper_layer_degree_eq_complement hm0 hT0 hq0 hr hrm]
    linarith
  apply (finite_gh_row_layer_profile_sufficient hm hT hq hr hrm _ ?_).2
  refine ⟨high, (fun e => Nat.cast_nonneg (A e)), hs.1,
    hmargin, hsupport, ha, hb, ?_, ?_, ?_, ?_⟩
  · intro t i hi
    simpa only [ghLowerLayerDegree, ite_eq_right hi, Nat.cast_sub hk] using hlo t i
  · intro t i hi
    simpa only [ghUpperLayerDegree, ite_eq_right hi] using hup t i
  · intro t i hi
    simpa only [ghLowerLayerDegree, ite_eq_left hi] using hlo t i
  · intro t i hi
    simpa only [ghUpperLayerDegree, ite_eq_left hi] using hup t i

/-- For D nonnegative, a genuine zero seed occurs precisely when the same
arithmetic class contains a sufficiently large size satisfying both exact
G032 divisibilities. Sufficiency constructs the natural seed. -/
theorem gh_class_zero_seed_iff_integer_criterion {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hD : 0 ≤ D) :
    (∃ high : Fin T → Fin m → Bool,
      ghClassSeedProfile m T r P s D high (fun _ _ => 0)) ↔
      ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q := by
  constructor
  · rintro ⟨high, _, q, A, hq, hmod, hA, hs, hzero⟩
    have hq1 : 1 ≤ q := by nlinarith
    exact ⟨q, hq, hmod, finite_gh_integer_attainment_necessary hm hT hq1 hr hrm
      A hA (gh_structured_zero_profile_relaxed_minimizer hm hT hq1 hr hrm
        A hA high hs hzero)⟩
  · rintro ⟨q, hq, hmod, hcrit⟩
    have hq1 : 1 ≤ q := by nlinarith
    obtain ⟨A, hA, hprofile⟩ := finite_gh_integer_construct_profile hm hT hq1 hr hrm
      hcrit.1 hcrit.2
    obtain ⟨high, hs, hzero⟩ :=
      gh_natural_row_profile_structure_zero hm hT hq1 hr hrm A hprofile
    have hmem : (fun t i => centeredLayerDeviation r q A high t i) ∈
        centeredLayerProfileFamily m T r D := by
      apply centered_layer_profile_family_mem (by omega) hr hrm D A high
      intro t i
      rw [congrFun (congrFun hzero t) i]
      simpa only [abs_zero] using hD
    rw [hzero] at hmem
    exact ⟨high, hmem, q, A, hq, hmod, hA, hs, hzero⟩

/-- Arithmetic classification of the zero class energy, using the same
period, residue and bounded profile family. No nonemptiness or finite
energy assumption is added. -/
theorem gh_class_variational_eq_zero_iff_integer_criterion {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hD : 0 ≤ D) :
    ghClassVariationalMinimum m T r P s D = 0 ↔
      ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q :=
  (gh_class_variational_eq_zero_iff_zero_seed hm hT hr hrm D).trans
    (gh_class_zero_seed_iff_integer_criterion hm hT hr hrm D hD)

/-- A class with no size satisfying GH.5 has strictly positive extended
energy. For the globally constructed class data G039 this value is finite. -/
theorem gh_class_variational_pos_iff_no_integer_criterion {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hD : 0 ≤ D) :
    0 < ghClassVariationalMinimum m T r P s D ↔
      ¬ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧ finiteGHIntegerCriterion m T r q := by
  rw [gh_class_variational_pos_iff_no_zero_seed hm hT hr hrm D,
    gh_class_zero_seed_iff_integer_criterion hm hT hr hrm D hD]

/-- The arithmetic criterion is also equivalent to true equality of the
integer and relaxed minima at a size in the class; the seed in the
definition was not assumed to minimize either objective. -/
theorem gh_class_variational_eq_zero_iff_integer_minimum_eq {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hD : 0 ≤ D) :
    ghClassVariationalMinimum m T r P s D = 0 ↔
      ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧
        integerMinimum m T q r = relaxedMinimum m T q r := by
  rw [gh_class_variational_eq_zero_iff_integer_criterion hm hT hr hrm D hD]
  constructor
  · rintro ⟨q, hq, hmod, hcrit⟩
    have hq1 : 1 ≤ q := by nlinarith
    exact ⟨q, hq, hmod, (finite_gh_integer_minimum_eq_iff hm hT hq1 hr hrm).mpr hcrit⟩
  · rintro ⟨q, hq, hmod, heq⟩
    have hq1 : 1 ≤ q := by nlinarith
    exact ⟨q, hq, hmod, (finite_gh_integer_minimum_eq_iff hm hT hq1 hr hrm).mp heq⟩

/-- Strict class positivity is equivalent to the absence of true relaxed
attainment by the integer minimum anywhere beyond the common GH threshold. -/
theorem gh_class_variational_pos_iff_no_integer_minimum_eq {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hD : 0 ≤ D) :
    0 < ghClassVariationalMinimum m T r P s D ↔
      ¬ ∃ q : ℕ, 2*m*T ≤ q ∧ q % P = s ∧
        integerMinimum m T q r = relaxedMinimum m T q r := by
  rw [← gh_class_variational_eq_zero_iff_integer_minimum_eq hm hT hr hrm D hD]
  exact ⟨fun hp hz => (ne_of_gt hp) hz,
    fun hz => lt_of_le_of_ne (gh_class_variational_nonneg (by omega) (by omega) D)
      (Ne.symm hz)⟩

end DegreeSix.GeneralTensor
