import DegreeSix.FiniteFirstLayerProfiles
import DegreeSix.ProfileConstruction

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling DegreeSix.Balancing

/-- The actual first-layer profile of any canonical central balanced integer
    tensor satisfies all CP conditions. No optimality or profile assumption. -/
theorem canonical_integer_profile_conditions (k : ℕ) (A : IntegerTensor)
    (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, naturalMargin A r i=45*k+7+highIndicator r i) :
    ProfileConditions (45*k+7) (firstLayerProfile (45*k+7) A) := by
  let B := splitCentralTensor (castTensor A)
  let δ := firstLayerProfile (45*k+7) A
  have hcr : ∀ e, ¬centralCell e → castTensor A e=0 := by
    intro e he
    simp only [castTensor,hc e he,Nat.cast_zero]
  have htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=
      (45*(k : ℝ)+7)+highIndicator r i := by
    apply split_central_total_margins _ _ hcr
    intro r i
    rw [cast_tensor_margin,hd]
    push_cast
    ring
  have hs : ∀ a i j k, ¬allowed a i j k → B a i j k=0 := split_central_supported _
  have hn : ∀ a i j k, 0 ≤ B a i j k := split_central_nonnegative _ (fun _ => Nat.cast_nonneg _)
  have hm : layerMass B 0=90*(k : ℝ)+4 := by
    have h := central_first_layer_mass (45*(k : ℝ)+7) B hs htotal
    linarith
  have hfirst : ∀ r i, Coupling.margin B 0 r i=referenceDegree k (physicalSide r i)+δ r i := by
    intro r i
    rw [physical_reference_degree]
    dsimp [B,δ,firstLayerProfile]
    push_cast
    ring
  refine ⟨?_,?_,?_⟩
  · intro r i
    refine ⟨naturalMargin (splitCentralNatural A 0) r i,?_,?_⟩
    · have hbound : (naturalMargin (splitCentralNatural A 0) r i : ℝ) ≤
          (45*(k : ℝ)+7)+highIndicator r i := by
        rw [← split_central_margin_cast]
        have hn1 := weights_margin_nonnegative hn 1 r i
        linarith [htotal r i]
      exact_mod_cast hbound
    · rw [← split_central_margin_cast]
      dsimp [firstLayerProfile]
      ring
  · intro r
    have h := layer_mode_mass B 0 r
    simp only [hfirst,Finset.sum_add_distrib,physical_reference_sum,hm] at h
    linarith
  · have hh (r : Fin 3) (i : Labels) :
        Coupling.margin B 0 r i*(highIndicator r i : ℝ)=
          (if physicalSide r i=1 then referenceDegree k (physicalSide r i) else 0)+
          (if physicalSide r i=1 then δ r i else 0) := by
      rw [← physical_side_indicator,hfirst]
      rcases side_cases (physicalSide r i) with hi | hi <;> simp [hi]
    have h := layer_high_mass B hs 0
    simp only [hh,Finset.sum_add_distrib,physical_high_reference_sum,hm,
      Fin.val_zero,Nat.cast_zero,zero_add,one_mul] at h
    have hz : (∑ r, ∑ i, if physicalSide r i=1 then δ r i else 0)=0 := by
      simp only [Fin.sum_univ_three] at h
      rw [Fin.sum_univ_three]
      linarith
    simpa only [physical_side_high] using hz

theorem canonical_integer_profile_conditions_congruence (q : ℕ) (hmod : q%45=7)
    (A : IntegerTensor) (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, naturalMargin A r i=q+highIndicator r i) :
    ProfileConditions q (firstLayerProfile q A) := by
  have he : q=45*(q/45)+7 := by omega
  rw [he] at hd ⊢
  exact canonical_integer_profile_conditions _ A hc hd

theorem canonical_integer_profile_realizable (q : ℕ) (hmod : q%45=7)
    (A : IntegerTensor) (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, naturalMargin A r i=q+highIndicator r i) :
    ∃ P : IntegerPlan, RealizesProfile q (firstLayerProfile q A) P :=
  (profile_conditions_iff_realizable_congruence q hmod _).mp
    (canonical_integer_profile_conditions_congruence q hmod A hc hd)

theorem canonical_integer_profile_global_pb {θ : ℝ} (hθ : θ ∈ Set.Ioo lower upper)
    (hf : thetaPoly.aeval θ=0) (q : ℕ) (hmod : q%45=7)
    (A : IntegerTensor) (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, naturalMargin A r i=q+highIndicator r i)
    {C : Weights} (hC : Coupling.Feasible C) :
    (pencilEnergy θ : EReal)≤Coupling.energy C (firstLayerProfile q A) :=
  physical_global_pb_congruence hθ hf q hmod _
    (canonical_integer_profile_conditions_congruence q hmod A hc hd) hC

end DegreeSix.Tensor
