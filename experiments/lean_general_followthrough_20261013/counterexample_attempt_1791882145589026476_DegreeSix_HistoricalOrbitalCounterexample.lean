import DegreeSix.GeneralCPProfiles
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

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

end DegreeSix.HistoricalOrbitalCounterexample
