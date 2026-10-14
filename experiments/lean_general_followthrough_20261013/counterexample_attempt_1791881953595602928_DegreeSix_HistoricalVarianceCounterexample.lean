import DegreeSix.GeneralPopulationConvex
import Mathlib.Algebra.Order.Chebyshev
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.HistoricalVarianceCounterexample
open scoped BigOperators
attribute [local simp] Nat.testBit_eq_decide_div_mod_eq

/-- The nine lower-layer pairs in the exact FCL-083 certificate. The upper
    cells are their complements. Bit `i` records the high label at mode `i`. -/
def pairMask : Fin 9 → ℕ := ![3, 5, 6, 9, 10, 12, 17, 18, 20]

def pairWeight : Fin 9 → ℝ :=
  ![1/10, 1/15, 1/30, 1/10, 2/15, 1/6, 2/15, 2/15, 2/15]

def pairHigh (a : Fin 9) (t : Fin 5) : Fin 2 :=
  if (pairMask a).testBit t.val then 1 else 0

def cellHigh (z : Fin 2 × Fin 9) (t : Fin 5) : Fin 2 :=
  if z.1 = 0 then pairHigh z.2 t else 1 - pairHigh z.2 t

def cellWeight (z : Fin 2 × Fin 9) : ℝ := pairWeight z.2

def allowed (z : Fin 2 × Fin 9) : Prop :=
  (∑ t : Fin 5, (cellHigh z t).val) = 2 + z.1.val

def expectedMargin (l c : Fin 2) : ℝ :=
  if l = 0 then (if c = 1 then 2/5 else 3/5)
  else (if c = 1 then 3/5 else 2/5)

def pairMarked (a : Fin 9) : ℝ :=
  ∑ t : Fin 3, (pairHigh a ⟨t.val, by omega⟩).val

def charge (t : Fin 5) : ℝ := if t.val < 3 then 2/5 else -3/5

def inverse (t : Fin 5) : ℝ :=
  ![1004808/10284761, 926778/10284761, 836508/10284761,
    -1387347/10284761, -1380747/10284761] t

def sign (a : Fin 9) (t : Fin 5) : ℝ :=
  2 * (pairHigh a t).val - 1

/-- The five-dimensional Laplacian on antisymmetric high/low potentials. -/
def laplace (v : Fin 5 → ℝ) (t : Fin 5) : ℝ :=
  5 * v t - ∑ a : Fin 9, pairWeight a * sign a t *
    (∑ s : Fin 5, sign a s * v s)

def quadratic (v : Fin 5 → ℝ) : ℝ :=
  5 * (∑ t : Fin 5, (v t)^2) -
    ∑ a : Fin 9, pairWeight a * (∑ t : Fin 5, sign a t * v t)^2

theorem weights_positive (a : Fin 9) : 0 < pairWeight a := by
  fin_cases a <;> norm_num [pairWeight]

theorem lower_mass : (∑ a : Fin 9, pairWeight a) = 1 := by
  norm_num [pairWeight, Fin.sum_univ_succ]

theorem sign_sq (a : Fin 9) (t : Fin 5) : (sign a t)^2 = 1 := by
  fin_cases a <;> fin_cases t <;>
    norm_num [sign, pairHigh, pairMask]

theorem quadratic_nonneg (v : Fin 5 → ℝ) : 0 ≤ quadratic v := by
  have hcard (a : Fin 9) :
      (∑ t : Fin 5, sign a t * v t)^2 ≤
        5 * (∑ t : Fin 5, (v t)^2) := by
    have h := sq_sum_le_card_mul_sum_sq
      (s := (Finset.univ : Finset (Fin 5))) (f := fun t => sign a t * v t)
    simpa [sign_sq, mul_pow] using h
  have hsum : 0 ≤ ∑ a : Fin 9,
      pairWeight a * (5 * (∑ t : Fin 5, (v t)^2) -
        (∑ t : Fin 5, sign a t * v t)^2) := by
    apply Finset.sum_nonneg
    intro a _
    exact mul_nonneg (weights_positive a).le (sub_nonneg.mpr (hcard a))
  calc
    0 ≤ ∑ a : Fin 9,
        pairWeight a * (5 * (∑ t : Fin 5, (v t)^2) -
          (∑ t : Fin 5, sign a t * v t)^2) := hsum
    _ = quadratic v := by
      simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul,
        lower_mass, one_mul, quadratic]

theorem pair_cardinality (a : Fin 9) :
    (∑ t : Fin 5, (pairHigh a t).val) = 2 := by
  fin_cases a <;> norm_num [pairHigh, pairMask, Fin.sum_univ_succ]

theorem pair_margins (t : Fin 5) :
    (∑ a : Fin 9, pairWeight a * (pairHigh a t).val) = 2/5 := by
  fin_cases t <;> norm_num [pairWeight, pairHigh, pairMask, Fin.sum_univ_succ]

theorem cells_allowed (z : Fin 2 × Fin 9) : allowed z := by
  rcases z with ⟨l, a⟩
  fin_cases l <;> fin_cases a <;>
    norm_num [allowed, cellHigh, pairHigh, pairMask, Fin.sum_univ_succ]

theorem coupling_feasible :
    DegreeSix.GeneralPopulation.Feasible cellHigh Prod.fst expectedMargin
      allowed (fun _ _ => 1) cellWeight := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro t c; norm_num
  · intro z; exact (weights_positive z.2).le
  · intro z hz; exact False.elim (hz (cells_allowed z))
  · intro l t c
    fin_cases l <;> fin_cases t <;> fin_cases c <;>
      norm_num [DegreeSix.GeneralPopulation.margin, cellHigh, cellWeight,
        expectedMargin, pairWeight, pairHigh, pairMask,
        Fintype.sum_prod_type, Fin.sum_univ_succ]

theorem marked_first_moment :
    (∑ a : Fin 9, pairWeight a * pairMarked a) = 6/5 := by
  norm_num [pairWeight, pairMarked, pairHigh, pairMask, Fin.sum_univ_succ]

theorem marked_second_moment :
    (∑ a : Fin 9, pairWeight a * (pairMarked a)^2) = 8/5 := by
  norm_num [pairWeight, pairMarked, pairHigh, pairMask, Fin.sum_univ_succ]

theorem marked_variance :
    (∑ a : Fin 9, pairWeight a * (pairMarked a - 6/5)^2) = 4/25 := by
  norm_num [pairWeight, pairMarked, pairHigh, pairMask, Fin.sum_univ_succ]

/-- The integer variance bound applies to any finite nonnegative law with
    mean 6/5. It is independent of the nine-cell construction. -/
theorem integer_variance_lower {A : Type*} [Fintype A]
    (w : A → ℝ) (j : A → ℕ) (hw : ∀ a, 0 ≤ w a)
    (hmass : (∑ a, w a) = 1)
    (hmean : (∑ a, w a * (j a : ℝ)) = 6/5) :
    4/25 ≤ ∑ a, w a * ((j a : ℝ) - 6/5)^2 := by
  have hj (a : A) : 0 ≤ ((j a : ℝ) - 1) * ((j a : ℝ) - 2) := by
    by_cases hsmall : j a < 2
    · interval_cases j a <;> norm_num at *
    · have hlarge : (2 : ℝ) ≤ (j a : ℝ) := by exact_mod_cast Nat.le_of_not_lt hsmall
      exact mul_nonneg (by linarith) (by linarith)
  have hsum : 0 ≤ ∑ a, w a * (((j a : ℝ) - 1) * ((j a : ℝ) - 2)) := by
    apply Finset.sum_nonneg
    intro a _
    exact mul_nonneg (hw a) (hj a)
  have hidentity :
      (∑ a, w a * ((j a : ℝ) - 6/5)^2) =
      (∑ a, w a * (((j a : ℝ) - 1) * ((j a : ℝ) - 2))) + 4/25 := by
    have hpoly (a : A) :
        w a * ((j a : ℝ) - 6/5)^2 =
          w a * (((j a : ℝ) - 1) * ((j a : ℝ) - 2)) +
          3/5 * (w a * (j a : ℝ)) - 14/25 * w a := by ring
    simp_rw [hpoly, Finset.sum_sub_distrib, Finset.sum_add_distrib,
      ← Finset.mul_sum, hmass, hmean]
    norm_num
  linarith

theorem marked_support (a : Fin 9) : pairMarked a = 1 ∨ pairMarked a = 2 := by
  fin_cases a <;>
    norm_num [pairMarked, pairHigh, pairMask, Fin.sum_univ_succ]

theorem centered_charge : (∑ t : Fin 5, charge t) = 0 := by
  norm_num [charge, Fin.sum_univ_succ]

theorem laplace_charge (t : Fin 5) :
    laplace charge t - 67/15 * charge t =
      ![-2/15, 0, 2/15, 0, 0] t := by
  fin_cases t <;>
    norm_num [laplace, charge, pairWeight, sign, pairHigh, pairMask,
      Fin.sum_univ_succ]

theorem not_stationary : laplace charge 0 ≠ 67/15 * charge 0 := by
  have h := laplace_charge 0
  norm_num at h ⊢
  linarith

theorem rayleigh_quotient :
    (∑ t : Fin 5, charge t * laplace charge t) =
      67/15 * (∑ t : Fin 5, (charge t)^2) := by
  norm_num [laplace, charge, pairWeight, sign, pairHigh, pairMask,
    Fin.sum_univ_succ]

theorem inverse_equation (t : Fin 5) : laplace inverse t = charge t := by
  fin_cases t <;>
    norm_num [laplace, inverse, charge, pairWeight, sign, pairHigh,
      pairMask, Fin.sum_univ_succ]

theorem inverse_energy :
    (5/24 : ℝ)^2 / 2 * (∑ t : Fin 5, charge t * inverse t) =
      3844575/658224704 := by
  norm_num [charge, inverse, Fin.sum_univ_succ]

theorem energy_strictly_larger :
    (3844575/658224704 : ℝ) > 25/4288 := by norm_num

/-- A mode tag lets the general population dual carry mode-dependent binary
    charges while using the same eighteen physical cells. -/
def taggedIncidence (z : Fin 2 × Fin 9) (t : Fin 5) : Fin 5 × Fin 2 :=
  (t, cellHigh z t)

def taggedCount (t : Fin 5) (c : Fin 5 × Fin 2) : ℝ :=
  if c.1 = t then 1 else 0

def taggedMargin (l : Fin 2) (c : Fin 5 × Fin 2) : ℝ :=
  expectedMargin l c.2

theorem tagged_coupling_feasible :
    DegreeSix.GeneralPopulation.Feasible taggedIncidence Prod.fst taggedMargin
      allowed taggedCount cellWeight := by
  classical
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro t c; unfold taggedCount; split_ifs <;> norm_num
  · intro z; exact (weights_positive z.2).le
  · intro z hz; exact False.elim (hz (cells_allowed z))
  · intro l t c
    rcases c with ⟨s,b⟩
    by_cases hs : s = t
    · subst s
      fin_cases l <;> fin_cases t <;> fin_cases b <;>
        norm_num [DegreeSix.GeneralPopulation.margin, taggedIncidence,
          taggedMargin, taggedCount, cellHigh, cellWeight, expectedMargin,
          pairWeight, pairHigh, pairMask, Fintype.sum_prod_type,
          Fin.sum_univ_succ]
    · have hts : t ≠ s := Ne.symm hs
      simp [DegreeSix.GeneralPopulation.margin, taggedIncidence,
        taggedMargin, taggedCount, hs, hts]

def taggedCharge (c : Fin 5 × Fin 2) : ℝ :=
  (5/48) * (if c.2 = 1 then charge c.1 else -charge c.1)

def taggedPotential (_ : Fin 5) (c : Fin 5 × Fin 2) : ℝ :=
  (5/48) * (if c.2 = 1 then inverse c.1 else -inverse c.1)

def rayleighPotential (_ : Fin 5) (c : Fin 5 × Fin 2) : ℝ :=
  (25/1072) * (if c.2 = 1 then charge c.1 else -charge c.1)

def meanPart (x : Fin 5 → Fin 5 × Fin 2 → ℝ) (t : Fin 5) : ℝ :=
  (x t (t, 1) + x t (t, 0)) / 2

def oddPart (x : Fin 5 → Fin 5 × Fin 2 → ℝ) (t : Fin 5) : ℝ :=
  (x t (t, 1) - x t (t, 0)) / 2

/-- A finite sum-of-squares completion valid for every tagged population
    potential. Off-diagonal tagged categories have zero population and never
    occur in an incidence, so no restriction on `x` is hidden here. -/
theorem objective_completion (x : Fin 5 → Fin 5 × Fin 2 → ℝ) :
    DegreeSix.GeneralPopulation.objective taggedIncidence 5 taggedCharge
      taggedCount cellWeight x =
    3844575/658224704 -
      2 * quadratic (fun t => oddPart x t - 5/48 * inverse t) +
      2 * ((∑ t : Fin 5, meanPart x t)^2 -
        5 * (∑ t : Fin 5, (meanPart x t)^2)) := by
  norm_num [DegreeSix.GeneralPopulation.objective, taggedIncidence,
    taggedCount, taggedCharge, cellWeight, cellHigh, quadratic,
    pairWeight, pairHigh, pairMask, charge, inverse, sign,
    meanPart, oddPart, Fintype.sum_prod_type, Fin.sum_univ_succ]
  ring

theorem rayleigh_objective :
    DegreeSix.GeneralPopulation.objective taggedIncidence 5 taggedCharge
      taggedCount cellWeight rayleighPotential = 25/4288 := by
  norm_num [DegreeSix.GeneralPopulation.objective, taggedIncidence,
    taggedCount, taggedCharge, rayleighPotential, cellWeight, cellHigh,
    pairWeight, pairHigh, pairMask, charge,
    Fintype.sum_prod_type, Fin.sum_univ_succ]

/-- This is the actual finite-population objective at one admissible test,
    rather than just a standalone matrix quotient. -/
theorem objective_witness :
    DegreeSix.GeneralPopulation.objective taggedIncidence 5 taggedCharge
      taggedCount cellWeight taggedPotential = 3844575/658224704 := by
  norm_num [DegreeSix.GeneralPopulation.objective, taggedIncidence,
    taggedCount, taggedCharge, taggedPotential, cellWeight, cellHigh,
    pairWeight, pairHigh, pairMask, charge, inverse,
    Fintype.sum_prod_type, Fin.sum_univ_succ]

theorem objective_upper (x : Fin 5 → Fin 5 × Fin 2 → ℝ) :
    DegreeSix.GeneralPopulation.objective taggedIncidence 5 taggedCharge
      taggedCount cellWeight x ≤ 3844575/658224704 := by
  rw [objective_completion]
  have hq := quadratic_nonneg (fun t => oddPart x t - 5/48 * inverse t)
  have hc := sq_sum_le_card_mul_sum_sq
    (s := (Finset.univ : Finset (Fin 5))) (f := meanPart x)
  have hc' : (∑ t : Fin 5, meanPart x t)^2 ≤
      5 * (∑ t : Fin 5, (meanPart x t)^2) := by
    simpa using hc
  linarith

/-- Exact energy of the eighteen-cell coupling as the true supremum over
    every potential, including potentials outside the binary antisymmetric
    test subspace. -/
theorem energy_exact :
    DegreeSix.GeneralPopulation.energy taggedIncidence 5 taggedCharge
      taggedCount cellWeight = (3844575/658224704 : EReal) := by
  apply le_antisymm
  · exact iSup_le (fun x => EReal.coe_le_coe_iff.mpr (objective_upper x))
  · have hw := DegreeSix.GeneralPopulation.objective_le_energy
      taggedIncidence 5 taggedCharge taggedCount cellWeight taggedPotential
    rw [objective_witness] at hw
    exact hw

theorem variational_energy_exceeds_symmetric_value :
    (25/4288 : EReal) <
      DegreeSix.GeneralPopulation.energy taggedIncidence 5 taggedCharge
        taggedCount cellWeight := by
  have hw := DegreeSix.GeneralPopulation.objective_le_energy
    taggedIncidence 5 taggedCharge taggedCount cellWeight taggedPotential
  rw [objective_witness] at hw
  exact (EReal.coe_lt_coe_iff.mpr energy_strictly_larger).trans_le hw

theorem variance_and_rayleigh_do_not_determine_optimal_potential :
    DegreeSix.GeneralPopulation.objective taggedIncidence 5 taggedCharge
      taggedCount cellWeight rayleighPotential <
    DegreeSix.GeneralPopulation.objective taggedIncidence 5 taggedCharge
      taggedCount cellWeight taggedPotential := by
  rw [rayleigh_objective, objective_witness]
  exact energy_strictly_larger

end DegreeSix.HistoricalVarianceCounterexample
