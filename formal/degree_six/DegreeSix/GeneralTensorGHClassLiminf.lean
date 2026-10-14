import DegreeSix.GeneralTensorGHClassSeedCluster
import DegreeSix.GeneralTensorBoundedClusterLower
import Mathlib.Order.LiminfLimsup

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- One profile bound, chosen before every residue class and every sequence. -/
def ghUniformMinimizerProfileFamily (m T r : ℕ) (D : ℝ) : Prop :=
  ∃ Q : ℕ, 1 ≤ Q ∧
    ∀ q : ℕ, Q ≤ q →
      ∀ A : IntegerTensor m T, A ∈ integerDomain m T q r →
        norm (integerToReal A) = integerMinimum m T q r →
        ∃ high : Fin T → Fin m → Bool,
          ghMinimizerStructure m T r q A high ∧
          (fun t i => centeredLayerDeviation r q A high t i) ∈
            centeredLayerProfileFamily m T r D

theorem gh_uniform_minimizer_profile_family_exists {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m) :
    ∃ D : ℝ, 0 ≤ D ∧ ghUniformMinimizerProfileFamily m T r D := by
  obtain ⟨D, hD, _, Q, hQ, hf⟩ :=
    gh_minimizer_eventual_orientation_profile hm hT hr hrm
  exact ⟨D, hD, Q, hQ, hf⟩

/-- Every finite cluster of the true minimum gap in a residue class bounds
its seeded finite-profile variational value. All minimizers, orientations,
profiles, and tensor limits are constructed inside the proof. -/
theorem gh_class_variational_bound_on_cluster {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hfamily : ghUniformMinimizerProfileFamily m T r D)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hclass : ∀ᶠ n in atTop, q n % P = s)
    (L : ℝ)
    (hcluster : Tendsto (fun n => ghScaledIntegerGap m T r (q n))
      atTop (𝓝 L)) :
    ghClassVariationalMinimum m T r P s D ≤ (L : EReal) := by
  obtain ⟨A, hAall⟩ := gh_integer_minimizer_sequence (show 0 < m by omega)
    (m := m) (T := T) (r := r) q
  have hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r :=
    Filter.Eventually.of_forall (fun n => (hAall n).1)
  have hmin : ∀ᶠ n in atTop,
      norm (integerToReal (A n)) = integerMinimum m T (q n) r :=
    Filter.Eventually.of_forall (fun n => (hAall n).2)
  obtain ⟨C, high, δ, B, L', φ, _hC, hφ, hseed, hB, _hcenter,
    henergy, _hqφ, hgap, _hL0, _hLC⟩ :=
    gh_integer_minimizer_class_seed_cluster hm hT hr hrm D hfamily
      q hq A hA hmin hclass
  have he : (fun n => (q (φ n) : ℝ)^3 *
      (norm (integerToReal (A (φ n))) - relaxedMinimum m T (q (φ n)) r)) =
      (fun n => ghScaledIntegerGap m T r (q (φ n))) := by
    funext n
    unfold ghScaledIntegerGap
    rw [(hAall (φ n)).2]
  rw [he] at hgap
  have hsame : L' = L := tendsto_nhds_unique hgap
    (hcluster.comp hφ.tendsto_atTop)
  rw [hsame] at henergy
  exact (gh_class_variational_le_test D high δ hseed B hB).trans henergy

/-- Global lower bound for every divergent sequence in the prescribed class.
No convergence of the gap, profile, or tensor is assumed. -/
theorem gh_class_variational_eventual_lower {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hfamily : ghUniformMinimizerProfileFamily m T r D)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hclass : ∀ᶠ n in atTop, q n % P = s)
    (b : ℝ) (hb : (b : EReal) < ghClassVariationalMinimum m T r P s D) :
    ∀ᶠ n in atTop, b ≤ ghScaledIntegerGap m T r (q n) := by
  obtain ⟨C, _hC, Q, hQ, hupper⟩ :=
    finite_gh_eventual_integer_upper hm hT hr hrm
  have hbound : ∀ᶠ n in atTop,
      ghScaledIntegerGap m T r (q n) ∈ Set.Icc (0 : ℝ) C := by
    filter_upwards [hq.eventually (eventually_ge_atTop Q)] with n hqn
    exact gh_minimizer_scaled_gap_bounds C hm hT hQ hqn hupper
  apply bounded_cluster_ereal_eventual_lower
    (fun n => ghScaledIntegerGap m T r (q n)) C
    (ghClassVariationalMinimum m T r P s D) hbound _ b hb
  intro L φ hφ hlim
  exact gh_class_variational_bound_on_cluster hm hT hr hrm D hfamily
    (fun n => q (φ n)) (hq.comp hφ.tendsto_atTop)
    (hφ.tendsto_atTop.eventually hclass) L hlim

/-- The exact extended-real liminf formulation of the same global lower
bound. It is still only one side of the desired classwise limit theorem. -/
theorem gh_class_variational_le_liminf {m T r P s : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (D : ℝ) (hfamily : ghUniformMinimizerProfileFamily m T r D)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hclass : ∀ᶠ n in atTop, q n % P = s) :
    ghClassVariationalMinimum m T r P s D ≤
      Filter.liminf (fun n => (ghScaledIntegerGap m T r (q n) : EReal)) atTop := by
  apply le_of_forall_lt
  intro a ha
  obtain ⟨b, hab, hb⟩ := EReal.lt_iff_exists_real_btwn.mp ha
  have hevent := gh_class_variational_eventual_lower hm hT hr hrm D hfamily
    q hq hclass b hb
  have hle : (b : EReal) ≤
      Filter.liminf (fun n => (ghScaledIntegerGap m T r (q n) : EReal)) atTop :=
    le_liminf_of_le (by isBoundedDefault)
      (hevent.mono (fun _ hn => EReal.coe_le_coe_iff.mpr hn))
  exact hab.trans_le hle

end DegreeSix.GeneralTensor
