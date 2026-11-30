import Mathlib.Algebra.Order.Floor.Semiring
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! Constructing the sharp asymptotic protocol. On an all-left or all-right
mode the active pair reads the same uniform word, indexed by 0,...,M-1. Its
shared primary output is a threshold on that word. The independent endpoint
uses a coin chosen to hit the primary diagonal cap exactly. -/

set_option autoImplicit false
noncomputable section
namespace DegreeSix.SwitchedParallelUpper

def cutoff (M : ℕ) (t : ℝ) : ℕ := ⌊(M : ℝ)*t + 1/2⌋₊
def frequency (M : ℕ) (t : ℝ) : ℝ := (cutoff M t : ℝ) / M
def secondary (s p : ℝ) : ℝ := (1-p)*(1-s/p)

theorem threshold_card (M j : ℕ) (hj : j ≤ M) :
    ((Finset.range M).filter (fun i => i < j)).card = j := by
  have h : (Finset.range M).filter (fun i => i < j) = Finset.range j := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_range]
    exact ⟨And.right, fun hi => ⟨lt_of_lt_of_le hi hj, hi⟩⟩
  simp [h]

private theorem quota_bounds {s : ℝ} (hs : s = 1/3 ∨ s = 2/3) :
    0 < s ∧ s ≤ 1 ∧ 1/2 ≤ Real.sqrt s ∧ Real.sqrt s ≤ 1 ∧
      s + 1/8 ≤ Real.sqrt s := by
  have hs0 : 0 < s := by rcases hs with rfl | rfl <;> norm_num
  have hs1 : s ≤ 1 := by rcases hs with rfl | rfl <;> norm_num
  refine ⟨hs0, hs1, (Real.le_sqrt (by norm_num) hs0.le).2 ?_,
    Real.sqrt_le_iff.mpr ⟨by norm_num, by linarith⟩,
    (Real.le_sqrt (by linarith) hs0.le).2 ?_⟩ <;>
    rcases hs with rfl | rfl <;> norm_num

theorem rounded_count {M : ℕ} {t : ℝ} (hM : 0 < M) (ht : t ∈ Set.Icc 0 1) :
    cutoff M t ≤ M ∧ |(M : ℝ)*(frequency M t - t)| ≤ 1/2 := by
  have hM' : (0:ℝ) < M := by exact_mod_cast hM
  have hn : 0 ≤ (M:ℝ)*t + 1/2 := by nlinarith [mul_nonneg hM'.le ht.1]
  have hj : cutoff M t < M+1 := by
    apply (Nat.floor_lt hn).2
    push_cast
    linarith [mul_le_mul_of_nonneg_left ht.2 hM'.le]
  refine ⟨Nat.lt_succ_iff.mp hj, ?_⟩
  have hhi := Nat.floor_le hn
  have hlo := Nat.lt_floor_add_one ((M:ℝ)*t + 1/2)
  rw [show (M:ℝ)*(frequency M t-t) = (cutoff M t:ℝ) - M*t by
    unfold frequency
    field_simp]
  unfold cutoff
  exact abs_le.mpr ⟨by linarith, by linarith⟩

/-- M≥4 covers both ternary residues except the one-use case M=2. -/
theorem rounded_frequency_feasible {M : ℕ} (hm : 4 ≤ M) {s : ℝ}
    (hs : s = 1/3 ∨ s = 2/3) :
    s ≤ frequency M (Real.sqrt s) ∧ frequency M (Real.sqrt s) ≤ 1 := by
  obtain ⟨_,_,htlo,hthi,hgap⟩ := quota_bounds hs
  have hm' : (4:ℝ) ≤ M := by exact_mod_cast hm
  have hm0 : (0:ℝ) < M := by linarith
  obtain ⟨hj,hab⟩ := rounded_count (M := M) (by omega) (t := Real.sqrt s) ⟨by linarith, hthi⟩
  refine ⟨?_, ?_⟩
  · have hlo := (abs_le.mp hab).1
    by_contra! h
    have := mul_lt_mul_of_pos_left h hm0
    nlinarith [mul_nonneg hm0.le (sub_nonneg.mpr hgap)]
  · exact (div_le_one hm0).mpr (by exact_mod_cast hj)

theorem one_use_frequency : frequency 2 (Real.sqrt (2/3)) = 1 := by
  have hhi := (quota_bounds (s := 2/3) (Or.inr rfl)).2.2.2.1
  have hlo := (quota_bounds (s := 2/3) (Or.inr rfl)).2.2.2.2
  have h1 : 2 ≤ cutoff 2 (Real.sqrt (2/3)) := by
    apply (Nat.le_floor_iff (by positivity)).2
    change (2 : ℝ) ≤ 2 * Real.sqrt (2/3) + 1/2
    linarith
  have h2 := (rounded_count (M := 2) (by decide) (t := Real.sqrt (2/3))
    ⟨Real.sqrt_nonneg _, hhi⟩).1
  unfold frequency
  rw [Nat.le_antisymm h2 h1]
  norm_num

/-- Diagonal masses are in units of one public mode. The r split modes put
their primaries on distinct labels and send all secondaries to label 2. -/
def units (k r i : ℕ) (s d : ℝ) : ℝ :=
  k + (if i < r then s else 0) + (if i = 2 then r*d else 0)

def overlapUnits (k r : ℕ) (s d : ℝ) : ℝ :=
  min ((k : ℝ)+s) (units k r 0 s d) + min ((k : ℝ)+s) (units k r 1 s d) +
    min ((k : ℝ)+s) (units k r 2 s d)

theorem agreement_profile {k r : ℕ} {s p : ℝ} (hr : r = 1 ∨ r = 2)
    (hs : s = (r : ℝ)/3) (hp : s ≤ p) (hp1 : p ≤ 1) :
    s/p ∈ Set.Icc 0 1 ∧ p*(s/p) = s ∧
    overlapUnits k r s (secondary s p) = 3*k + r*(s+secondary s p) := by
  have hs' : s = 1/3 ∨ s = 2/3 := by rcases hr with rfl | rfl <;> simp_all
  obtain ⟨hs0,_,ht,_⟩ := quota_bounds hs'
  have hp0 := lt_of_lt_of_le hs0 hp
  have hd := Real.sq_sqrt hs0.le
  have hid : secondary s p = (1-Real.sqrt s)^2 - (p-Real.sqrt s)^2/p := by
    unfold secondary
    field_simp
    nlinarith [hd]
  have hdlo : 0 ≤ secondary s p :=
    mul_nonneg (sub_nonneg.mpr hp1) (sub_nonneg.mpr ((div_le_one hp0).mpr hp))
  have ht1 := (quota_bounds hs').2.2.2.1
  have hdhi : secondary s p ≤ 1/3 := by
    nlinarith [div_nonneg (sq_nonneg (p-Real.sqrt s)) hp0.le,
      mul_nonneg (show 0 ≤ Real.sqrt s - 1/2 by linarith)
        (show 0 ≤ 3/2-Real.sqrt s by linarith)]
  refine ⟨⟨div_nonneg hs0.le hp0.le, (div_le_one hp0).mpr hp⟩,
    by field_simp, ?_⟩
  rcases hr with rfl | rfl <;> subst s <;>
    simp [overlapUnits, units, min_def] <;>
    split_ifs <;> push_cast at * <;> linarith

/-- The exact loss of the rounded protocol and its cubic error estimate. -/
theorem protocol_estimate {M k r : ℕ} (hM : 0 < M) (hm : M = 3*k+r)
    (hr : r = 1 ∨ r = 2)
    (hp : (r:ℝ)/3 ≤ frequency M (Real.sqrt ((r:ℝ)/3))) :
    let s := (r:ℝ)/3
    let t := Real.sqrt s
    let p := frequency M t
    let error := 1 - overlapUnits k r s (secondary s p) / M
    error = r*(2*t*(1-t))/M + r*(p-t)^2/(M*p) ∧
    error ≤ r*(2*t*(1-t))/M + 3/(4*(M:ℝ)^3) := by
  dsimp only
  let s : ℝ := (r:ℝ)/3
  let t := Real.sqrt s
  let p := frequency M t
  change s ≤ p at hp
  have hs : s = 1/3 ∨ s = 2/3 := by rcases hr with rfl | rfl <;> simp [s]
  obtain ⟨hs0,_,ht0,ht1,_⟩ := quota_bounds hs
  have hp0 := lt_of_lt_of_le hs0 hp
  have hm0 : (0:ℝ) < M := by exact_mod_cast hM
  obtain ⟨hj,hab⟩ := rounded_count (M := M) hM (t := t) ⟨by dsimp [t]; linarith, ht1⟩
  have hp1 : p ≤ 1 := (div_le_one hm0).mpr (by exact_mod_cast hj)
  have hcap := (agreement_profile (k := k) (r := r) hr (s := s) rfl hp hp1).2.2
  have hMcast : (M:ℝ) = 3*k+r := by exact_mod_cast hm
  have htsq : t^2 = s := Real.sq_sqrt hs0.le
  change 1 - overlapUnits k r s (secondary s p) / M = _ ∧ _
  rw [hcap]
  have hind : 1-(s+secondary s p) = 2*t*(1-t) + (p-t)^2/p := by
    unfold secondary
    field_simp
    nlinarith [htsq]
  have heq : 1-(3*(k:ℝ)+r*(s+secondary s p))/M =
      r*(2*t*(1-t))/M + r*(p-t)^2/(M*p) := by
    field_simp at hind ⊢
    rw [← hind, hMcast]
    ring
  have hhi : ((M:ℝ)*(p-t))^2 ≤ 1/4 := by
    obtain ⟨hl,hu⟩ := abs_le.mp hab
    nlinarith [mul_nonneg (show 0 ≤ (1/2:ℝ) + M*(p-t) by linarith)
                           (show 0 ≤ (1/2:ℝ) - M*(p-t) by linarith)]
  have hrp : (r:ℝ) ≤ 3*p := by dsimp [s] at hp; linarith
  have hrest : (r:ℝ)*(p-t)^2/(M*p) ≤ 3/(4*(M:ℝ)^3) := by
    apply (div_le_div_iff₀ (mul_pos hm0 hp0) (by positivity)).mpr
    calc (r:ℝ)*(p-t)^2*(4*(M:ℝ)^3)
      = (M:ℝ)*r*(4*((M:ℝ)*(p-t))^2) := by ring
      _ ≤ (M:ℝ)*r*1 := by
        apply mul_le_mul_of_nonneg_left (by linarith) (by positivity)
      _ ≤ 3*((M:ℝ)*p) := by nlinarith [mul_nonneg hm0.le (sub_nonneg.mpr hrp)]
  refine ⟨heq, ?_⟩
  change 1 - (3*(k:ℝ)+r*(s+secondary s p))/M ≤
    r*(2*t*(1-t))/M + 3/(4*(M:ℝ)^3)
  linarith only [heq, hrest]

theorem dyadic_residue (n : ℕ) : 2^n % 3 = 1 ∨ 2^n % 3 = 2 := by
  induction n with
  | zero => decide
  | succ n ih =>
    rw [pow_succ, Nat.mul_mod]
    rcases ih with h | h <;> rw [h] <;> decide

/-- For every positive number of uses, the rounded protocol meets the primary
quota with an admissible independent coin. Its ternary error is within
3/(4*M^3) of the sharp parity-dependent envelope. -/
theorem dyadic_protocol_estimate (n : ℕ) (hn : 0 < n) :
    let M : ℕ := 2^n
    let k : ℕ := M/3
    let r : ℕ := M%3
    let s := (r:ℝ)/3
    let t := Real.sqrt s
    let p := frequency M t
    let error := 1 - overlapUnits k r s (secondary s p) / M
    0 < p ∧ s/p ∈ Set.Icc 0 1 ∧
      error = r*(2*t*(1-t))/M + r*(p-t)^2/(M*p) ∧
      error ≤ r*(2*t*(1-t))/M + 3/(4*(M:ℝ)^3) := by
  let M : ℕ := 2^n
  let k := M/3
  let r := M%3
  let s := (r:ℝ)/3
  let t := Real.sqrt s
  let p := frequency M t
  have hr : r = 1 ∨ r = 2 := dyadic_residue n
  have hs : s = 1/3 ∨ s = 2/3 := by rcases hr with h | h <;> simp [s,h]
  have hsize : M = 3*k+r := by dsimp only [k,r]; omega
  have hm0 : 0 < M := by dsimp [M]; positivity
  have hm : M = 2 ∨ 4 ≤ M := by
    cases n with
    | zero => omega
    | succ m =>
      cases m with
      | zero => exact Or.inl rfl
      | succ l =>
        right
        have hh : 0 < 2^l := Nat.two_pow_pos l
        dsimp [M]
        rw [pow_succ, pow_succ]
        omega
  have hp : s ≤ p := by
    rcases hm with h | h
    · have hr2 : r=2 := by simp [r,h]
      dsimp only [p,t,s]
      rw [h,hr2]
      change (2/3:ℝ) ≤ frequency 2 (Real.sqrt (2/3))
      rw [one_use_frequency]
      norm_num
    · exact (rounded_frequency_feasible h hs).1
  have hp0 := lt_of_lt_of_le (quota_bounds hs).1 hp
  exact ⟨hp0, ⟨div_nonneg (quota_bounds hs).1.le hp0.le,
    (div_le_one hp0).mpr hp⟩, protocol_estimate hm0 hsize hr hp⟩

end DegreeSix.SwitchedParallelUpper
