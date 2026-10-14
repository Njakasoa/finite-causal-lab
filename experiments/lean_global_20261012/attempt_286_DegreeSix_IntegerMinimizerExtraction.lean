import DegreeSix.CentralLayerCompactness
import DegreeSix.CanonicalMinimizerSequence

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter

theorem canonical_split_balanced (q : ℕ) (A : IntegerTensor)
    (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, naturalMargin A r i=q+highIndicator r i) :
    ∀ r i, Coupling.margin (splitCentralTensor (castTensor A)) 0 r i+
      Coupling.margin (splitCentralTensor (castTensor A)) 1 r i=(q : ℝ)+highIndicator r i := by
  apply split_central_total_margins _ _
  · intro e he
    simp only [castTensor,hc e he,Nat.cast_zero]
  · intro r i
    rw [cast_tensor_margin,hd,Nat.cast_add]

/-- A simultaneous extraction from actual minimizers of every diverging
    natural parameter sequence. Canonical form, fixed profile and limiting
    feasibility are all derived, including zero limiting cells. -/
theorem integer_minimizer_subsequence (q : ℕ → ℕ) (hq : Tendsto q atTop atTop) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∃ A : ℕ → IntegerTensor,
      (∀ n, A n ∈ integerDomain (q (φ n)) ∧ norm (castTensor (A n))=integerMinimum (q (φ n))) ∧
      ∃ δ ∈ firstLayerProfileFamily integerGapConstant, ∃ C : Weights, Feasible C ∧
        ∃ L ∈ Set.Icc (0 : ℝ) integerGapConstant,
          (∀ n, firstLayerProfile (q (φ n)) (A n)=δ) ∧
          (∀ᶠ n in atTop, (∀ r i, naturalMargin (A n) r i=q (φ n)+highIndicator r i) ∧
            (∀ e, ¬centralCell e → A n e=0)) ∧
          (∀ a i j k, Tendsto (fun n => scaledCentralLayers (q (φ n)) (A n) a i j k)
            atTop (𝓝 (C a i j k))) ∧
          Tendsto (fun n => scaledIntegerGap (q (φ n))) atTop (𝓝 L) := by
  obtain ⟨A,hA,hstruct⟩ := canonical_minimizer_sequence q hq
  have hf : ∀ᶠ n in atTop, firstLayerProfile (q n) (A n) ∈ firstLayerProfileFamily integerGapConstant := by
    filter_upwards [hstruct] with n hn
    exact hn.2.2
  obtain ⟨δ,hδ,φ,hφ,hprofile⟩ := finite_profile_constant_subsequence _
    (first_layer_profile_family_finite integerGapConstant) _ hf
  have hqφ : Tendsto (fun n => q (φ n)) atTop atTop := hq.comp hφ.tendsto_atTop
  obtain ⟨C,L,hL,ψ,hψ,hcells,hgap⟩ := integer_layers_gap_compact_subsequence
    (fun n => q (φ n)) hqφ (fun n => A (φ n))
    (Filter.Eventually.of_forall (fun n => (hA (φ n)).1))
  let χ : ℕ → ℕ := φ ∘ ψ
  have hχ : StrictMono χ := hφ.comp hψ
  let B : ℕ → Weights := fun n => splitCentralTensor (castTensor (A (χ n)))
  have hqχ : Tendsto (fun n => q (χ n)) atTop atTop := hq.comp hχ.tendsto_atTop
  have hst : ∀ᶠ n in atTop, (∀ r i, naturalMargin (A (χ n)) r i=q (χ n)+highIndicator r i) ∧
      (∀ e, ¬centralCell e → A (χ n) e=0) := by
    filter_upwards [hχ.tendsto_atTop.eventually hstruct] with n hn
    exact ⟨hn.1,hn.2.1⟩
  have hBc : ∀ a i j k, Tendsto (fun n => B n a i j k/(q (χ n) : ℝ)) atTop (𝓝 (C a i j k)) :=
    hcells
  have hBδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q (χ n)) r i)
      atTop (𝓝 (δ r i)) := by
    intro r i
    have he : (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q (χ n)) r i)=fun _ => δ r i := by
      funext n
      exact congrFun (congrFun (hprofile (ψ n)) r) i
    rw [he]
    exact tendsto_const_nhds
  have hBm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q (χ n) : ℝ)+highIndicator r i := by
    filter_upwards [hst] with n hn
    exact canonical_split_balanced _ _ hn.2 hn.1
  have hCf : Feasible C := limiting_layer_coupling_feasible (fun n => q (χ n)) hqχ B C δ
    (Filter.Eventually.of_forall (fun n => split_central_nonnegative _ (fun _ => Nat.cast_nonneg _)))
    (Filter.Eventually.of_forall (fun n => split_central_supported _)) hBm hBc hBδ
  refine ⟨χ,hχ,(fun n => A (χ n)),(fun n => hA (χ n)),δ,hδ,C,hCf,L,hL,?_,hst,hcells,hgap⟩
  exact fun n => hprofile (ψ n)

end DegreeSix.Tensor
