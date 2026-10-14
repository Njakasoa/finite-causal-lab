import DegreeSix.TensorNorm
import Mathlib.Analysis.SpecialFunctions.Pow.Real

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

/-- A cell has one state in each of the `T` modes, in temporal order. -/
abbrev Cell (m T : ℕ) := Fin T → Fin m
abbrev Potential (m T : ℕ) := Fin T → Fin m → ℝ
abbrev RealTensor (m T : ℕ) := Cell m T → ℝ
abbrev IntegerTensor (m T : ℕ) := Cell m T → ℕ

/-- The positive product of `T` independent `ℓ_T` unit vectors in GH.1. -/
def unitDomain (m T : ℕ) : Set (Potential m T) :=
  {x | (∀ t i, 0 ≤ x t i) ∧ ∀ t, (∑ i, (x t i) ^ T) = 1}

/-- The closed product of probability simplices, including its boundary. -/
def probabilityDomain (m T : ℕ) : Set (Potential m T) :=
  {p | (∀ t i, 0 ≤ p t i) ∧ ∀ t, (∑ i, p t i) = 1}

def basisProfile {m T : ℕ} (i₀ : Fin m) : Potential m T :=
  fun _ i => if i = i₀ then 1 else 0

theorem basis_profile_mem {m T : ℕ} (hT : 0 < T) (i₀ : Fin m) :
    basisProfile (T := T) i₀ ∈ unitDomain m T := by
  constructor
  · intro t i
    unfold basisProfile
    split <;> norm_num
  · intro t
    simp [basisProfile, ite_pow, zero_pow (Nat.ne_of_gt hT)]

theorem unit_domain_nonempty {m T : ℕ} (hm : 0 < m) (hT : 0 < T) :
    (unitDomain m T).Nonempty :=
  ⟨basisProfile ⟨0, hm⟩, basis_profile_mem hT ⟨0, hm⟩⟩

theorem unit_domain_closed (m T : ℕ) : IsClosed (unitDomain m T) := by
  unfold unitDomain
  simp only [Set.ofPred_and, Set.ofPred_forall]
  refine (isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_le continuous_const (by fun_prop)))).inter ?_
  exact isClosed_iInter (fun t => isClosed_eq (by fun_prop) continuous_const)

theorem unit_coordinate_bounds {m T : ℕ} (hT : 0 < T)
    {x : Potential m T} (hx : x ∈ unitDomain m T)
    (t : Fin T) (i : Fin m) : 0 ≤ x t i ∧ x t i ≤ 1 := by
  refine ⟨hx.1 t i, ?_⟩
  have h : (x t i) ^ T ≤ 1 := by
    rw [← hx.2 t]
    exact Finset.single_le_sum (fun j _ => pow_nonneg (hx.1 t j) T) (Finset.mem_univ i)
  exact le_of_pow_le_pow_left₀ (Nat.ne_of_gt hT) (by norm_num) (by simpa using h)

theorem unit_domain_compact {m T : ℕ} (hT : 0 < T) :
    IsCompact (unitDomain m T) := by
  apply (isCompact_Icc (a := (0 : Potential m T)) (b := (fun _ _ => 1))).of_isClosed_subset
    (unit_domain_closed m T)
  intro x hx
  exact ⟨fun t i => (unit_coordinate_bounds hT hx t i).1,
    fun t i => (unit_coordinate_bounds hT hx t i).2⟩

theorem probability_domain_closed (m T : ℕ) :
    IsClosed (probabilityDomain m T) := by
  unfold probabilityDomain
  simp only [Set.ofPred_and, Set.ofPred_forall]
  refine (isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_le continuous_const (by fun_prop)))).inter ?_
  exact isClosed_iInter (fun t => isClosed_eq (by fun_prop) continuous_const)

theorem probability_coordinate_bounds {m T : ℕ}
    {p : Potential m T} (hp : p ∈ probabilityDomain m T)
    (t : Fin T) (i : Fin m) : 0 ≤ p t i ∧ p t i ≤ 1 := by
  refine ⟨hp.1 t i, ?_⟩
  rw [← hp.2 t]
  exact Finset.single_le_sum (fun j _ => hp.1 t j) (Finset.mem_univ i)

theorem probability_domain_compact (m T : ℕ) :
    IsCompact (probabilityDomain m T) := by
  apply (isCompact_Icc (a := (0 : Potential m T)) (b := (fun _ _ => 1))).of_isClosed_subset
    (probability_domain_closed m T)
  intro p hp
  exact ⟨fun t i => (probability_coordinate_bounds hp t i).1,
    fun t i => (probability_coordinate_bounds hp t i).2⟩

/-- The genuine multilinear form, without diagonal or symmetry restriction. -/
def evaluate {m T : ℕ} (A : RealTensor m T) (x : Potential m T) : ℝ :=
  ∑ e, A e * ∏ t, x t (e t)

theorem evaluate_continuous {m T : ℕ} (A : RealTensor m T) :
    Continuous (evaluate A) := by
  unfold evaluate
  fun_prop

/-- GH.1, represented as the real supremum of the genuine multilinear form. -/
def norm {m T : ℕ} (A : RealTensor m T) : ℝ :=
  sSup (evaluate A '' unitDomain m T)

theorem norm_maximizer {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) :
    ∃ x, x ∈ unitDomain m T ∧ IsMaxOn (evaluate A) (unitDomain m T) x ∧
      norm A = evaluate A x := by
  obtain ⟨x, hx, hmax⟩ := (unit_domain_compact hT).exists_isMaxOn
    (unit_domain_nonempty hm hT) (evaluate_continuous A).continuousOn
  have hg : IsGreatest (evaluate A '' unitDomain m T) (evaluate A x) := by
    refine ⟨Set.mem_image_of_mem _ hx, ?_⟩
    rintro v ⟨y, hy, rfl⟩
    exact hmax hy
  exact ⟨x, hx, hmax, hg.csSup_eq⟩

theorem evaluate_le_norm {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) {x : Potential m T} (hx : x ∈ unitDomain m T) :
    evaluate A x ≤ norm A := by
  obtain ⟨y, hy, hmax, he⟩ := norm_maximizer hm hT A
  rw [he]
  exact hmax hx

/-- Coordinatewise `T`-th powers, from amplitudes to probabilities. -/
def powerCoordinates {m T : ℕ} (x : Potential m T) : Potential m T :=
  fun t i => (x t i) ^ T

/-- Coordinatewise nonnegative `T`-th roots, from probabilities to amplitudes. -/
def rootCoordinates {m T : ℕ} (p : Potential m T) : Potential m T :=
  fun t i => (p t i) ^ ((T : ℝ)⁻¹)

theorem root_power {T : ℕ} (hT : 0 < T) {x : ℝ} (hx : 0 ≤ x) :
    (x ^ T) ^ ((T : ℝ)⁻¹) = x :=
  Real.pow_rpow_inv_natCast hx (Nat.ne_of_gt hT)

theorem power_root {T : ℕ} (hT : 0 < T) {x : ℝ} (hx : 0 ≤ x) :
    (x ^ ((T : ℝ)⁻¹)) ^ T = x :=
  Real.rpow_inv_natCast_pow hx (Nat.ne_of_gt hT)

theorem power_coordinates_mem {m T : ℕ} {x : Potential m T}
    (hx : x ∈ unitDomain m T) :
    powerCoordinates x ∈ probabilityDomain m T := by
  constructor
  · intro t i
    exact pow_nonneg (hx.1 t i) T
  · exact hx.2

theorem root_coordinates_mem {m T : ℕ} (hT : 0 < T)
    {p : Potential m T} (hp : p ∈ probabilityDomain m T) :
    rootCoordinates p ∈ unitDomain m T := by
  constructor
  · intro t i
    exact Real.rpow_nonneg (hp.1 t i) _
  · intro t
    simpa only [rootCoordinates, power_root hT (hp.1 t _)] using hp.2 t

theorem root_power_coordinates {m T : ℕ} (hT : 0 < T)
    {x : Potential m T} (hx : ∀ t i, 0 ≤ x t i) :
    rootCoordinates (powerCoordinates x) = x := by
  funext t i
  exact root_power hT (hx t i)

theorem power_root_coordinates {m T : ℕ} (hT : 0 < T)
    {p : Potential m T} (hp : ∀ t i, 0 ≤ p t i) :
    powerCoordinates (rootCoordinates p) = p := by
  funext t i
  exact power_root hT (hp t i)

/-- The exact geometric-mean objective of GH in probability coordinates. -/
def probabilityObjective {m T : ℕ} (A : RealTensor m T)
    (p : Potential m T) : ℝ :=
  ∑ e, A e * ∏ t, (p t (e t)) ^ ((T : ℝ)⁻¹)

theorem probability_objective_eq_evaluate {m T : ℕ}
    (A : RealTensor m T) (p : Potential m T) :
    probabilityObjective A p = evaluate A (rootCoordinates p) := rfl

theorem probability_objective_on_powers {m T : ℕ} (hT : 0 < T)
    (A : RealTensor m T) {x : Potential m T} (hx : ∀ t i, 0 ≤ x t i) :
    probabilityObjective A (powerCoordinates x) = evaluate A x := by
  rw [probability_objective_eq_evaluate, root_power_coordinates hT hx]

theorem probability_objective_le_norm {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) {p : Potential m T}
    (hp : p ∈ probabilityDomain m T) :
    probabilityObjective A p ≤ norm A := by
  rw [probability_objective_eq_evaluate]
  exact evaluate_le_norm hm hT A (root_coordinates_mem hT hp)

/-- A true maximizer exists on the closed simplex, even for signed `A`. -/
theorem probability_norm_attained {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) :
    ∃ p, p ∈ probabilityDomain m T ∧ probabilityObjective A p = norm A ∧
      ∀ z, z ∈ probabilityDomain m T →
        probabilityObjective A z ≤ probabilityObjective A p := by
  obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT A
  refine ⟨powerCoordinates x, power_coordinates_mem hx, ?_, ?_⟩
  · rw [probability_objective_on_powers hT A hx.1, he]
  · intro z hz
    rw [probability_objective_on_powers hT A hx.1, ← he]
    exact probability_objective_le_norm hm hT A hz

/-- Equality of the two actual suprema, including boundary points. -/
theorem probability_sup_eq_norm {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A : RealTensor m T) :
    sSup (probabilityObjective A '' probabilityDomain m T) = norm A := by
  obtain ⟨p, hp, he, hmax⟩ := probability_norm_attained hm hT A
  have hg : IsGreatest (probabilityObjective A '' probabilityDomain m T)
      (probabilityObjective A p) := by
    refine ⟨Set.mem_image_of_mem _ hp, ?_⟩
    rintro v ⟨z, hz, rfl⟩
    exact hmax z hz
  rw [hg.csSup_eq, he]

/-- This coercion makes the same GH.1 norm available for incidence tensors. -/
def integerToReal {m T : ℕ} (A : IntegerTensor m T) : RealTensor m T :=
  fun e => (A e : ℝ)

theorem integer_probability_sup_eq_norm {m T : ℕ}
    (hm : 0 < m) (hT : 0 < T) (A : IntegerTensor m T) :
    sSup (probabilityObjective (integerToReal A) '' probabilityDomain m T) =
      norm (integerToReal A) :=
  probability_sup_eq_norm hm hT (integerToReal A)

end DegreeSix.GeneralTensor
