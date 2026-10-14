import DegreeSix.GeneralPopulationPartialInfimum
import Mathlib.Topology.Semicontinuity.Basic
import Mathlib.Topology.Instances.EReal.Lemmas
import Mathlib.Topology.Order.Compact

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation
open scoped BigOperators

variable {Mode Category Cell Layer : Type*}
variable [Fintype Mode] [Fintype Category] [Fintype Cell]

theorem continuous_objective_weights (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n x : Population Mode Category) :
    Continuous (fun β : Weights Cell => objective incidence horizon δ n β x) := by
  unfold objective
  fun_prop

/-- The supremum of continuous real-valued affine tests is lower
    semicontinuous as an EReal-valued function, even where the energy is infinite. -/
theorem lowerSemicontinuous_energy_weights (incidence : Cell → Mode → Category) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category) :
    LowerSemicontinuous (fun β : Weights Cell => energy incidence horizon δ n β) := by
  unfold energy
  apply lowerSemicontinuous_iSup
  intro x
  exact (continuous_coe_real_ereal.comp
    (continuous_objective_weights incidence horizon δ n x)).lowerSemicontinuous

omit [Fintype Mode] [Fintype Category] in
theorem continuous_margin_weights (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (l : Layer) (t : Mode) (c : Category) :
    Continuous (fun β : Weights Cell => margin incidence layer β l t c) := by
  classical
  unfold margin
  apply continuous_finsetSum
  intro e _
  by_cases h : layer e=l ∧ incidence e t=c
  · simpa only [h,and_self,ite_true] using (continuous_apply e : Continuous (fun β : Weights Cell => β e))
  · simpa only [h,ite_false] using (continuous_const : Continuous (fun _ : Weights Cell => (0 : ℝ)))

omit [Fintype Mode] [Fintype Category] in
theorem isClosed_feasible (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (n : Population Mode Category) :
    IsClosed {β : Weights Cell | Feasible incidence layer u allowed n β} := by
  unfold Feasible
  simp only [Set.ofPred_and,Set.ofPred_forall]
  refine (isClosed_iInter (fun t => isClosed_iInter (fun c => isClosed_const))).inter ?_
  refine (isClosed_iInter (fun e => isClosed_le continuous_const (continuous_apply e))).inter ?_
  refine (isClosed_iInter (fun e => isClosed_iInter (fun _ =>
    isClosed_eq (continuous_apply e) continuous_const))).inter ?_
  exact isClosed_iInter (fun l => isClosed_iInter (fun t => isClosed_iInter (fun c =>
    isClosed_eq (continuous_margin_weights incidence layer l t c) continuous_const)))

omit [Fintype Mode] [Fintype Category] in
theorem cell_le_margin {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {β : Weights Cell} (hβ : ∀ e, 0 ≤ β e) (e : Cell) (t : Mode) :
    β e ≤ margin incidence layer β (layer e) t (incidence e t) := by
  classical
  have h := Finset.single_le_sum
    (s := (Finset.univ : Finset Cell))
    (f := fun z => if layer z=layer e ∧ incidence z t=incidence e t then β z else 0)
    (fun z _ => by split_ifs; exact hβ z; exact le_rfl) (Finset.mem_univ e)
  simpa only [margin,eq_self_iff_true,and_self,ite_true] using h

omit [Fintype Mode] [Fintype Category] in
/-- A fixed mode bounds every cell by its prescribed layer/category margin.
    A nonempty mode type is required for this compactness argument. No positive
    populations, nonzero cells, positive slopes or support rank are assumed. -/
theorem isCompact_feasible [Nonempty Mode] (incidence : Cell → Mode → Category)
    (layer : Cell → Layer) (u : Layer → Category → ℝ) (allowed : Cell → Prop)
    (n : Population Mode Category) :
    IsCompact {β : Weights Cell | Feasible incidence layer u allowed n β} := by
  classical
  let t₀ : Mode := Classical.choice inferInstance
  let R : Cell → ℝ := fun e => n t₀ (incidence e t₀)*u (layer e) (incidence e t₀)
  have hbox : IsCompact {β : Weights Cell | ∀ e, β e ∈ Set.Icc 0 (R e)} :=
    isCompact_pi_infinite (fun _ => isCompact_Icc)
  apply hbox.of_isClosed_subset (isClosed_feasible incidence layer u allowed n)
  intro β hβ e
  refine ⟨hβ.2.1 e,?_⟩
  exact (cell_le_margin hβ.2.1 e t₀).trans_eq (hβ.2.2.2 (layer e) t₀ (incidence e t₀))

/-- The actual partial infimum over a nonempty feasible set is attained.
    The energy of the minimizing coupling may be `+∞`; finiteness is not assumed. -/
theorem exists_minimizing_coupling [Nonempty Mode]
    (incidence : Cell → Mode → Category) (layer : Cell → Layer)
    (u : Layer → Category → ℝ) (allowed : Cell → Prop) (horizon : ℝ)
    (δ : Category → ℝ) (n : Population Mode Category)
    (hne : ∃ β : Weights Cell, Feasible incidence layer u allowed n β) :
    ∃ β : Weights Cell, Feasible incidence layer u allowed n β ∧
      energy incidence horizon δ n β=partialEnergy incidence layer u allowed horizon δ n := by
  obtain ⟨β,hβ,hmin⟩ := LowerSemicontinuousOn.exists_isMinOn hne
    (isCompact_feasible incidence layer u allowed n)
    ((lowerSemicontinuous_energy_weights incidence horizon δ n).lowerSemicontinuousOn _)
  refine ⟨β,hβ,le_antisymm ?_ (partial_energy_le_of_feasible hβ)⟩
  apply le_iInf
  intro γ
  exact hmin γ.property

/-- Finiteness of an attained minimum follows from one separate finite
    certificate, and is not hidden in the compactness or semicontinuity proof. -/
theorem exists_finite_minimizing_coupling [Nonempty Mode]
    {incidence : Cell → Mode → Category} {layer : Cell → Layer}
    {u : Layer → Category → ℝ} {allowed : Cell → Prop} {horizon : ℝ}
    {δ : Category → ℝ} {n : Population Mode Category} {R : ℝ}
    (hcert : Certificate incidence layer u allowed horizon δ n R) :
    ∃ β : Weights Cell, Feasible incidence layer u allowed n β ∧
      energy incidence horizon δ n β=partialEnergy incidence layer u allowed horizon δ n ∧
      energy incidence horizon δ n β ≠ ⊤ := by
  have hfinite := (partial_energy_ne_top_iff incidence layer u allowed horizon δ n).mpr ⟨R,hcert⟩
  obtain ⟨γ,hγ,_⟩ := hcert
  obtain ⟨β,hβ,he⟩ := exists_minimizing_coupling incidence layer u allowed horizon δ n ⟨γ,hγ⟩
  refine ⟨β,hβ,he,?_⟩
  rw [he]
  exact hfinite

end DegreeSix.GeneralPopulation
