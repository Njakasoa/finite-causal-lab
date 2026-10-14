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

end DegreeSix.HistoricalOrbitalCounterexample
