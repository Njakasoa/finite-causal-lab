import Mathlib.Topology.Order.Basic
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

/-! The two subsequence limits implied by the finite-length error envelope.
The even subsequence starts at two uses, the odd one at one use. -/

set_option autoImplicit false
noncomputable section
open Filter Topology
namespace DegreeSix.SwitchedParallelLimits

def coefficient (r : ℕ) : ℝ :=
  2*(r:ℝ)*(Real.sqrt ((r:ℝ)/3) - (r:ℝ)/3)

theorem even_residue (k : ℕ) : 2^(2*k) % 3 = 1 := by
  induction k with
  | zero => decide
  | succ k ih => rw [Nat.mul_succ, pow_add, Nat.mul_mod, ih]; decide

theorem odd_residue (k : ℕ) : 2^(2*k+1) % 3 = 2 := by
  rw [pow_succ, Nat.mul_mod, even_residue]

/-- A rational separator certifies that the two limiting values differ. -/
theorem distinct_coefficients : coefficient 1 < 1/2 ∧ 1/2 < coefficient 2 := by
  have h₁ : Real.sqrt (1/3) < (7/12:ℝ) :=
    (Real.sqrt_lt' (by norm_num)).mpr (by norm_num)
  have h₂ : (19/24:ℝ) < Real.sqrt (2/3) :=
    (Real.lt_sqrt (by norm_num)).mpr (by norm_num)
  simp only [coefficient, Nat.cast_one, Nat.cast_ofNat]
  constructor <;> linarith

private theorem succ_le_two_pow (n : ℕ) : n+1 ≤ 2^n := by
  induction n with
  | zero => decide
  | succ n ih => rw [pow_succ]; omega

private theorem squeeze_inverse (f : ℕ → ℝ) (c : ℝ)
    (h : ∀ k : ℕ, c ≤ f k ∧ f k ≤ c + 1/((k:ℝ)+1)) :
    Tendsto f atTop (𝓝 c) := by
  refine tendsto_order.2 ⟨fun a ha => Eventually.of_forall fun k => ha.trans_le (h k).1, ?_⟩
  intro b hb
  obtain ⟨N, hN⟩ := exists_nat_gt (1/(b-c))
  refine eventually_atTop.2 ⟨N, fun n hn => ?_⟩
  have hn' : (N:ℝ) ≤ n := by exact_mod_cast hn
  have hlarge := (div_lt_iff₀ (sub_pos.mpr hb)).mp hN
  have htail : (1:ℝ)/((n:ℝ)+1) < b-c := by
    apply (div_lt_iff₀ (by positivity)).mpr
    nlinarith [mul_nonneg (sub_nonneg.mpr hn') (sub_pos.mpr hb).le]
  linarith [(h n).2]

private theorem rescaled_bound (E : ℕ → ℝ) (k n r : ℕ)
    (hn : 0 < n) (hkn : k ≤ n) (hr : 2^n % 3 = r)
    (h : ∀ n : ℕ, 0 < n →
      0 ≤ E n - coefficient (2^n % 3)/(2:ℝ)^n ∧
      E n - coefficient (2^n % 3)/(2:ℝ)^n ≤ 3/(4*((2:ℝ)^n)^3)) :
    coefficient r ≤ (2:ℝ)^n * E n ∧
      (2:ℝ)^n * E n ≤ coefficient r + 1/((k:ℝ)+1) := by
  obtain ⟨hlo,hhi⟩ := h n hn
  rw [hr] at hlo hhi
  let m := (2:ℝ)^n
  have hm : 0 < m := by dsimp [m]; positivity
  have hm1 : (k:ℝ)+1 ≤ m := by
    dsimp [m]
    exact_mod_cast (show k+1 ≤ 2^n from (Nat.add_le_add_right hkn 1).trans (succ_le_two_pow n))
  have hlow : coefficient r / m ≤ E n := by linarith
  refine ⟨?_,?_⟩
  · rw [mul_comm]
    exact (div_le_iff₀ hm).mp hlow
  · change m * E n ≤ coefficient r + _
    have hstep : m * E n ≤ coefficient r + 3/(4*m^2) := by
      calc m*E n = coefficient r + m*(E n - coefficient r/m) := by field_simp; ring
        _ ≤ coefficient r + m * (3/(4*m^3)) := by
          linarith only [mul_le_mul_of_nonneg_left hhi hm.le]
        _ = coefficient r + 3/(4*m^2) := by field_simp
    have hterm : 3/(4*m^2) ≤ 1/((k:ℝ)+1) := by
      apply (div_le_div_iff₀ (by positivity) (by positivity)).mpr
      have hm2 : 1 ≤ m := by linarith [Nat.cast_nonneg (α := ℝ) k]
      nlinarith [mul_nonneg hm.le (sub_nonneg.mpr hm2)]
    linarith

/-- Every error sequence satisfying the certified sandwich has these two
subsequence limits. Nothing is assumed about the zero-use error. -/
theorem parity_limits (E : ℕ → ℝ)
    (h : ∀ n : ℕ, 0 < n →
      0 ≤ E n - coefficient (2^n % 3)/(2:ℝ)^n ∧
      E n - coefficient (2^n % 3)/(2:ℝ)^n ≤ 3/(4*((2:ℝ)^n)^3)) :
    Tendsto (fun k : ℕ => (2:ℝ)^(2*(k+1)) * E (2*(k+1))) atTop (𝓝 (coefficient 1)) ∧
    Tendsto (fun k : ℕ => (2:ℝ)^(2*k+1) * E (2*k+1)) atTop (𝓝 (coefficient 2)) := by
  constructor
  · apply squeeze_inverse
    intro k
    exact rescaled_bound E k (2*(k+1)) 1 (by omega) (by omega) (even_residue (k+1)) h
  · apply squeeze_inverse
    intro k
    exact rescaled_bound E k (2*k+1) 2 (by omega) (by omega) (odd_residue k) h

end DegreeSix.SwitchedParallelLimits
