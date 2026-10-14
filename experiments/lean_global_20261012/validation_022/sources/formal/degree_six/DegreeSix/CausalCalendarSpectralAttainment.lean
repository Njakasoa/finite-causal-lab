import DegreeSix.CausalPositiveSpectralCalendar
import DegreeSix.CausalEmissionCompactness
import DegreeSix.TensorPositiveRegularization

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter
variable {L : Type*} [Fintype L] [Nonempty L]

omit [Nonempty L] in
theorem calendar_tensor_occupied_cell_positive (f : Calendar L D6State) (i : L) :
    0 < Tensor.castTensor (calendarTensor f) (calendarCell f i) := by
  have hh : 1 ≤ calendarTensor f (calendarCell f i) := by
    have hi : (if calendarCell f i=calendarCell f i then 1 else 0 : ℕ)=1 := by simp
    rw [← hi]
    exact Finset.single_le_sum (f := fun j : L => if calendarCell f j=calendarCell f i then 1 else 0)
      (fun j _ => Nat.zero_le _) (Finset.mem_univ i)
  change 0 < (calendarTensor f (calendarCell f i) : ℝ)
  exact_mod_cast (show 0 < calendarTensor f (calendarCell f i) by omega)

theorem calendar_tensor_norm_positive (f : Calendar L D6State) :
    0 < Tensor.norm (Tensor.castTensor (calendarTensor f)) := by
  let i : L := Classical.choice inferInstance
  exact Tensor.norm_positive_of_cell _ (calendarCell f i) (calendar_tensor_occupied_cell_positive f i)

/-- Spectral attainment for every finite nonempty calendar. No assumption
    is made on cell positivity, support connectivity, distinct cells or
    occupied states. The same labels and sixteen states are retained. -/
theorem calendar_spectral_attainment (f : Calendar L D6State) :
    ∃ c : CalendarEmissions L D6State, CalendarSupported f c ∧
      ∀ i, 1/(Tensor.norm (Tensor.castTensor (calendarTensor f)))^3 ≤
        c 0 (f 0 i) i*(c 1 (f 1 i) i*c 2 (f 2 i) i) := by
  let A := Tensor.castTensor (calendarTensor f)
  have hA (e : Tensor.Cell) : 0 ≤ A e := Nat.cast_nonneg _
  have hn : 0 < Tensor.norm A := calendar_tensor_norm_positive f
  choose b hb hs using (fun n : ℕ => positive_majorant_calendar f (Tensor.positiveRegularization A n)
    (Tensor.positive_regularization_positive A hA n) (Tensor.positive_regularization_majorizes A n))
  obtain ⟨c,φ,hφ,hlim⟩ := calendar_emissions_compact_subsequence b
  have hc : CalendarSupported f c := calendar_supported_limit f (fun n => b (φ n)) c
    (fun n => hb (φ n)) hlim
  refine ⟨c,hc,?_⟩
  have hnorm := (Tensor.positive_regularization_norm_tendsto A).comp hφ.tendsto_atTop
  have hv : Tendsto (fun n => 1/(Tensor.norm (Tensor.positiveRegularization A (φ n)))^3)
      atTop (𝓝 (1/(Tensor.norm A)^3)) :=
    tendsto_const_nhds.div (hnorm.pow 3) (pow_ne_zero 3 (ne_of_gt hn))
  intro i
  have hp := (hlim 0 (f 0 i) i).mul ((hlim 1 (f 1 i) i).mul (hlim 2 (f 2 i) i))
  exact le_of_tendsto_of_tendsto hv hp (Eventually.of_forall (fun n => hs (φ n) i))

end DegreeSix.Causal
