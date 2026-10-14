import DegreeSix.CanonicalCentralLayers

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.Balancing

def firstLayerProfile (q : ℕ) (A : IntegerTensor) : Potential :=
  fun r i => Coupling.margin (splitCentralTensor (castTensor A)) 0 r i-relaxedDegree q r i

def firstLayerSquareBound (K : ℝ) : ℝ := 33554432*K

/-- The explicit scalar slope converts the already controlled derivative
    residual into a q-independent bound on the first-layer error. -/
theorem scaled_residual_controls_first_layer (q : ℕ) (hq : 40 ≤ q)
    (h : ℕ) (hh : h ≤ 1) (ρ δ : ℝ)
    (hrel : ρ=(scalarParameter q-(scalarParameter q)^2)*δ/(scalarParameter q)^(3*h)) :
    δ^2 ≤ 256*(q : ℝ)^2*ρ^2 := by
  let t := scalarParameter q
  let T := t^(3*h)
  let F := (q : ℝ)*(t^2-t)
  have ht := scalar_parameter_small_bounds q (by omega)
  have htp : 0 < t := by dsimp [t]; linarith
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have hT : 0 ≤ T := pow_nonneg htp.le _
  have hTu : T ≤ 2 := by
    have hs : h=0 ∨ h=1 := by omega
    rcases hs with hs | hs
    · simp only [T,hs,Nat.mul_zero,pow_zero]
      norm_num
    · simp only [T,hs,Nat.mul_one]
      have hc := pow_le_pow_left₀ htp.le ht.2 3
      norm_num at hc
      linarith
  have hF : 1/8 ≤ F := by
    have hs := scalar_parameter_slope_lower_forty q hq
    have he := mul_nonneg hqp.le (sq_nonneg (t-1))
    dsimp [F,t] at *
    nlinarith only [hs,he]
  have hF2 : (1/64 : ℝ) ≤ F^2 := by
    have h := pow_le_pow_left₀ (by norm_num : (0 : ℝ) ≤ 1/8) hF 2
    norm_num at h
    exact h
  have hT2 : T^2 ≤ 4 := by nlinarith only [hT,hTu]
  have hm : ρ*T=(t-t^2)*δ := (eq_div_iff (ne_of_gt (pow_pos htp (3*h)))).mp hrel
  have he : (q : ℝ)^2*ρ^2*T^2=F^2*δ^2 := by
    have h := congrArg (fun z : ℝ => ((q : ℝ)*z)^2) hm
    dsimp [F]
    nlinarith only [h]
  have hlo := mul_le_mul_of_nonneg_right hF2 (sq_nonneg δ)
  have hhi := mul_le_mul_of_nonneg_left hT2 (mul_nonneg (sq_nonneg (q : ℝ)) (sq_nonneg ρ))
  nlinarith only [he,hlo,hhi]

theorem central_balanced_first_layer_bound (K : ℝ) (q : ℕ) (hq : 40 ≤ q)
    (A : IntegerTensor) (hA : A ∈ integerDomain q)
    (hc : ∀ e, ¬centralCell e → A e=0)
    (hd : ∀ r i, naturalMargin A r i=q+highIndicator r i)
    (hnear : norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3) :
    ∀ r i, (firstLayerProfile q A r i)^2 ≤ firstLayerSquareBound K := by
  have hn : ∀ e, 0 ≤ castTensor A e := fun e => Nat.cast_nonneg _
  have hcr : ∀ e, ¬centralCell e → castTensor A e=0 := by
    intro e he
    simp only [castTensor,hc e he,Nat.cast_zero]
  have hct : ∀ e, ¬centralTypesCell highIndicator e → castTensor A e=0 := by
    intro e he
    apply hcr e
    intro hh
    apply he
    unfold centralTypesCell centralCell at *
    omega
  have hdr (r : Fin 3) (i : Labels) : margin (castTensor A) r i=(q : ℝ)+highIndicator r i := by
    rw [cast_tensor_margin,hd,Nat.cast_add]
  have hm := canonical_type_high_moment q (castTensor A) hdr
  let B := splitCentralTensor (castTensor A)
  have hs := split_central_supported (castTensor A)
  have htotal := split_central_total_margins q (castTensor A) hcr hdr
  intro r i
  let ρ := modeResidual (castTensor A) (normalizedReference (scalarParameter q)) (relaxedMinimum q) r i
  have hρ : ρ^2 ≤ 131072*K/(q : ℝ)^2 := near_central_type_residual_square q hq K
    (castTensor A) hn highIndicator high_indicator_binary high_indicator_sum hct
    (integer_mass_real q hA) hm hnear r i
  have hrel := canonical_stationary_residual q (by omega) B hs htotal r i
  rw [merged_split_central (castTensor A) hcr] at hrel
  have hδ := scaled_residual_controls_first_layer q hq (highIndicator r i) (high_indicator_binary r i)
    ρ (firstLayerProfile q A r i) hrel
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have hscaled := mul_le_mul_of_nonneg_left hρ (sq_nonneg (q : ℝ))
  have he : (q : ℝ)^2*(131072*K/(q : ℝ)^2)=131072*K := by field_simp
  rw [he] at hscaled
  unfold firstLayerSquareBound
  nlinarith only [hδ,hscaled]

/-- One common threshold and one common profile bound for every near tensor,
    after an actual norm-preserving canonical permutation. -/
theorem near_integer_bounded_first_layer_profiles (K : ℝ) (hK : 0 ≤ K) :
    ∃ Q : ℕ, 48 ≤ Q ∧ ∀ q : ℕ, Q ≤ q → ∀ A : IntegerTensor,
      A ∈ integerDomain q → norm (castTensor A)-relaxedMinimum q ≤ K/(q : ℝ)^3 →
      ∃ π : TensorPermutations,
        permuteIntegerTensor π A ∈ integerDomain q ∧
        norm (castTensor (permuteIntegerTensor π A))=norm (castTensor A) ∧
        (∀ r i, naturalMargin (permuteIntegerTensor π A) r i=q+highIndicator r i) ∧
        (∀ e, ¬centralCell e → permuteIntegerTensor π A e=0) ∧
        (∀ r i, (firstLayerProfile q (permuteIntegerTensor π A) r i)^2 ≤ firstLayerSquareBound K) := by
  obtain ⟨Q,hQ,h⟩ := near_integer_canonical_central_balance K hK
  refine ⟨Q,hQ,?_⟩
  intro q hq A hA hnear
  obtain ⟨π,hAp,hnorm,hd,hc⟩ := h q hq A hA hnear
  refine ⟨π,hAp,hnorm,hd,hc,?_⟩
  apply central_balanced_first_layer_bound K q (by omega) _ hAp hc hd
  rw [hnorm]
  exact hnear

end DegreeSix.Tensor
