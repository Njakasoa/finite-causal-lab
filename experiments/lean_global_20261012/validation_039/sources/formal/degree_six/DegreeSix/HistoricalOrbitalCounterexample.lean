import DegreeSix.GeneralCPProfiles
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.HistoricalOrbitalCounterexample
open scoped BigOperators
open DegreeSix.GeneralCP
open DegreeSix.GeneralPopulation.IG

/-- Four high labels followed by seven low labels, in each of three modes. -/
def side (_ : Fin 3) (i : Fin 11) : Fin 2 :=
  if i.val < 4 then 1 else 0

/-- Historical m11,T3,r4 example. Mode 0 has one 2, mode 1 has exactly
    one marked high and four marked lows, mode 2 has four marked highs. -/
def count (t : Fin 3) (i : Fin 11) : ℕ :=
  if t.val = 0 then
    if i.val = 0 then 2 else if i.val < 4 then 1 else 0
  else if t.val = 1 then
    if i.val = 0 ∨ 4 ≤ i.val ∧ i.val < 8 then 1 else 0
  else
    if i.val < 5 then 1 else 0

def profile (t : Fin 3) (i : Fin 11) : ℝ :=
  (count t i : ℝ) - if side t i = 1 then 5/6 else 5/21

def degreeNat (t : Fin 3) (i : Fin 11) : ℕ :=
  if side t i = 1 then 23 + count t i else 27 + count t i

theorem side_count (t : Fin 3) :
    (∑ i : Fin 11, (side t i).val) = 4 := by
  fin_cases t <;> norm_num [side, Fin.sum_univ_succ]

theorem row_count (t : Fin 3) :
    (∑ i : Fin 11, count t i) = 5 := by
  fin_cases t <;> norm_num [Fin.sum_univ_succ, count] <;> decide

theorem high_count_total :
    (∑ t : Fin 3, ∑ i : Fin 11,
      if side t i = 1 then count t i else 0) = 10 := by
  norm_num [side, count, Fin.sum_univ_succ]

/-- Counts in each fixed mode and type differ by at most one. -/
theorem block_balanced (t : Fin 3) (i j : Fin 11)
    (hsame : side t i = side t j) : count t i ≤ count t j + 1 := by
  fin_cases t <;> fin_cases i <;> fin_cases j <;>
    norm_num [side, count] at *

theorem profile_degree_nat (t : Fin 3) (i : Fin 11) :
    igProfileDegree 11 3 4 29 side profile t i = (degreeNat t i : ℝ) := by
  fin_cases t <;> fin_cases i <;>
    norm_num [igProfileDegree, igRelaxedDegree, relaxedHighDegree,
      relaxedLowDegree, finiteLowerMass, layerIndex, layerRemainder,
      lowSize, profile, degreeNat, side, count]

theorem profile_centered (t : Fin 3) :
    (∑ i : Fin 11, profile t i) = 0 := by
  have hn : (∑ i : Fin 11, (count t i : ℝ)) = 5 := by
    exact_mod_cast row_count t
  have hf : (∑ i : Fin 11,
      if side t i = 1 then (5/6 : ℝ) else 5/21) = 5 := by
    norm_num [side, Fin.sum_univ_succ]
  simp only [profile, Finset.sum_sub_distrib, hn, hf]
  ring

theorem profile_high_centered :
    (∑ t : Fin 3, ∑ i : Fin 11,
      if side t i = 1 then profile t i else 0) = 0 := by
  norm_num [profile, count, side, Fin.sum_univ_succ]

theorem profile_quadratic_sum :
    (∑ t : Fin 3, ∑ i : Fin 11, (profile t i)^2) = 157/21 := by
  norm_num [profile, count, side, Fin.sum_univ_succ]

theorem norm_excess :
    (∑ t : Fin 3, ∑ i : Fin 11, (profile t i)^2) =
      3 * (7 * (5/21 : ℝ) * (1-5/21) +
        4 * (5/6 : ℝ) * (1-5/6)) + 2 := by
  rw [profile_quadratic_sum]
  norm_num

theorem cp_feasible_at_29 : IGProfileFeasible 11 3 4 29 side profile := by
  have ha : 0 ≤ finiteLowerMass 11 3 4 29 := by
    norm_num [finiteLowerMass, layerIndex, layerRemainder]
  have hb : 0 ≤ finiteUpperMass 11 3 4 29 := by
    norm_num [finiteUpperMass, layerIndex, layerRemainder]
  apply (ig_profile_feasible_iff (by omega) (by omega) (by omega)
    (by omega) 29 side side_count profile ha hb).mpr
  refine ⟨?_, profile_centered, profile_high_centered⟩
  intro t i
  rw [profile_degree_nat]
  refine ⟨⟨(degreeNat t i : ℤ), by norm_cast⟩, ?_, ?_⟩
  · exact_mod_cast Nat.zero_le (degreeNat t i)
  · fin_cases t <;> fin_cases i <;>
      norm_num [degreeNat, side, count]

/-- Both rational degree slopes become integral after 42 steps. -/
theorem slope_period_42 (t : Fin 3) (i : Fin 11) :
    DegreeSix.GeneralPopulation.CP.IntegerValued
      (igVertexSlope 11 3 4 side t i * (42 : ℝ)) := by
  by_cases hi : side t i = 1
  · refine ⟨35, ?_⟩
    norm_num [igVertexSlope, hi, highSlope0, layerIndex, layerRemainder]
  · refine ⟨40, ?_⟩
    norm_num [igVertexSlope, hi, lowSlope0, layerIndex, layerRemainder,
      lowSize]

/-- The exact CP seed persists throughout the historical q = 29 (mod 42)
    class once q is sufficiently large. -/
theorem profile_eventually_feasible_mod_42 :
    ∃ Q : ℕ, ∀ q : ℕ, Q ≤ q → q % 42 = 29 →
      IGProfileFeasible 11 3 4 q side profile := by
  exact ig_profile_eventually_of_feasible_seed (by omega) (by omega)
    (by omega) (by omega) (by omega) side side_count profile
    slope_period_42 (by decide) cp_feasible_at_29

/-- A mode permutation and one independent state permutation in each target
    mode. Disallowed moves receive zero weight in the orbital convex hull. -/
abbrev Move := Equiv.Perm (Fin 3) × (Fin 3 → Equiv.Perm (Fin 11))

def respectsSide (g : Move) : Prop :=
  ∀ t i, side t ((g.2 t) i) = side t i

def movedCount (g : Move) (t : Fin 3) (i : Fin 11) : ℕ :=
  count (g.1 t) ((g.2 t) i)

def highCount (η : Fin 3 → Fin 11 → ℝ) (t : Fin 3) : ℝ :=
  ∑ i : Fin 11, if side t i = 1 then η t i else 0

def MinimalShape (η : Fin 3 → Fin 11 → ℝ) : Prop :=
  (∀ t i, η t i = 0 ∨ η t i = 1) ∧
  (∀ t, (∑ i : Fin 11, η t i) = 5) ∧
  (∑ t : Fin 3, highCount η t) = 10

def InOrbitalConvexHull (η : Fin 3 → Fin 11 → ℝ) : Prop :=
  ∃ k : ℕ, ∃ v : Fin k → Move, ∃ w : Fin k → ℝ,
    (∀ a, respectsSide (v a)) ∧
    (∀ a, 0 ≤ w a) ∧
    (∑ a, w a) = 1 ∧
    (∀ t i, η t i = ∑ a, w a * (movedCount (v a) t i : ℝ))

theorem mode_one_binary (i : Fin 11) : count 1 i ≤ 1 := by
  fin_cases i <;> norm_num [count]

theorem mode_one_high :
    (∑ i : Fin 11, if side 1 i = 1 then count 1 i else 0) = 1 := by
  norm_num [side, count, Fin.sum_univ_succ]

theorem moved_row (g : Move) (t : Fin 3) :
    (∑ i : Fin 11, movedCount g t i) = 5 := by
  simpa only [movedCount] using
    (Equiv.sum_comp (g.2 t) (fun i : Fin 11 => count (g.1 t) i)).trans
      (row_count (g.1 t))

theorem moved_mode_one_high (g : Move) (hg : respectsSide g)
    (t : Fin 3) (ht : g.1 t = 1) :
    (∑ i : Fin 11, if side t i = 1 then movedCount g t i else 0) = 1 := by
  have hs (i : Fin 11) : side t i = side 1 ((g.2 t) i) := by
    rw [← hg t i]
    rfl
  calc
    _ = ∑ i : Fin 11,
        if side 1 ((g.2 t) i) = 1 then count 1 ((g.2 t) i) else 0 := by
          apply Finset.sum_congr rfl
          intro i _
          rw [hs i]
          simp [movedCount, ht]
    _ = ∑ i : Fin 11, if side 1 i = 1 then count 1 i else 0 := by
      exact Equiv.sum_comp (g.2 t)
        (fun i : Fin 11 => if side 1 i = 1 then count 1 i else 0)
    _ = 1 := mode_one_high

/-- Every binary row profile of total five and global high count ten is
    excluded from the full convex hull of allowed mode/state permutations.
    This is stronger than excluding only the historically minimal profiles. -/
theorem no_minimal_shape_in_orbitope (η : Fin 3 → Fin 11 → ℝ)
    (hη : MinimalShape η) : ¬ InOrbitalConvexHull η := by
  rintro ⟨k, v, w, hvalid, hw, hmass, hconv⟩
  have hsome : ∃ a : Fin k, 0 < w a := by
    by_contra h
    push Not at h
    have hz (a : Fin k) : w a = 0 := le_antisymm (h a) (hw a)
    have : (∑ a : Fin k, w a) = 0 := by simp [hz]
    linarith
  obtain ⟨a, hapos⟩ := hsome
  let g : Move := v a
  have hgvalid : respectsSide g := hvalid a
  let t : Fin 3 := g.1.symm 1
  have ht : g.1 t = 1 := g.1.apply_symm_apply 1
  have hpoint (i : Fin 11) : (movedCount g t i : ℝ) ≤ η t i := by
    rcases hη.1 t i with hi | hi
    · have hsum :
          (∑ a' : Fin k, w a' * (movedCount (v a') t i : ℝ)) = 0 := by
        rw [← hconv t i, hi]
      have hz := (Finset.sum_eq_zero_iff_of_nonneg
        (s := (Finset.univ : Finset (Fin k)))
        (fun a' _ => mul_nonneg (hw a') (Nat.cast_nonneg _))).mp hsum
          a (Finset.mem_univ a)
      have hcountzero : (movedCount g t i : ℝ) = 0 :=
        (mul_eq_zero.mp hz).resolve_left (ne_of_gt hapos)
      rw [hi, hcountzero]
    · have hc : movedCount g t i ≤ 1 := by
        simpa [movedCount, ht] using mode_one_binary ((g.2 t) i)
      rw [hi]
      exact_mod_cast hc
  have hrow : (∑ i : Fin 11, (movedCount g t i : ℝ)) =
      ∑ i : Fin 11, η t i := by
    calc
      _ = ((∑ i : Fin 11, movedCount g t i : ℕ) : ℝ) := by
        simp only [Nat.cast_sum]
      _ = 5 := by rw [moved_row]; norm_num
      _ = _ := (hη.2.1 t).symm
  have heq (i : Fin 11) : (movedCount g t i : ℝ) = η t i :=
    (Finset.sum_eq_sum_iff_of_le (s := (Finset.univ : Finset (Fin 11)))
      (fun i _ => hpoint i)).mp hrow i (Finset.mem_univ i)
  have hhighone : highCount η t = 1 := by
    calc
      _ = ∑ i : Fin 11,
          if side t i = 1 then (movedCount g t i : ℝ) else 0 := by
            unfold highCount
            apply Finset.sum_congr rfl
            intro i _
            by_cases hi : side t i = 1 <;> simp [hi, heq i]
      _ = 1 := by exact_mod_cast moved_mode_one_high g hgvalid t ht
  have hle (s : Fin 3) (i : Fin 11) : η s i ≤ 1 := by
    rcases hη.1 s i with hi | hi <;> simp [hi]
  have hhighbound (s : Fin 3) : highCount η s ≤ 4 := by
    have hexpr : highCount η s = η s 0 + η s 1 + η s 2 + η s 3 := by
      norm_num [highCount, side, Fin.sum_univ_succ]
      ring
    rw [hexpr]
    linarith [hle s 0, hle s 1, hle s 2, hle s 3]
  have hothers :
      (∑ s ∈ (Finset.univ : Finset (Fin 3)).erase t, highCount η s) ≤ 8 := by
    calc
      _ ≤ ∑ s ∈ (Finset.univ : Finset (Fin 3)).erase t, (4 : ℝ) :=
        Finset.sum_le_sum (fun s _ => hhighbound s)
      _ = 8 := by simp; norm_num
  have hsplit := (Finset.univ : Finset (Fin 3)).sum_erase_add
    (highCount η) (Finset.mem_univ t)
  linarith [hη.2.2]

def fractionalPart (i : Fin 11) : ℝ :=
  if i.val < 4 then 5/6 else 5/21

/-- Exact one-row expansion around the two relaxed fractional parts. -/
theorem row_norm_identity (u : Fin 11 → ℝ) :
    (∑ i : Fin 11, (u i - fractionalPart i)^2) =
      (∑ i : Fin 11, ((u i)^2 - u i)) +
      11/21 * (∑ i : Fin 11, u i) -
      25/21 * (∑ i : Fin 11, if i.val < 4 then u i else 0) +
      200/63 := by
  norm_num [fractionalPart, Fin.sum_univ_succ]
  ring

def integerProfile (n : Fin 3 → Fin 11 → ℤ) (t : Fin 3)
    (i : Fin 11) : ℝ := (n t i : ℝ) - fractionalPart i

/-- GM's N0 identity for *all* integer marked-count arrays in this class.
    The only input is the mode sums and the global high sum; no balancing
    premise or profile enumeration is hidden. -/
theorem integer_norm_identity (n : Fin 3 → Fin 11 → ℤ)
    (hrow : ∀ t, (∑ i : Fin 11, n t i) = 5)
    (hhigh : (∑ t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then n t i else 0) = 10) :
    (∑ t : Fin 3, ∑ i : Fin 11, (integerProfile n t i)^2) =
      115/21 + ∑ t : Fin 3, ∑ i : Fin 11,
        ((n t i : ℝ)^2 - (n t i : ℝ)) := by
  have hrowR (t : Fin 3) : (∑ i : Fin 11, (n t i : ℝ)) = 5 := by
    exact_mod_cast hrow t
  have hhighR : (∑ t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then (n t i : ℝ) else 0) = 10 := by
    exact_mod_cast hhigh
  unfold integerProfile
  simp_rw [row_norm_identity]
  simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib,
    ← Finset.mul_sum, hrowR, hhighR]
  norm_num [Fin.sum_univ_succ]
  ring

theorem integer_square_gap_nonnegative (z : ℤ) :
    0 ≤ (z : ℝ)^2 - (z : ℝ) := by
  have h : z ≤ 0 ∨ 1 ≤ z := by omega
  rcases h with h | h
  · have hz : (z : ℝ) ≤ 0 := by exact_mod_cast h
    nlinarith [sq_nonneg (z : ℝ)]
  · have hz : (1 : ℝ) ≤ z := by exact_mod_cast h
    nlinarith [sq_nonneg ((z : ℝ) - 1)]

/-- Every integer profile attaining N0 has only zero/one marked counts.
    Thus `MinimalShape` covers every integer minimum with these moments. -/
theorem integer_minimum_has_minimal_shape (n : Fin 3 → Fin 11 → ℤ)
    (hrow : ∀ t, (∑ i : Fin 11, n t i) = 5)
    (hhigh : (∑ t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then n t i else 0) = 10)
    (hnorm : (∑ t : Fin 3, ∑ i : Fin 11,
      (integerProfile n t i)^2) = 115/21) :
    MinimalShape (fun t i => (n t i : ℝ)) := by
  have hsum : (∑ t : Fin 3, ∑ i : Fin 11,
      ((n t i : ℝ)^2 - (n t i : ℝ))) = 0 := by
    have hid := integer_norm_identity n hrow hhigh
    linarith
  have hnonneg (t : Fin 3) (i : Fin 11) :
      0 ≤ (n t i : ℝ)^2 - (n t i : ℝ) :=
    integer_square_gap_nonnegative (n t i)
  have hzero (t : Fin 3) (i : Fin 11) :
      (n t i : ℝ)^2 - (n t i : ℝ) = 0 := by
    have ht := (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset (Fin 3)))
      (fun t _ => Finset.sum_nonneg (fun i _ => hnonneg t i))).mp hsum
        t (Finset.mem_univ t)
    exact (Finset.sum_eq_zero_iff_of_nonneg
      (s := (Finset.univ : Finset (Fin 11)))
      (fun i _ => hnonneg t i)).mp ht i (Finset.mem_univ i)
  refine ⟨?_, ?_, ?_⟩
  · intro t i
    have hfactor : (n t i : ℝ) * ((n t i : ℝ) - 1) = 0 := by
      nlinarith [hzero t i]
    rcases mul_eq_zero.mp hfactor with h0 | h1
    · exact Or.inl h0
    · exact Or.inr (by linarith)
  · intro t
    change (∑ i : Fin 11, (n t i : ℝ)) = 5
    exact_mod_cast hrow t
  · change (∑ t : Fin 3, ∑ i : Fin 11,
        if side t i = 1 then (n t i : ℝ) else 0) = 10
    have hh : (∑ t : Fin 3, ∑ i : Fin 11,
        if i.val < 4 then (n t i : ℝ) else 0) = 10 := by
      exact_mod_cast hhigh
    simpa [side] using hh

/-- The affine translate of the count orbit by the typewise fractional parts.
    For side-preserving moves this is exactly the orbit of `profile`. -/
def movedProfile (g : Move) (t : Fin 3) (i : Fin 11) : ℝ :=
  (movedCount g t i : ℝ) - fractionalPart i

def InProfileOrbitalConvexHull (δ : Fin 3 → Fin 11 → ℝ) : Prop :=
  ∃ k : ℕ, ∃ v : Fin k → Move, ∃ w : Fin k → ℝ,
    (∀ a, respectsSide (v a)) ∧
    (∀ a, 0 ≤ w a) ∧
    (∑ a, w a) = 1 ∧
    (∀ t i, δ t i = ∑ a, w a * movedProfile (v a) t i)

theorem moved_profile_eq_permutation (g : Move) (hg : respectsSide g)
    (t : Fin 3) (i : Fin 11) :
    movedProfile g t i = profile (g.1 t) ((g.2 t) i) := by
  have hs : side (g.1 t) ((g.2 t) i) = side t i := by
    simpa [side] using hg t i
  unfold movedProfile profile movedCount fractionalPart
  by_cases hi : i.val < 4
  · have hg' : ((g.2 t) i).val < 4 := by
      simpa [side, hi] using hs
    simp [hi, hg', side]
  · have hg' : ¬ ((g.2 t) i).val < 4 := by
      simpa [side, hi] using hs
    simp [hi, hg', side]

theorem profile_hull_implies_count_hull (n : Fin 3 → Fin 11 → ℤ)
    (h : InProfileOrbitalConvexHull (integerProfile n)) :
    InOrbitalConvexHull (fun t i => (n t i : ℝ)) := by
  rcases h with ⟨k, v, w, hv, hw, hmass, hδ⟩
  refine ⟨k, v, w, hv, hw, hmass, ?_⟩
  intro t i
  have he := hδ t i
  change (n t i : ℝ) - fractionalPart i =
    ∑ a : Fin k, w a * ((movedCount (v a) t i : ℝ) - fractionalPart i) at he
  simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul,
    hmass, one_mul] at he
  linarith

/-- FCL-135 in the exact integer-profile signature: no profile of norm N0,
    with the required mode and high moments, lies in this feasible witness's
    entire orbital convex hull. -/
theorem no_integer_minimal_profile_in_orbitope (n : Fin 3 → Fin 11 → ℤ)
    (hrow : ∀ t, (∑ i : Fin 11, n t i) = 5)
    (hhigh : (∑ t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then n t i else 0) = 10)
    (hnorm : (∑ t : Fin 3, ∑ i : Fin 11,
      (integerProfile n t i)^2) = 115/21) :
    ¬ InProfileOrbitalConvexHull (integerProfile n) := by
  intro h
  exact no_minimal_shape_in_orbitope (fun t i => (n t i : ℝ))
    (integer_minimum_has_minimal_shape n hrow hhigh hnorm)
    (profile_hull_implies_count_hull n h)

def baseDegree (i : Fin 11) : ℤ := if i.val < 4 then 23 else 27

theorem relaxed_degree_at_29 (_t : Fin 3) (i : Fin 11) :
    igRelaxedDegree 11 3 4 29 side _t i =
      (baseDegree i : ℝ) + fractionalPart i := by
  fin_cases i <;>
    norm_num [igRelaxedDegree, relaxedHighDegree, relaxedLowDegree,
      finiteLowerMass, layerIndex, layerRemainder, lowSize, side,
      baseDegree, fractionalPart]

theorem fractional_row_sum :
    (∑ i : Fin 11, fractionalPart i) = 5 := by
  norm_num [fractionalPart, Fin.sum_univ_succ]

theorem fractional_high_total :
    (∑ _t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then fractionalPart i else 0) = 10 := by
  norm_num [fractionalPart, Fin.sum_univ_succ]

/-- Every feasible CP profile in the residue class has the same fractional
    charge lattice, with marked counts referred to the q=29 base degrees. -/
theorem integer_data_of_cp_mod_42 (q : ℕ) (δ : Fin 3 → Fin 11 → ℝ)
    (hmod : q % 42 = 29)
    (hfeas : IGProfileFeasible 11 3 4 q side δ) :
    ∃ n : Fin 3 → Fin 11 → ℤ,
      (∀ t i, δ t i = integerProfile n t i) ∧
      (∀ t, (∑ i : Fin 11, n t i) = 5) ∧
      (∑ t : Fin 3, ∑ i : Fin 11,
        if i.val < 4 then n t i else 0) = 10 := by
  have hcopy := hfeas
  obtain ⟨A0, A1, haeq, hbeq, _⟩ := hcopy
  have ha : 0 ≤ finiteLowerMass 11 3 4 q := by
    rw [← haeq]
    exact_mod_cast Nat.zero_le (tensorMass A0)
  have hb : 0 ≤ finiteUpperMass 11 3 4 q := by
    rw [← hbeq]
    exact_mod_cast Nat.zero_le (tensorMass A1)
  obtain ⟨hbound, hcenter, hhigh⟩ :=
    (ig_profile_feasible_iff (by omega) (by omega) (by omega)
      (by omega) q side side_count δ ha hb).mp hfeas
  have hwhole (t : Fin 3) (i : Fin 11) :
      DegreeSix.GeneralPopulation.CP.IntegerValued
        (igProfileDegree 11 3 4 29 side δ t i) := by
    have hdq := (hbound t i).1
    rw [ig_profile_degree_affine (by omega) (by omega) (by omega)
      q side δ t i] at hdq
    have hres := (DegreeSix.GeneralPopulation.CP.affine_integer_residue_iff
      (slope_period_42 t i) hmod).mp hdq
    rw [ig_profile_degree_affine (by omega) (by omega) (by omega)
      29 side δ t i]
    exact hres
  choose D hD using hwhole
  let n : Fin 3 → Fin 11 → ℤ := fun t i => D t i - baseDegree i
  have hδ (t : Fin 3) (i : Fin 11) : δ t i = integerProfile n t i := by
    have hd := hD t i
    have hr := relaxed_degree_at_29 t i
    unfold igProfileDegree at hd
    rw [hr] at hd
    unfold integerProfile n
    push_cast
    linarith
  have hn (t : Fin 3) (i : Fin 11) :
      (n t i : ℝ) = δ t i + fractionalPart i := by
    have h := hδ t i
    unfold integerProfile at h
    linarith
  have hrow (t : Fin 3) : (∑ i : Fin 11, n t i) = 5 := by
    have hr : (∑ i : Fin 11, (n t i : ℝ)) = 5 := by
      calc
        _ = ∑ i : Fin 11, (δ t i + fractionalPart i) := by
          apply Finset.sum_congr rfl
          intro i _
          exact hn t i
        _ = (∑ i : Fin 11, δ t i) +
            (∑ i : Fin 11, fractionalPart i) := Finset.sum_add_distrib
        _ = 5 := by rw [hcenter t, fractional_row_sum]; ring
    exact_mod_cast hr
  have hhδ : (∑ t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then δ t i else 0) = 0 := by
    simpa [side] using hhigh
  have hhR : (∑ t : Fin 3, ∑ i : Fin 11,
      if i.val < 4 then (n t i : ℝ) else 0) = 10 := by
    calc
      _ = (∑ t : Fin 3, ∑ i : Fin 11,
          if i.val < 4 then δ t i else 0) +
          (∑ t : Fin 3, ∑ i : Fin 11,
          if i.val < 4 then fractionalPart i else 0) := by
            rw [← Finset.sum_add_distrib]
            apply Finset.sum_congr rfl
            intro t _
            rw [← Finset.sum_add_distrib]
            apply Finset.sum_congr rfl
            intro i _
            by_cases hi : i.val < 4 <;> simp [hi, hn]
      _ = 10 := by rw [hhδ, fractional_high_total]; ring
  refine ⟨n, hδ, hrow, ?_⟩
  exact_mod_cast hhR

theorem integer_data_of_cp_at_29 (δ : Fin 3 → Fin 11 → ℝ)
    (hfeas : IGProfileFeasible 11 3 4 29 side δ) :
    ∃ n : Fin 3 → Fin 11 → ℤ,
      (∀ t i, δ t i = integerProfile n t i) ∧
      (∀ t, (∑ i : Fin 11, n t i) = 5) ∧
      (∑ t : Fin 3, ∑ i : Fin 11,
        if i.val < 4 then n t i else 0) = 10 := by
  exact integer_data_of_cp_mod_42 29 δ (by decide) hfeas

/-- On the whole residue class, a feasible minimum-norm profile cannot
    belong to the full orbit convex hull of the feasible excess-two witness. -/
theorem no_cp_minimal_profile_in_orbitope_mod_42
    (q : ℕ) (δ : Fin 3 → Fin 11 → ℝ)
    (hmod : q % 42 = 29)
    (hfeas : IGProfileFeasible 11 3 4 q side δ)
    (hnorm : (∑ t : Fin 3, ∑ i : Fin 11, (δ t i)^2) = 115/21) :
    ¬ InProfileOrbitalConvexHull δ := by
  obtain ⟨n, hδ, hrow, hhigh⟩ :=
    integer_data_of_cp_mod_42 q δ hmod hfeas
  have he : δ = integerProfile n := funext fun t => funext fun i => hδ t i
  have hn : (∑ t : Fin 3, ∑ i : Fin 11,
      (integerProfile n t i)^2) = 115/21 := by
    simpa only [he] using hnorm
  intro h
  have hh : InProfileOrbitalConvexHull (integerProfile n) := by
    simpa only [he] using h
  exact (no_integer_minimal_profile_in_orbitope n hrow hhigh hn) hh

theorem no_cp_minimal_profile_in_orbitope_at_29 (δ : Fin 3 → Fin 11 → ℝ)
    (hfeas : IGProfileFeasible 11 3 4 29 side δ)
    (hnorm : (∑ t : Fin 3, ∑ i : Fin 11, (δ t i)^2) = 115/21) :
    ¬ InProfileOrbitalConvexHull δ :=
  no_cp_minimal_profile_in_orbitope_mod_42 29 δ (by decide) hfeas hnorm

end DegreeSix.HistoricalOrbitalCounterexample
