import DegreeSix.ProfileBalancing
import DegreeSix.IntegerProfiles
import Mathlib.Topology.Order.Basic
import Mathlib.Topology.Algebra.Order.Field

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open Filter
open scoped Topology

def gamma : ℝ := 2025/524288
def scalarSlope : ℝ := 45/128

theorem gamma_positive : 0<gamma := by norm_num [gamma]
theorem gamma_normalization : scalarSlope^2/32=gamma := by norm_num [scalarSlope,gamma]

/-- Exact rescaling of the limiting Taylor polynomial; its analytic derivation
    from tensor norms is deliberately not hidden in this algebraic statement. -/
theorem limiting_polynomial (B : Weights) (δ p : Potential) :
    -(scalarSlope/3)*dot δ (-(3*scalarSlope/16) • p)-
      (8/9)*quadratic B (-(3*scalarSlope/16) • p)=gamma*objective B δ p := by
  rw [dot_smul_right,quadratic_smul]
  unfold objective scalarSlope gamma
  ring

/-- Pointwise Taylor tests imply a lower bound for any finite cluster limit.
    A singular coupling needs no inverse or rank assumption. If its energy is
    infinite, this conclusion excludes a finite cluster limit. -/
theorem cluster_energy_bound {ι : Type*} {l : Filter ι} [NeBot l]
    {gap : ι → ℝ} {L : ℝ} (hgap : Tendsto gap l (𝓝 L))
    (B : Weights) (δ : Potential) (test : Potential → ι → ℝ)
    (htest : ∀ p, centered p → Tendsto (test p) l (𝓝 (gamma*objective B δ p)))
    (hdom : ∀ p, centered p → ∀ᶠ n in l, test p n≤gap n) :
    energy B δ≤((L/gamma : ℝ) : EReal) := by
  apply (bound_iff_energy_le B δ (L/gamma)).mp
  intro p hp
  have h : gamma*objective B δ p≤L :=
    le_of_tendsto_of_tendsto (htest p hp) hgap (hdom p hp)
  exact (le_div_iff₀ gamma_positive).mpr (by nlinarith)

/-- Raccord of a finite cluster to D6 through a concrete, already verified
    comparison chain. This is conditional on the displayed analytic test limits. -/
theorem compared_cluster_lower_bound {ι : Type*} {l : Filter ι} [NeBot l]
    {t : ℝ} (ht : t ∈ Set.Ioo lower upper) (hf : thetaPoly.aeval t=0)
    {gap : ι → ℝ} {L : ℝ} (hgap : Tendsto gap l (𝓝 L))
    {B : Weights} (hB : Feasible B) {δ : Potential} (hPB : ProfileMoves δ charge)
    (test : Potential → ι → ℝ)
    (htest : ∀ p, centered p → Tendsto (test p) l (𝓝 (gamma*objective B δ p)))
    (hdom : ∀ p, centered p → ∀ᶠ n in l, test p n≤gap n) :
    gamma*pencilEnergy t≤L := by
  have hE := cluster_energy_bound hgap B δ test htest hdom
  have hR := (bound_iff_energy_le B δ (L/gamma)).mpr hE
  have h := compared_profile_lower_bound ht hf hPB hB hR
  nlinarith [(le_div_iff₀ gamma_positive).mp h]

/-- A lower test and arbitrarily accurate recovery sequences give convergence.
    These hypotheses are explicit analytic obligations, not new axioms. -/
theorem recovery_squeeze {ι : Type*} {l : Filter ι} {gap lowerTest : ι → ℝ}
    {C : ℝ} (hlo : Tendsto lowerTest l (𝓝 C))
    (hbound : ∀ᶠ n in l, lowerTest n≤gap n)
    (hrec : ∀ ε : ℝ, 0<ε → ∃ upperTest : ι → ℝ,
      Tendsto upperTest l (𝓝 (C+ε)) ∧ ∀ᶠ n in l, gap n≤upperTest n) :
    Tendsto gap l (𝓝 C) := by
  apply tendsto_order.mpr
  constructor
  · intro a ha
    filter_upwards [(tendsto_order.mp hlo).1 a ha,hbound] with n hn hb
    exact lt_of_lt_of_le hn hb
  · intro b hb
    obtain ⟨upperTest,hu,hgu⟩ := hrec ((b-C)/2) (by linarith)
    have ht : C+(b-C)/2<b := by linarith
    filter_upwards [(tendsto_order.mp hu).2 b ht,hgu] with n hn hg
    exact lt_of_le_of_lt hg hn

def residueFilter (m r : ℕ) : Filter ℕ := atTop ⊓ principal {n | n%m=r}

/-- Finite unions of residue classes preserve a common limit. In particular the
    sixty classes modulo 2700 exhaust q=7+45k. -/
theorem finite_residue_union {α : Type*} [TopologicalSpace α]
    (m : ℕ) (hm : 0<m) (f : ℕ → α) (C : α)
    (h : ∀ r : Fin m, Tendsto f (residueFilter m r.val) (𝓝 C)) :
    Tendsto f atTop (𝓝 C) := by
  rw [Filter.tendsto_def]
  intro s hs
  have hr : ∀ r : Fin m, ∀ᶠ n in (atTop : Filter ℕ), n%m=r.val → f n∈s := by
    intro r
    exact Filter.eventually_inf_principal.mp ((h r).eventually hs)
  have hall := Filter.eventually_all.mpr hr
  filter_upwards [hall] with n hn
  exact hn ⟨n%m,Nat.mod_lt n hm⟩ rfl

theorem sixty_residue_union (f : ℕ → ℝ) (C : ℝ)
    (h : ∀ r : Fin 60, Tendsto (fun k => f (7+45*k)) (residueFilter 60 r.val) (𝓝 C)) :
    Tendsto (fun k => f (7+45*k)) atTop (𝓝 C) :=
  finite_residue_union 60 (by omega) _ C h

theorem sixty_residue_arithmetic (k : ℕ) :
    (7+45*k)%2700=7+45*(k%60) := by omega

end DegreeSix.Coupling
