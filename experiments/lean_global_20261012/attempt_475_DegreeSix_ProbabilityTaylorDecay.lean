import DegreeSix.TensorProbabilityTaylor
import DegreeSix.ReferenceTrialSegments
import DegreeSix.ReferenceMaximizerSegments

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem scaled_cubic_remainder_identity {q a : ℝ} (hq : q≠0) (ha : a≠0) (H : ℝ) :
    q^3*((5*(16*q+10)/(3*a^3))*(H/q^2)^3)=
      (5*H^3/(3*a^3))*(16*(q⁻¹)^2+10*(q⁻¹)^3) := by
  field_simp [hq,ha]

theorem probability_scaled_taylor_remainder_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor)
    (p₀ p₁ : ι → Potential) {a H : ℝ} (ha : 0<a)
    (hn : ∀ᶠ n in l, ∀ e, 0≤A n e)
    (hm : ∀ᶠ n in l, mass (A n)=16*(q n : ℝ)+10)
    (hl₀ : ∀ᶠ n in l, ∀ r i, a≤p₀ n r i)
    (hl₁ : ∀ᶠ n in l, ∀ r i, a≤p₁ n r i)
    (hu₀ : ∀ᶠ n in l, ∀ r i, p₀ n r i≤1)
    (hu₁ : ∀ᶠ n in l, ∀ r i, p₁ n r i≤1)
    (hd : ∀ᶠ n in l, ‖p₁ n-p₀ n‖≤H/(q n : ℝ)^2) :
    Tendsto (fun n => (q n : ℝ)^3*probabilityTaylorRemainder (A n) (p₀ n) (p₁ n-p₀ n))
      l (𝓝 0) := by
  have hinv : Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 0) :=
    tendsto_inv_atTop_zero.comp (tendsto_natCast_atTop_atTop.comp hq)
  have hb : Tendsto (fun n => (5*H^3/(3*a^3))*
      (16*((q n : ℝ)⁻¹)^2+10*((q n : ℝ)⁻¹)^3)) l (𝓝 0) := by
    simpa using (((hinv.pow 2).const_mul 16).add ((hinv.pow 3).const_mul 10)).const_mul (5*H^3/(3*a^3))
  apply tendsto_zero_iff_norm_tendsto_zero.mpr
  apply squeeze_zero' (Eventually.of_forall (fun _ => norm_nonneg _)) ?_ hb
  filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)),hn,hm,hl₀,hl₁,hu₀,hu₁,hd]
    with n hqn hnn hmn hl₀n hl₁n hu₀n hu₁n hdn
  have hqpos : (0 : ℝ)<q n := by exact_mod_cast (show 0<q n by omega)
  have ht := probability_taylor_remainder_bound (A n) hnn ha hl₀n hl₁n hu₀n hu₁n
  have hc : 0≤5*mass (A n)/(3*a^3) := by rw [hmn]; positivity
  rw [norm_mul,Real.norm_eq_abs,abs_of_nonneg (pow_nonneg hqpos.le 3),Real.norm_eq_abs]
  calc
    _≤(q n : ℝ)^3*((5*mass (A n)/(3*a^3))*‖p₁ n-p₀ n‖^3) :=
      mul_le_mul_of_nonneg_left ht (pow_nonneg hqpos.le 3)
    _≤(q n : ℝ)^3*((5*mass (A n)/(3*a^3))*(H/(q n : ℝ)^2)^3) := by gcongr
    _=(5*H^3/(3*a^3))*(16*((q n : ℝ)⁻¹)^2+10*((q n : ℝ)⁻¹)^3) := by
      rw [hmn]
      exact scaled_cubic_remainder_identity (ne_of_gt hqpos) (ne_of_gt ha) H

theorem central_maximizer_taylor_remainder_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (p : ι → Potential)
    {κ R : ℝ} (hκ : 0<κ) (hR : 0≤R)
    (hn : ∀ᶠ n in l, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hl : ∀ᶠ n in l, ∀ e, centralCell e → κ*(q n : ℝ)≤mergedTensor (B n) e)
    (hd : ∀ᶠ n in l, ∀ r i, |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i|≤R)
    (hp : ∀ᶠ n in l, p n∈unitDomain)
    (hmax : ∀ᶠ n in l, evaluate (mergedTensor (B n)) (p n)=norm (mergedTensor (B n))) :
    Tendsto (fun n => (q n : ℝ)^3*probabilityTaylorRemainder (mergedTensor (B n))
      (referenceProbability (q n)) (cubeCoordinates (p n)-referenceProbability (q n)))
      l (𝓝 0) := by
  have hinter := central_maximizer_eventually_interior q hq B p hκ hR hn hs hm hl hd hp hmax
  have href := hq.eventually (eventually_ge_atTop (6 : ℕ))
  apply probability_scaled_taylor_remainder_limit q hq _ _ _
    (a := 1/64) (H := Real.sqrt (localizationConstant κ R)) (by norm_num)
  · filter_upwards [hn] with n hnn
    exact merged_nonnegative hnn
  · filter_upwards [hm] with n hmn
    exact merged_tensor_mass (q n) (B n) hmn
  · filter_upwards [href] with n hqn
    intro r i
    have hb := (reference_probability_compact_bounds (q n) hqn r i).1
    linarith
  · filter_upwards [hinter] with n hn
    exact fun r i => (hn r i).le
  · filter_upwards [href] with n hqn
    exact fun r i => (reference_probability_compact_bounds (q n) hqn r i).2
  · filter_upwards [hp] with n hpn
    exact probability_domain_coordinate_upper (cube_coordinates_mem hpn)
  · filter_upwards [href,hn,hs,hm,hl,hd,hp,hmax] with n hqn hnn hsn hmn hln hdn hpn hmaxn
    exact central_maximizer_probability_norm_bound (q n) hqn (B n) hnn hsn hmn hκ hR hln hdn hpn hmaxn

theorem reference_trial_taylor_remainder_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (A : ι → RealTensor)
    (hn : ∀ᶠ n in l, ∀ e, 0≤A n e)
    (hm : ∀ᶠ n in l, mass (A n)=16*(q n : ℝ)+10)
    (h : Potential) (hh : centered h) :
    Tendsto (fun n => (q n : ℝ)^3*probabilityTaylorRemainder (A n)
      (referenceProbability (q n)) (referenceTrial (q n) h-referenceProbability (q n)))
      l (𝓝 0) := by
  have htrial := hq.eventually (reference_trial_eventually_admissible h hh)
  have href := hq.eventually (eventually_ge_atTop (6 : ℕ))
  apply probability_scaled_taylor_remainder_limit q hq A _ _
    (a := 1/64) (H := ‖h‖) (by norm_num) hn hm
  · filter_upwards [href] with n hqn
    intro r i
    have hb := (reference_probability_compact_bounds (q n) hqn r i).1
    linarith
  · filter_upwards [htrial] with n hn
    exact fun r i => (hn.2 r i).1
  · filter_upwards [href] with n hqn
    exact fun r i => (reference_probability_compact_bounds (q n) hqn r i).2
  · filter_upwards [htrial] with n hn
    exact fun r i => (hn.2 r i).2
  · exact Eventually.of_forall (fun n => by
      rw [reference_trial_displacement_norm,div_eq_mul_inv,inv_pow,mul_comm])

end DegreeSix.Tensor
