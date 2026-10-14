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

/-- The G037 class lower bound and any matching eventual upper bound give
convergence of the genuine scaled integer minimum gap along every divergent
size sequence in that class. No gap cluster is assumed. -/
theorem gh_class_gap_tendsto_of_eventual_upper {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D M : ℝ) (hfamily : ghUniformMinimizerProfileFamily m T r D)
    (hclassmin : ghClassVariationalMinimum m T r P s D = (M : EReal))
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hclass : ∀ᶠ n in atTop, q n % P = s)
    (hupper : ∀ ε : ℝ, 0 < ε →
      ∀ᶠ n in atTop, ghScaledIntegerGap m T r (q n) < M+ε) :
    Tendsto (fun n => ghScaledIntegerGap m T r (q n)) atTop (𝓝 M) := by
  apply tendsto_order.mpr
  constructor
  · intro a ha
    let b : ℝ := (a+M)/2
    have hab : a < b := by dsimp [b]; linarith
    have hbM : b < M := by dsimp [b]; linarith
    have hbelow : (b : EReal) < ghClassVariationalMinimum m T r P s D := by
      rw [hclassmin]
      exact EReal.coe_lt_coe_iff.mpr hbM
    have hlower := gh_class_variational_eventual_lower hm hT hr hrm D hfamily
      q hq hclass b hbelow
    filter_upwards [hlower] with n hn
    exact hab.trans_le hn
  · intro b hb
    have hε : 0 < b-M := by linarith
    have h := hupper (b-M) hε
    filter_upwards [h] with n hn
    linarith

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
