import DegreeSix.TensorMaximizerLocalization
import DegreeSix.ScalarReferenceExpansion

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical Topology
open DegreeSix.Coupling Filter

/-- A strictly positive central limit yields a common positive cell lower
    bound and a common eventual threshold; no such constant is assumed. -/
theorem positive_limit_central_lower (A : ℕ → RealTensor) (B : RealTensor)
    (hlim : ∀ e, Tendsto (fun q : ℕ => A q e/(q : ℝ)) atTop (𝓝 (B e)))
    (hpos : ∀ e, centralCell e → 0 < B e) :
    ∃ κ : ℝ, 0 < κ ∧ ∀ᶠ q : ℕ in atTop, ∀ e, centralCell e → κ*(q : ℝ) ≤ A q e := by
  let f : Cell → ℝ := fun e => if centralCell e then B e else 1
  have hf : ∀ e, 0 < f e := by
    intro e
    dsimp [f]
    split
    · exact hpos e (by assumption)
    · norm_num
  obtain ⟨e0,_,hmin⟩ := Finset.exists_min_image (Finset.univ : Finset Cell) f Finset.univ_nonempty
  let κ := f e0/2
  have hκ : 0 < κ := by dsimp [κ]; positivity [hf e0]
  refine ⟨κ,hκ,?_⟩
  have he : ∀ e, ∀ᶠ q : ℕ in atTop, centralCell e → κ ≤ A q e/(q : ℝ) := by
    intro e
    by_cases hc : centralCell e
    · have hκB : κ < B e := by
        have hm := hmin e (Finset.mem_univ e)
        simp only [f,hc,ite_true] at hm
        dsimp [κ]
        linarith [hf e0]
      filter_upwards [(tendsto_order.mp (hlim e)).1 κ hκB] with q hq
      exact fun _ => hq.le
    · exact Filter.Eventually.of_forall (fun _ h => (hc h).elim)
  filter_upwards [Filter.eventually_all.mpr he,eventually_ge_atTop (1 : ℕ)] with q hq hq1
  intro e hc
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  exact (le_div_iff₀ hqp).mp (hq e hc)

/-- For a sequence with a strictly positive central normalized limit and
    uniformly bounded first-layer profile, every maximizer eventually lies
    in the same compact interior region in cubic coordinates. -/
theorem positive_sequence_maximizers_interior (B : ℕ → Weights) (Ainf : RealTensor)
    (hlim : ∀ e, Tendsto (fun q : ℕ => mergedTensor (B q) e/(q : ℝ)) atTop (𝓝 (Ainf e)))
    (hpos : ∀ e, centralCell e → 0 < Ainf e)
    (hn : ∀ᶠ q : ℕ in atTop, ∀ l i j k, 0 ≤ B q l i j k)
    (hs : ∀ᶠ q : ℕ in atTop, ∀ l i j k, ¬allowed l i j k → B q l i j k=0)
    (htotal : ∀ᶠ q : ℕ in atTop, ∀ r i,
      Coupling.margin (B q) 0 r i+Coupling.margin (B q) 1 r i=(q : ℝ)+highIndicator r i)
    {R : ℝ} (hR : 0 ≤ R)
    (hd : ∀ᶠ q : ℕ in atTop, ∀ r i,
      |Coupling.margin (B q) 0 r i-relaxedDegree q r i| ≤ R) :
    ∀ᶠ q : ℕ in atTop, ∀ p ∈ unitDomain,
      evaluate (mergedTensor (B q)) p=norm (mergedTensor (B q)) →
        ∀ r i, 1/64 < (p r i)^3 ∧ (p r i)^3 ≤ 1 := by
  obtain ⟨κ,hκ,hlo⟩ := positive_limit_central_lower (fun q => mergedTensor (B q)) Ainf hlim hpos
  have hi := (tendsto_inv_atTop_zero.comp tendsto_natCast_atTop_atTop :
    Tendsto (fun q : ℕ => (q : ℝ)⁻¹) atTop (𝓝 (0 : ℝ)))
  have hsmall : ∀ᶠ q : ℕ in atTop, localizationConstant κ R/(q : ℝ)^4 < 1/4096 := by
    have hz : Tendsto (fun q : ℕ => localizationConstant κ R/(q : ℝ)^4) atTop (𝓝 (0 : ℝ)) := by
      simpa only [div_eq_mul_inv,inv_pow,zero_pow (by decide : (4 : ℕ) ≠ 0),mul_zero,Function.comp_def] using
        (tendsto_const_nhds.mul (hi.pow 4) :
          Tendsto (fun q : ℕ => localizationConstant κ R*((q : ℝ)⁻¹)^4) atTop
            (𝓝 (localizationConstant κ R*(0 : ℝ)^4)))
    exact (tendsto_order.mp hz).2 _ (by norm_num)
  filter_upwards [hn,hs,htotal,hd,hlo,hsmall,eventually_ge_atTop (6 : ℕ)] with
    q hnq hsq htq hdq hlq hsmallq hq
  intro p hp hmax r i
  have hloc := central_maximizer_localization q hq (B q) hnq hsq htq hκ hR hlq hdq hp hmax
  have ht := scalar_parameter_small_bounds q hq
  refine ⟨displacement_forces_interior ht.1 ht.2 p (hloc.trans_lt hsmallq) r i,?_⟩
  have hx := unit_coordinate_bounds hp r i
  calc
    _ ≤ (1 : ℝ)^3 := by gcongr <;> first | exact hx.1 | exact hx.2
    _ = 1 := by norm_num

end DegreeSix.Tensor
