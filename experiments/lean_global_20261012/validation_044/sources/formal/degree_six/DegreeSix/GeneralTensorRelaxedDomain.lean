import DegreeSix.GeneralTensorScalarReference
import Mathlib.Data.Set.Finite.Lemmas
import Mathlib.Topology.Order.Compact
import Mathlib.Tactic.FunProp

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators
open Filter

/-- Total mass of a tensor with an arbitrary number of independent modes. -/
def mass {m T : ℕ} (A : RealTensor m T) : ℝ := ∑ e, A e

def naturalMargin {m T : ℕ} (A : IntegerTensor m T)
    (t : Fin T) (i : Fin m) : ℕ :=
  ∑ e, if e t = i then A e else 0

def integerDomain (m T q r : ℕ) : Set (IntegerTensor m T) :=
  {A | (∑ e, A e) = m * q + r}

/-- GH's real relaxation: entries may be fractional, but every one-index
margin is integral. The finite witness type makes closedness transparent. -/
def relaxedDomain (m T q r : ℕ) : Set (RealTensor m T) :=
  {A | (∀ e, 0 ≤ A e) ∧ mass A = ((m * q + r : ℕ) : ℝ) ∧
    ∀ t i, ∃ d : Fin (m * q + r + 1), margin A t i = (d.val : ℝ)}

theorem mass_continuous {m T : ℕ} : Continuous (mass (m := m) (T := T)) := by
  unfold mass
  fun_prop

theorem margin_continuous {m T : ℕ} (t : Fin T) (i : Fin m) :
    Continuous (fun A : RealTensor m T => margin A t i) := by
  unfold margin
  apply continuous_finsetSum
  intro e _
  by_cases h : e t = i
  · simp only [h, ite_true]
    exact continuous_apply e
  · simp only [h, ite_false]
    exact continuous_const

theorem margin_bounds {m T : ℕ} {A : RealTensor m T}
    (hA : ∀ e, 0 ≤ A e) (t : Fin T) (i : Fin m) :
    0 ≤ margin A t i ∧ margin A t i ≤ mass A := by
  constructor
  · exact Finset.sum_nonneg (fun e _ => by split <;> simp_all only [le_refl])
  · apply Finset.sum_le_sum
    intro e _
    split <;> simp_all only [le_refl]

theorem sum_margins {m T : ℕ} (A : RealTensor m T) (t : Fin T) :
    (∑ i, margin A t i) = mass A := by
  unfold margin mass
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro e _
  simp

theorem integer_to_real_mass {m T : ℕ} (A : IntegerTensor m T) :
    mass (integerToReal A) = ((∑ e, A e : ℕ) : ℝ) := by
  simp only [mass, integerToReal, Nat.cast_sum]

theorem integer_to_real_margin {m T : ℕ} (A : IntegerTensor m T)
    (t : Fin T) (i : Fin m) :
    margin (integerToReal A) t i = (naturalMargin A t i : ℝ) := by
  simp only [margin, naturalMargin, integerToReal, Nat.cast_sum, Nat.cast_ite,
    Nat.cast_zero]

theorem natural_margin_le {m T : ℕ} (A : IntegerTensor m T)
    (t : Fin T) (i : Fin m) : naturalMargin A t i ≤ ∑ e, A e := by
  apply Finset.sum_le_sum
  intro e _
  split <;> simp

def spikeTensor {m T : ℕ} (q r : ℕ) (i₀ : Fin m) : IntegerTensor m T :=
  fun e => if e = (fun _ => i₀) then m * q + r else 0

theorem spike_tensor_mem {m T : ℕ} (q r : ℕ) (i₀ : Fin m) :
    spikeTensor (T := T) q r i₀ ∈ integerDomain m T q r := by
  simp [integerDomain, spikeTensor]

theorem cast_integer_mem_relaxed {m T q r : ℕ} {A : IntegerTensor m T}
    (hA : A ∈ integerDomain m T q r) :
    integerToReal A ∈ relaxedDomain m T q r := by
  refine ⟨fun e => Nat.cast_nonneg _, ?_, ?_⟩
  · rw [integer_to_real_mass, hA]
  · intro t i
    have h := natural_margin_le A t i
    rw [hA] at h
    exact ⟨⟨naturalMargin A t i, by omega⟩, integer_to_real_margin A t i⟩

theorem relaxed_domain_nonempty {m T q r : ℕ} (hm : 0 < m) :
    (relaxedDomain m T q r).Nonempty := by
  let i₀ : Fin m := ⟨0, hm⟩
  exact ⟨integerToReal (spikeTensor (T := T) q r i₀),
    cast_integer_mem_relaxed (spike_tensor_mem q r i₀)⟩

theorem relaxed_iff_integer_margins (m T q r : ℕ) (A : RealTensor m T) :
    A ∈ relaxedDomain m T q r ↔
      (∀ e, 0 ≤ A e) ∧ mass A = ((m * q + r : ℕ) : ℝ) ∧
        ∀ t i, ∃ d : ℕ, margin A t i = (d : ℝ) := by
  constructor
  · rintro ⟨hp, hm, hi⟩
    exact ⟨hp, hm, fun t i => let ⟨d, hd⟩ := hi t i; ⟨d.val, hd⟩⟩
  · rintro ⟨hp, hm, hi⟩
    refine ⟨hp, hm, fun t i => ?_⟩
    obtain ⟨d, hd⟩ := hi t i
    have hb := (margin_bounds hp t i).2
    rw [hm, hd] at hb
    have hn : d ≤ m * q + r := by exact_mod_cast hb
    exact ⟨⟨d, by omega⟩, hd⟩

theorem relaxed_domain_closed (m T q r : ℕ) :
    IsClosed (relaxedDomain m T q r) := by
  unfold relaxedDomain
  simp only [Set.ofPred_and, Set.ofPred_forall, Set.ofPred_exists]
  refine (isClosed_iInter (fun e => isClosed_le continuous_const (by fun_prop))).inter
    ((isClosed_eq mass_continuous continuous_const).inter ?_)
  exact isClosed_iInter (fun t => isClosed_iInter (fun i =>
    isClosed_iUnion_of_finite (fun _ => isClosed_eq (margin_continuous t i)
      continuous_const)))

theorem relaxed_domain_compact (m T q r : ℕ) :
    IsCompact (relaxedDomain m T q r) := by
  apply (isCompact_Icc (a := (0 : RealTensor m T))
    (b := (fun _ => ((m * q + r : ℕ) : ℝ)))).of_isClosed_subset
      (relaxed_domain_closed m T q r)
  intro A hA
  refine ⟨hA.1, fun e => ?_⟩
  rw [← hA.2.1]
  exact Finset.single_le_sum (fun e _ => hA.1 e) (Finset.mem_univ e)

theorem unit_cell_bounds {m T : ℕ} (hT : 0 < T)
    {x : Potential m T} (hx : x ∈ unitDomain m T) (e : Cell m T) :
    0 ≤ (∏ t, x t (e t)) ∧ (∏ t, x t (e t)) ≤ 1 := by
  constructor
  · exact Finset.prod_nonneg (fun t _ => hx.1 t (e t))
  · exact Finset.prod_le_one₀ (fun t _ => hx.1 t (e t))
      (fun t _ => (unit_coordinate_bounds hT hx t (e t)).2)

def coefficientDistance {m T : ℕ} (A B : RealTensor m T) : ℝ :=
  ∑ e, |A e - B e|

theorem evaluate_difference_bound {m T : ℕ} (hT : 0 < T)
    (A B : RealTensor m T) {x : Potential m T} (hx : x ∈ unitDomain m T) :
    evaluate A x ≤ evaluate B x + coefficientDistance A B := by
  unfold evaluate coefficientDistance
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_le_sum
  intro e _
  have hw := unit_cell_bounds hT hx e
  have h1 := mul_le_mul_of_nonneg_right (le_abs_self (A e - B e)) hw.1
  have h2 := mul_le_mul_of_nonneg_left hw.2 (abs_nonneg (A e - B e))
  nlinarith

theorem norm_difference_le {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A B : RealTensor m T) :
    norm A - norm B ≤ coefficientDistance A B := by
  obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT A
  have h := evaluate_difference_bound hT A B hx
  have hB := evaluate_le_norm hm hT B hx
  rw [he]
  linarith

theorem coefficient_distance_comm {m T : ℕ} (A B : RealTensor m T) :
    coefficientDistance A B = coefficientDistance B A := by
  unfold coefficientDistance
  apply Finset.sum_congr rfl
  intro e _
  exact abs_sub_comm _ _

theorem norm_difference_abs {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (A B : RealTensor m T) :
    |norm A - norm B| ≤ coefficientDistance A B := by
  have h1 := norm_difference_le hm hT A B
  have h2 := norm_difference_le hm hT B A
  rw [← coefficient_distance_comm A B] at h2
  exact abs_le.mpr ⟨by linarith, h1⟩

theorem coefficient_distance_continuous {m T : ℕ} (A : RealTensor m T) :
    Continuous (fun B => coefficientDistance B A) := by
  unfold coefficientDistance
  fun_prop

theorem coefficient_distance_self {m T : ℕ} (A : RealTensor m T) :
    coefficientDistance A A = 0 := by
  simp [coefficientDistance]

theorem norm_continuous {m T : ℕ} (hm : 0 < m) (hT : 0 < T) :
    Continuous (norm (m := m) (T := T)) := by
  apply continuous_iff_continuousAt.mpr
  intro A
  have hdist : Tendsto (fun B => coefficientDistance B A) (nhds A) (nhds 0) := by
    simpa only [coefficient_distance_self] using
      (coefficient_distance_continuous A).tendsto A
  have hz : Tendsto (fun B => |norm B - norm A|) (nhds A) (nhds 0) :=
    squeeze_zero (fun B => abs_nonneg _) (fun B => norm_difference_abs hm hT B A) hdist
  apply tendsto_iff_dist_tendsto_zero.mpr
  simpa only [Real.dist_eq] using hz

def relaxedMinimum (m T q r : ℕ) : ℝ :=
  sInf (norm '' relaxedDomain m T q r)

/-- The true GH relaxation has a minimizer even when its entries are not
integral. No balancing assumption appears in the domain or theorem. -/
theorem relaxed_minimum_attained {m T q r : ℕ} (hm : 0 < m) (hT : 0 < T) :
    ∃ A, A ∈ relaxedDomain m T q r ∧
      IsMinOn norm (relaxedDomain m T q r) A ∧
      relaxedMinimum m T q r = norm A := by
  obtain ⟨A, hA, hmin⟩ := (relaxed_domain_compact m T q r).exists_isMinOn
    (relaxed_domain_nonempty hm) (norm_continuous hm hT).continuousOn
  have hg : IsLeast (norm '' relaxedDomain m T q r) (norm A) := by
    refine ⟨Set.mem_image_of_mem _ hA, ?_⟩
    rintro v ⟨B, hB, rfl⟩
    exact hmin hB
  exact ⟨A, hA, hmin, hg.csInf_eq⟩

theorem relaxed_minimum_le {m T q r : ℕ} (hm : 0 < m) (hT : 0 < T)
    {A : RealTensor m T} (hA : A ∈ relaxedDomain m T q r) :
    relaxedMinimum m T q r ≤ norm A := by
  obtain ⟨B, hB, hmin, he⟩ := relaxed_minimum_attained hm hT
  rw [he]
  exact hmin hA

end DegreeSix.GeneralTensor
