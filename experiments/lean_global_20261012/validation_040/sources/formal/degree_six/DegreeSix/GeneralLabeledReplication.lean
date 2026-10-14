import DegreeSix.GeneralPopulationEnergyEquivalence
import DegreeSix.GeneralPopulationPartialInfimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.Labeled
open scoped BigOperators

variable {Mode Label Category Layer : Type*}
variable [Fintype Mode] [Fintype Label] [Fintype Category] [Fintype Layer]
variable [DecidableEq Mode] [DecidableEq Label] [DecidableEq Category] [DecidableEq Layer]

/-- A mathematical replicated label set. The category in each mode is copied
    from the original label. No operational machine or additional memory is defined. -/
def cloneMap (g : Mode → Label → Category) (s : ℕ) : Mode → Label × Fin s → Category :=
  fun t z => g t z.1

omit [Fintype Mode] [Fintype Label] [Fintype Layer] [DecidableEq Mode]
  [DecidableEq Label] [DecidableEq Layer] in
theorem count_eq_indicator_sum {Index : Type*} [Fintype Index]
    (f : Index → Category) (c : Category) :
    Partitions.count f c=∑ i, if f i=c then (1 : ℝ) else 0 := by
  classical
  simpa only [mul_ite,mul_one,mul_zero,Fintype.sum_ite_eq'] using
    Partitions.sum_counts f (fun d => if d=c then (1 : ℝ) else 0)

omit [Fintype Mode] [Fintype Layer] [DecidableEq Mode] [DecidableEq Label]
  [DecidableEq Layer] in
/-- Every actual category fiber is multiplied by the number of copies.
    Empty fibers and zero copies are included in this exact count identity. -/
theorem counts_clone (g : Mode → Label → Category) (s : ℕ) :
    counts (cloneMap g s)=(s : ℝ) • counts g := by
  classical
  funext t c
  change Partitions.count (cloneMap g s t) c=(s : ℝ)*Partitions.count (g t) c
  calc
    _ = ∑ z : Label × Fin s, if g t z.1=c then (1 : ℝ) else 0 :=
      count_eq_indicator_sum (cloneMap g s t) c
    _ = ∑ i : Label, ∑ _j : Fin s, if g t i=c then (1 : ℝ) else 0 := by
      rw [Fintype.sum_prod_type]
    _ = (s : ℝ)*(∑ i : Label, if g t i=c then (1 : ℝ) else 0) := by
      simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul,
        ← Finset.mul_sum]
    _ = _ := congrArg (fun r : ℝ => (s : ℝ)*r) (count_eq_indicator_sum (g t) c).symm

/-- Replication scales the actual extended infimum, for every original
    mode-dependent category arrangement. No permutation invariance of the
    original labeled profile is assumed. Zero copies are valid: both sides
    use the explicit EReal convention `0*(+∞)=0`.
    This is a comparison of mathematical optimization problems, not a claim
    that the operational machine may use additional persistent states. -/
theorem labeled_partial_energy_clone (g : Mode → Label → Category) (s : ℕ)
    (u : Layer → Category → ℝ) (allowed : Layer × (Mode → Category) → Prop)
    (hu : ∀ c, ∑ l, u l c=1) {horizon : ℝ} (hh : 1 ≤ horizon) (δ : Category → ℝ) :
    labeledPartialEnergy (cloneMap g s) u allowed horizon (fun t z => δ (cloneMap g s t z))=
      (s : EReal)*labeledPartialEnergy g u allowed horizon (fun t i => δ (g t i)) := by
  rw [← population_labeled_partial_energy_eq (cloneMap g s) u allowed hu hh δ,
    counts_clone,partial_energy_smul _ (Nat.cast_nonneg s),
    population_labeled_partial_energy_eq g u allowed hu hh δ]
  simp only [EReal.coe_natCast]

end DegreeSix.GeneralPopulation.Labeled
