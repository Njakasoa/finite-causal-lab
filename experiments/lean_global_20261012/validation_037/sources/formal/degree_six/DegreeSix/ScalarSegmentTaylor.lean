import Mathlib.Analysis.Calculus.Taylor
import Mathlib.Tactic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.ProbabilityCalculus

theorem second_order_segment_lagrange (f : ℝ → ℝ)
    (hf : ContDiffOn ℝ 3 f (Set.Icc 0 1)) (h0 : ContDiffAt ℝ 2 f 0) :
    ∃ u∈Set.Ioo (0 : ℝ) 1,
      f 1-f 0-deriv f 0-deriv (deriv f) 0/2=iteratedDeriv 3 f u/6 := by
  have hu : UniqueDiffOn ℝ (Set.Icc (0 : ℝ) 1) := uniqueDiffOn_Icc (by norm_num)
  have hmem : (0 : ℝ)∈Set.Icc (0 : ℝ) 1 := by constructor <;> norm_num
  have h1 : iteratedDerivWithin 1 f (Set.Icc 0 1) 0=deriv f 0 := by
    rw [iteratedDerivWithin_eq_iteratedDeriv hu (h0.of_le (by norm_num)) hmem,
      iteratedDeriv_one]
  have h2 : iteratedDerivWithin 2 f (Set.Icc 0 1) 0=deriv (deriv f) 0 := by
    rw [iteratedDerivWithin_eq_iteratedDeriv hu h0 hmem,iteratedDeriv_succ,
      iteratedDeriv_one]
  have ht : taylorWithinEval f 2 (Set.Icc 0 1) 0 1=
      f 0+deriv f 0+deriv (deriv f) 0/2 := by
    rw [show (2 : ℕ)=1+1 by rfl,taylorWithinEval_succ,taylorWithinEval_succ]
    norm_num [h1,h2]
    ring
  obtain ⟨u,hu',he⟩ := taylor_mean_remainder_lagrange_iteratedDeriv
    (n := 2) (by norm_num : (0 : ℝ)≠1) (by norm_num; exact hf)
  refine ⟨u,by simpa using hu',?_⟩
  rw [show Set.uIcc (0 : ℝ) 1=Set.Icc 0 1 by norm_num,ht] at he
  norm_num only [sub_zero,one_pow,Nat.factorial,Nat.cast_mul,Nat.cast_ofNat,mul_one] at he
  linarith

end DegreeSix.ProbabilityCalculus
