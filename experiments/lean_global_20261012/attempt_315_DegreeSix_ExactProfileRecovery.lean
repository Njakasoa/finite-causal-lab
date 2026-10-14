import DegreeSix.RationalCouplingIncrement
import DegreeSix.LayerLimitFeasibility

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

def recoveryParameter (k : ℕ) : ℕ := 97+45*k

/-- The residue selects a fixed canonical seed. The quotient counts full
    increments; no rounding or correction of the profile is involved. -/
def recoveryLayers (m : ℕ) (H : NaturalLayers) (k : ℕ) : NaturalLayers :=
  fun l i j s => naturalPlanLayer (canonicalPlan (k%m)) l (i,j,s)+(k/m)*H l i j s

def recoveryWeights (m : ℕ) (H : NaturalLayers) (k : ℕ) : Weights :=
  castLayers (recoveryLayers m H k)

def recoveryTensor (m : ℕ) (H : NaturalLayers) (k : ℕ) : IntegerTensor :=
  fun e => ∑ l, recoveryLayers m H k l e.1 e.2.1 e.2.2

theorem recovery_parameter_decomposition (m k : ℕ) :
    (recoveryParameter k : ℝ)=(recoveryParameter (k%m) : ℝ)+
      ((k/m : ℕ) : ℝ)*(45*(m : ℝ)) := by
  have hk : (k : ℝ)=((k%m : ℕ) : ℝ)+(m : ℝ)*((k/m : ℕ) : ℝ) := by
    exact_mod_cast (Nat.mod_add_div k m).symm
  simp only [recoveryParameter,Nat.cast_add,Nat.cast_mul,Nat.cast_ofNat]
  rw [hk]
  ring

theorem recovery_weights_formula {C : Weights} {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (k : ℕ) (l : Fin 2) (i j s : Labels) :
    recoveryWeights m H k l i j s=planTensor (canonicalPlan (k%m)) l i j s+
      ((k/m : ℕ) : ℝ)*(45*(m : ℝ))*C l i j s := by
  simp only [recoveryWeights,recoveryLayers,castLayers,Nat.cast_add,Nat.cast_mul,
    natural_plan_layer_cast]
  rw [show (H l i j s : ℝ)=castLayers H l i j s from rfl,hH]
  ring

theorem recovery_weights_nonneg (m : ℕ) (H : NaturalLayers) (k : ℕ)
    (l : Fin 2) (i j s : Labels) : 0 ≤ recoveryWeights m H k l i j s :=
  cast_layers_nonneg _ _ _ _ _

theorem recovery_weights_supported {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (k : ℕ) (l : Fin 2) (i j s : Labels) (hs : ¬allowed l i j s) :
    recoveryWeights m H k l i j s=0 := by
  rw [recovery_weights_formula hH,
    planTensor_supported (canonicalPlan_supported (k%m)) l i j s hs,
    hC.2.1 l i j s hs,mul_zero,zero_add]

theorem recovery_weights_margin {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (k : ℕ) (l : Fin 2) (r : Fin 3) (i : Labels) :
    Coupling.margin (recoveryWeights m H k) l r i=
      Coupling.margin (planTensor (canonicalPlan (k%m))) l r i+
        ((k/m : ℕ) : ℝ)*(45*(m : ℝ))*target l r i := by
  have he : recoveryWeights m H k=(fun l i j s =>
      planTensor (canonicalPlan (k%m)) l i j s+
        (((k/m : ℕ) : ℝ)*(45*(m : ℝ)))*C l i j s) := by
    funext l i j s
    exact recovery_weights_formula hH k l i j s
  rw [he,coupling_margin_add,coupling_margin_scalar,hC.2.2]

/-- The first-layer discrepancy is exactly the canonical charge for every
    parameter, including the first seed and zero quotient. -/
theorem recovery_first_margin {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (k : ℕ) (r : Fin 3) (i : Labels) :
    Coupling.margin (recoveryWeights m H k) 0 r i=
      relaxedDegree (recoveryParameter k) r i+charge r i := by
  rw [recovery_weights_margin hC hH,planTensor_margin,
    canonicalPlan_first_margin,relaxed_degree_target_identity,relaxed_degree_target_identity,
    recovery_parameter_decomposition m k]
  change (((recoveryParameter (k%m) : ℝ)-5)*target 0 r i+charge r i)+
    ((k/m : ℕ) : ℝ)*(45*(m : ℝ))*target 0 r i=_
  ring

theorem recovery_total_margin {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s)
    (k : ℕ) (r : Fin 3) (i : Labels) :
    Coupling.margin (recoveryWeights m H k) 0 r i+
      Coupling.margin (recoveryWeights m H k) 1 r i=
        (recoveryParameter k : ℝ)+highIndicator r i := by
  rw [recovery_weights_margin hC hH,recovery_weights_margin hC hH,
    planTensor_margin,planTensor_margin]
  have hc : (integerMargin (canonicalPlan (k%m)) 0 r i : ℝ)+
      (integerMargin (canonicalPlan (k%m)) 1 r i : ℝ)=
        (recoveryParameter (k%m) : ℝ)+highIndicator r i := by
    exact_mod_cast canonicalPlan_total_margin (k%m) r i
  rw [second_target_complement,recovery_parameter_decomposition m k]
  linarith

theorem cast_recovery_tensor (m : ℕ) (H : NaturalLayers) (k : ℕ) :
    castTensor (recoveryTensor m H k)=mergedTensor (recoveryWeights m H k) := by
  funext e
  simp only [castTensor,recoveryTensor,Nat.cast_sum,mergedTensor,recoveryWeights,castLayers]

/-- An actual integer-domain competitor, with exact mass, rather than just
    a compatible real coupling or a table of proposed degrees. -/
theorem recovery_mem_integer_domain {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s) (k : ℕ) :
    recoveryTensor m H k ∈ integerDomain (recoveryParameter k) := by
  have hm := merged_tensor_mass (recoveryParameter k) (recoveryWeights m H k)
    (recovery_total_margin hC hH k)
  rw [← cast_recovery_tensor,cast_tensor_mass] at hm
  change (∑ e, recoveryTensor m H k e)=16*recoveryParameter k+10
  exact_mod_cast hm

theorem integer_minimum_upper_recovery {C : Weights} (hC : Feasible C)
    {m : ℕ} {H : NaturalLayers}
    (hH : ∀ l i j s, castLayers H l i j s=(45*(m : ℝ))*C l i j s) (k : ℕ) :
    integerMinimum (recoveryParameter k) ≤ norm (mergedTensor (recoveryWeights m H k)) := by
  rw [← cast_recovery_tensor]
  exact integer_minimum_le _ (recovery_mem_integer_domain hC hH k)

end DegreeSix.Tensor
