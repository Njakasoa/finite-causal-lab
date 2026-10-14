import DegreeSix.GeneralTensorGHClassUpper
import DegreeSix.GeneralTensorEventualUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical
open Filter
open DegreeSix.GeneralPopulation.IG

/-- An attained class value lying between zero and a finite real bound is
represented by a nonnegative real number. This only unpacks the already
proved finite attainment; no new candidate is introduced. -/
theorem gh_class_variational_real_value {m T r P s : ℕ} (D L : ℝ)
    (hnonneg : 0 ≤ ghClassVariationalMinimum m T r P s D)
    (hfinite : ghClassVariationalMinimum m T r P s D ≤ (L : EReal)) :
    ∃ M : ℝ, ghClassVariationalMinimum m T r P s D = (M : EReal) ∧ 0 ≤ M := by
  generalize he : ghClassVariationalMinimum m T r P s D = E
  cases E using EReal.rec with
  | bot =>
      rw [he] at hnonneg
      simp at hnonneg
  | coe M =>
      refine ⟨M, rfl, ?_⟩
      rw [he] at hnonneg
      exact EReal.coe_le_coe_iff.mp hnonneg
  | top =>
      rw [he] at hfinite
      simp at hfinite

/-- In the exactly split two-mode format the seeded class variational
minimum is zero. The argument uses an actual divergent ray of sizes, the
exact identity of the two natural minima, and the already compiled G037
class lower bound; no minimizer or abstract feasible fiber is postulated. -/
theorem gh_exceptional_class_variational_zero {m r P s : ℕ}
    (hm : 2 ≤ m) (hr : 0 < r) (hrm : r < m)
    (hrem : layerRemainder m 2 r = 0)
    (D : ℝ) (hfamily : ghUniformMinimizerProfileFamily m 2 r D)
    (hP : 0 < P) (hs : s < P) :
    ghClassVariationalMinimum m 2 r P s D = 0 := by
  let q : ℕ → ℕ := igRecoveryIndex s P
  have hq : Tendsto q atTop atTop := ig_recovery_index_tendsto s P hP
  have hclass : ∀ᶠ n in atTop, q n % P = s := by
    apply Filter.Eventually.of_forall
    intro n
    exact (ig_recovery_index_mod s P n).trans (Nat.mod_eq_of_lt hs)
  have hqone : ∀ᶠ n in atTop, 1 ≤ q n :=
    hq.eventually (eventually_ge_atTop 1)
  have hgap : Tendsto (fun n => ghScaledIntegerGap m 2 r (q n))
      atTop (𝓝 (0 : ℝ)) := by
    apply tendsto_const_nhds.congr'
    filter_upwards [hqone] with n hn
    unfold ghScaledIntegerGap
    rw [two_mode_zero_remainder_integer_minimum_eq hm hr hrm hn hrem]
    ring
  have hle : ghClassVariationalMinimum m 2 r P s D ≤ (0 : EReal) :=
    gh_class_variational_bound_on_cluster hm (by norm_num) hr hrm
      D hfamily q hq hclass 0 hgap
  exact le_antisymm hle (gh_class_variational_nonneg
    (by omega : 0 < m) (by norm_num : 0 < 2) D)

end DegreeSix.GeneralTensor
