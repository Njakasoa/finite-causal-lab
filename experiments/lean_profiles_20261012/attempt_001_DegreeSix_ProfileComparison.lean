import DegreeSix.CouplingMain
import Mathlib.Analysis.Convex.Function

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Coupling
open scoped BigOperators

/-- A finite upper certificate; its universal quantifier includes every centered potential. -/
def EnergyBound (B : Weights) (δ : Potential) (R : ℝ) : Prop :=
  ∀ p : Potential, centered p → objective B δ p ≤ R

def mixWeights (a : ℝ) (B C : Weights) : Weights :=
  fun l i j k => (1-a)*B l i j k+a*C l i j k

def mixProfile (a : ℝ) (δ ε : Potential) : Potential :=
  fun t i => (1-a)*δ t i+a*ε t i

theorem centered_mix (a : ℝ) {δ ε : Potential} (hδ : centered δ) (hε : centered ε) :
    centered (mixProfile a δ ε) := by
  intro t
  simp [mixProfile, Finset.sum_add_distrib, ← Finset.mul_sum, hδ t, hε t]

theorem margin_mix (a : ℝ) (B C : Weights) (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin (mixWeights a B C) l t i=(1-a)*margin B l t i+a*margin C l t i := by
  fin_cases t <;> simp [margin, mixWeights, Finset.sum_add_distrib, ← Finset.mul_sum]

theorem feasible_mix {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    {B C : Weights} (hB : Feasible B) (hC : Feasible C) :
    Feasible (mixWeights a B C) := by
  refine ⟨fun l i j k => add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hB.1 l i j k))
    (mul_nonneg ha (hC.1 l i j k)), ?_, ?_⟩
  · intro l i j k hn
    simp [mixWeights, hB.2.1 l i j k hn, hC.2.1 l i j k hn]
  · intro l t i
    rw [margin_mix, hB.2.2, hC.2.2]
    ring

theorem objective_mix (a : ℝ) (B C : Weights) (δ ε p : Potential) :
    objective (mixWeights a B C) (mixProfile a δ ε) p =
      (1-a)*objective B δ p+a*objective C ε p := by
  have hd : dot (mixProfile a δ ε) p=(1-a)*dot δ p+a*dot ε p := by
    simp [dot, mixProfile, add_mul, mul_assoc, Finset.sum_add_distrib, ← Finset.mul_sum]
  have hq : quadratic (mixWeights a B C) p=(1-a)*quadratic B p+a*quadratic C p := by
    unfold quadratic bilinear mixWeights
    simp only [add_mul, mul_assoc, total_add, total_smul]
  unfold objective
  rw [hd,hq]
  ring

/-- Joint convexity is proved at the level of witnesses, without assuming attainment
    of the infimum over couplings or finiteness of all competing energies. -/
theorem bound_mix {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    {B C : Weights} {δ ε : Potential} {R S : ℝ}
    (hB : EnergyBound B δ R) (hC : EnergyBound C ε S) :
    EnergyBound (mixWeights a B C) (mixProfile a δ ε) ((1-a)*R+a*S) := by
  intro p hp
  rw [objective_mix]
  exact add_le_add (mul_le_mul_of_nonneg_left (hB p hp) (sub_nonneg.mpr ha'))
    (mul_le_mul_of_nonneg_left (hC p hp) ha)

theorem bound_iff_energy_le (B : Weights) (δ : Potential) (R : ℝ) :
    EnergyBound B δ R ↔ energy B δ ≤ (R : EReal) := by
  constructor
  · intro h
    exact iSup_le (fun p => EReal.coe_le_coe_iff.mpr (h p.val p.property))
  · intro h p hp
    exact EReal.coe_le_coe_iff.mp
      (le_trans (le_iSup_of_le ⟨p,hp⟩ le_rfl) h)

theorem energy_nonneg (B : Weights) (δ : Potential) : 0 ≤ energy B δ := by
  have hz : centered (0 : Potential) := by simp [centered]
  have ho : objective B δ 0=0 := by
    simp [objective,dot,quadratic,bilinear,total]
  have h := le_iSup_of_le (α := EReal) ⟨(0 : Potential),hz⟩ (le_rfl :
    (objective B δ 0 : EReal) ≤ (objective B δ 0 : EReal))
  simpa only [ho,EReal.coe_zero] using h

theorem centered_smul (a : ℝ) {p : Potential} (hp : centered p) : centered (a • p) := by
  intro t
  simp [Pi.smul_apply, smul_eq_mul, ← Finset.mul_sum, hp t]

theorem dot_smul_right (a : ℝ) (p q : Potential) : dot p (a • q)=a*dot p q := by
  simp [dot, Pi.smul_apply, smul_eq_mul, mul_left_comm, ← Finset.mul_sum]

theorem quadratic_smul (a : ℝ) (B : Weights) (p : Potential) :
    quadratic B (a • p)=a^2*quadratic B p := by
  unfold quadratic bilinear
  rw [← total_smul]
  congr 1
  funext l i j k
  simp only [Pi.smul_apply, smul_eq_mul]
  ring

/-- Universal coercive bound used to control all profiles, including singular couplings. -/
theorem profile_norm_lower_bound {B : Weights} (hB : Feasible B)
    {δ : Potential} (hδ : centered δ) :
    ((dot δ δ/3 : ℝ) : EReal) ≤ energy B δ := by
  have hc : 0 ≤ cost B δ := total_nonneg (fun l i j k =>
    mul_nonneg (hB.1 l i j k) (sq_nonneg _))
  have hq : quadratic B δ ≤ 3*dot δ δ := by
    rw [quadratic_cost (total_margins hB)]
    linarith
  have ho : dot δ δ/3 ≤ objective B δ ((1/3 : ℝ) • δ) := by
    rw [objective,dot_smul_right,quadratic_smul]
    nlinarith
  exact le_trans (EReal.coe_le_coe_iff.mpr ho)
    (le_iSup_of_le ⟨(1/3 : ℝ) • δ,centered_smul _ hδ⟩ le_rfl)

end DegreeSix.Coupling
