import DegreeSix.IntegerMinimizerExtraction
import DegreeSix.CanonicalProfileFeasibility

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter

/-- Every diverging sequence in the D6 congruence class has a cluster of the
    actual minimum gaps above the algebraic constant. All structural, CP and
    limiting feasibility hypotheses are derived from actual minimizers. -/
theorem integer_minimum_gap_pb_cluster {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (hmod : ∀ᶠ n in atTop, q n%45=7) :
    ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∃ L ∈ Set.Icc (0 : ℝ) integerGapConstant,
      gamma*pencilEnergy θ≤L ∧
      Tendsto (fun n => scaledIntegerGap (q (φ n))) atTop (𝓝 L) := by
  obtain ⟨φ,hφ,A,hA,δ,_hδ,C,hC,L,hL,hprofile,hst,hcells,hgap⟩ :=
    integer_minimizer_subsequence q hq
  let B : ℕ → Weights := fun n => splitCentralTensor (castTensor (A n))
  have hqφ : Tendsto (fun n => q (φ n)) atTop atTop := hq.comp hφ.tendsto_atTop
  have hBc : ∀ a i j k, Tendsto (fun n => B n a i j k/(q (φ n) : ℝ)) atTop (𝓝 (C a i j k)) :=
    hcells
  have hBm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q (φ n) : ℝ)+highIndicator r i := by
    filter_upwards [hst] with n hn
    exact canonical_split_balanced _ _ hn.2 hn.1
  have hBδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q (φ n)) r i)
      atTop (𝓝 (δ r i)) := by
    intro r i
    have he : (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q (φ n)) r i)=fun _ => δ r i := by
      funext n
      exact congrFun (congrFun (hprofile n) r) i
    rw [he]
    exact tendsto_const_nhds
  have he : (fun n => (q (φ n) : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q (φ n))))
      =ᶠ[atTop] (fun n => scaledIntegerGap (q (φ n))) := by
    filter_upwards [hst] with n hn
    have hc : ∀ e, ¬centralCell e → castTensor (A n) e=0 := by
      intro e h
      simp only [castTensor,hn.2 e h,Nat.cast_zero]
    dsimp only [B,scaledIntegerGap]
    rw [merged_split_central _ hc,(hA n).2]
  have henergy := feasible_layer_cluster_energy_bound (fun n => q (φ n)) hqφ B C δ
    (Filter.Eventually.of_forall (fun n => split_central_nonnegative _ (fun _ => Nat.cast_nonneg _)))
    (Filter.Eventually.of_forall (fun n => split_central_supported _)) hBm hBc hBδ
    ((tendsto_congr' he).mpr hgap)
  obtain ⟨n,hn,hm⟩ := (hst.and (hφ.tendsto_atTop.eventually hmod)).exists
  have hpb := canonical_integer_profile_global_pb hθ hf (q (φ n)) hm (A n) hn.2 hn.1 hC
  rw [hprofile n] at hpb
  have hreal : pencilEnergy θ≤L/gamma := by
    exact_mod_cast hpb.trans henergy
  have hgamma : (0 : ℝ)<gamma := by norm_num [gamma]
  have hl : gamma*pencilEnergy θ≤L := by
    have hh := (le_div_iff₀ hgamma).mp hreal
    nlinarith
  exact ⟨φ,hφ,L,hL,hl,hgap⟩

end DegreeSix.Tensor
