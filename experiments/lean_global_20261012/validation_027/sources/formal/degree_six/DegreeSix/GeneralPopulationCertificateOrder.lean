import DegreeSix.GeneralPopulationPartialInfimum

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation

variable {SourceMode SourceCategory SourceCell SourceLayer : Type*}
variable {TargetMode TargetCategory TargetCell TargetLayer : Type*}
variable [Fintype SourceMode] [Fintype SourceCategory] [Fintype SourceCell]
variable [Fintype TargetMode] [Fintype TargetCategory] [Fintype TargetCell]

/-- Transport of genuine finite certificates orders the actual partial infima.
    The models may have different mode, category, cell and layer types and all
    parameters may differ. No finiteness, feasibility or attainment is assumed. -/
theorem partial_energy_le_of_certificate_transport
    {sourceIncidence : SourceCell → SourceMode → SourceCategory}
    {sourceLayer : SourceCell → SourceLayer} {sourceU : SourceLayer → SourceCategory → ℝ}
    {sourceAllowed : SourceCell → Prop} {sourceHorizon : ℝ} {sourceCharge : SourceCategory → ℝ}
    {n : Population SourceMode SourceCategory}
    {targetIncidence : TargetCell → TargetMode → TargetCategory}
    {targetLayer : TargetCell → TargetLayer} {targetU : TargetLayer → TargetCategory → ℝ}
    {targetAllowed : TargetCell → Prop} {targetHorizon : ℝ} {targetCharge : TargetCategory → ℝ}
    {m : Population TargetMode TargetCategory}
    (h : ∀ R : ℝ,
      Certificate sourceIncidence sourceLayer sourceU sourceAllowed sourceHorizon sourceCharge n R →
      Certificate targetIncidence targetLayer targetU targetAllowed targetHorizon targetCharge m R) :
    partialEnergy targetIncidence targetLayer targetU targetAllowed targetHorizon targetCharge m ≤
      partialEnergy sourceIncidence sourceLayer sourceU sourceAllowed sourceHorizon sourceCharge n := by
  by_cases hs : partialEnergy sourceIncidence sourceLayer sourceU sourceAllowed
      sourceHorizon sourceCharge n = ⊤
  · rw [hs]
    exact le_top
  have he := EReal.coe_toReal hs (partial_energy_ne_bot sourceIncidence sourceLayer
    sourceU sourceAllowed sourceHorizon sourceCharge n)
  rw [← he]
  apply (partial_energy_le_iff_approx targetIncidence targetLayer targetU
    targetAllowed targetHorizon targetCharge m _).mpr
  intro ε hε
  apply h
  exact (partial_energy_le_iff_approx sourceIncidence sourceLayer sourceU
    sourceAllowed sourceHorizon sourceCharge n _).mp (le_of_eq he.symm) ε hε

/-- Two transports imply equality of extended values, including `+∞`.
    Equality of the actual minimizing coupling is neither needed nor claimed. -/
theorem partial_energy_eq_of_certificate_transports
    {sourceIncidence : SourceCell → SourceMode → SourceCategory}
    {sourceLayer : SourceCell → SourceLayer} {sourceU : SourceLayer → SourceCategory → ℝ}
    {sourceAllowed : SourceCell → Prop} {sourceHorizon : ℝ} {sourceCharge : SourceCategory → ℝ}
    {n : Population SourceMode SourceCategory}
    {targetIncidence : TargetCell → TargetMode → TargetCategory}
    {targetLayer : TargetCell → TargetLayer} {targetU : TargetLayer → TargetCategory → ℝ}
    {targetAllowed : TargetCell → Prop} {targetHorizon : ℝ} {targetCharge : TargetCategory → ℝ}
    {m : Population TargetMode TargetCategory}
    (hst : ∀ R : ℝ,
      Certificate sourceIncidence sourceLayer sourceU sourceAllowed sourceHorizon sourceCharge n R →
      Certificate targetIncidence targetLayer targetU targetAllowed targetHorizon targetCharge m R)
    (hts : ∀ R : ℝ,
      Certificate targetIncidence targetLayer targetU targetAllowed targetHorizon targetCharge m R →
      Certificate sourceIncidence sourceLayer sourceU sourceAllowed sourceHorizon sourceCharge n R) :
    partialEnergy targetIncidence targetLayer targetU targetAllowed targetHorizon targetCharge m =
      partialEnergy sourceIncidence sourceLayer sourceU sourceAllowed sourceHorizon sourceCharge n := by
  exact le_antisymm (partial_energy_le_of_certificate_transport hst)
    (partial_energy_le_of_certificate_transport hts)

end DegreeSix.GeneralPopulation
