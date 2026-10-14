import DegreeSix.TensorAmplitudeCentering
import DegreeSix.CubeNormalizerLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

def amplitudeTest (q : ℕ) (y w : Potential) : Potential :=
  amplitudeProfile y ((1/(q : ℝ)^2) • w)

def normalizedAmplitudeTest (q : ℕ) (y w : Potential) : Potential :=
  normalizeProfile (amplitudeTest q y w)

def amplitudeTestNormalizer (q : ℕ) (y w : Potential) : ℝ :=
  vectorCubeNormalizer (amplitudeTest q y w 0)*vectorCubeNormalizer (amplitudeTest q y w 1)*
    vectorCubeNormalizer (amplitudeTest q y w 2)

theorem inverse_natural_sequence_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) :
    Tendsto (fun n => (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
  simpa only [Function.comp_def] using
    tendsto_inv_atTop_zero.comp (tendsto_natCast_atTop_atTop.comp hq)

theorem amplitude_test_cube_mass (q : ℕ) (y w : Potential) (hy : y ∈ unitDomain)
    (hc : ∀ r, (∑ i, (y r i)^3*w r i)=0) (r : Fin 3) :
    vectorCubeMass (amplitudeTest q y w r)=1+
      3/(q : ℝ)^4*weightedSquare (fun i => (y r i)^3) (w r)+
      1/(q : ℝ)^6*weightedThird (fun i => (y r i)^3) (w r) := by
  rw [amplitudeTest,amplitude_scaled_cube_mass y w hy _ r (hc r)]
  simp only [one_div,inv_pow]
  ring

theorem amplitude_test_mode_mass_limits {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (y w : ι → Potential) (β x : Potential)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain)
    (hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) (r : Fin 3) :
    Tendsto (fun n => vectorCubeMass (amplitudeTest (q n) (y n) (w n) r)) l (𝓝 (1 : ℝ)) ∧
    Tendsto (fun n => (q n : ℝ)^4*(vectorCubeMass (amplitudeTest (q n) (y n) (w n) r)-1))
      l (𝓝 (3*weightedSquare (β r) (x r))) := by
  let V : ι → ℝ := fun n => weightedSquare (fun i => (y n r i)^3) (w n r)
  let T : ι → ℝ := fun n => weightedThird (fun i => (y n r i)^3) (w n r)
  have hV : Tendsto V l (𝓝 (weightedSquare (β r) (x r))) :=
    weighted_square_limit _ _ _ _ (hβ r) (hw r)
  have hT : Tendsto T l (𝓝 (weightedThird (β r) (x r))) :=
    weighted_third_limit _ _ _ _ (hβ r) (hw r)
  have hi := inverse_natural_sequence_limit q hq
  have he : (fun n => vectorCubeMass (amplitudeTest (q n) (y n) (w n) r)) =ᶠ[l]
      (fun n => 1+3*((q n : ℝ)⁻¹)^4*V n+((q n : ℝ)⁻¹)^6*T n) := by
    filter_upwards [hy,hc] with n hyn hcn
    rw [amplitude_test_cube_mass _ _ _ hyn hcn]
    dsimp [V,T]
    simp only [inv_pow,div_eq_mul_inv,one_mul]
  have he4 : (fun n => (q n : ℝ)^4*(vectorCubeMass (amplitudeTest (q n) (y n) (w n) r)-1))
      =ᶠ[l] (fun n => 3*V n+((q n : ℝ)⁻¹)^2*T n) := by
    filter_upwards [he,hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hen hqn
    rw [hen]
    have hn : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
    field_simp
    <;> ring
  constructor
  · apply (tendsto_congr' he).mpr
    have h : Tendsto (fun n => 1+3*((q n : ℝ)⁻¹)^4*V n+((q n : ℝ)⁻¹)^6*T n)
        l (𝓝 ((1 : ℝ)+3*0^4*weightedSquare (β r) (x r)+0^6*weightedThird (β r) (x r))) :=
      (tendsto_const_nhds.add ((tendsto_const_nhds.mul (hi.pow 4)).mul hV)).add ((hi.pow 6).mul hT)
    convert h using 1 <;> norm_num
  · apply (tendsto_congr' he4).mpr
    simpa only [zero_pow (by decide : (2 : ℕ) ≠ 0),zero_mul,add_zero] using
      (tendsto_const_nhds.mul hV).add ((hi.pow 2).mul hT)

/-- Eventual admissibility is proved for the actual independently normalized
    test. Positivity of the tensor or its limiting support is not needed. -/
theorem normalized_amplitude_test_mem {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (y w : ι → Potential) (β x : Potential)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain)
    (hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    ∀ᶠ n in l, normalizedAmplitudeTest (q n) (y n) (w n) ∈ unitDomain := by
  have hi := inverse_natural_sequence_limit q hq
  have hsmall : ∀ r i, ∀ᶠ n in l, 0 < 1+1/(q n : ℝ)^2*w n r i := by
    intro r i
    have hz : Tendsto (fun n => 1+1/(q n : ℝ)^2*w n r i) l (𝓝 (1 : ℝ)) := by
      simpa only [one_div,inv_pow,zero_pow (by decide : (2 : ℕ) ≠ 0),zero_mul,add_zero] using
        tendsto_const_nhds.add ((hi.pow 2).mul (hw r i))
    exact (tendsto_order.mp hz).1 0 (by norm_num)
  have hmass : ∀ r, ∀ᶠ n in l, 0 < vectorCubeMass (amplitudeTest (q n) (y n) (w n) r) := by
    intro r
    exact (tendsto_order.mp (amplitude_test_mode_mass_limits q hq y w β x hy hc hβ hw r).1).1
      0 (by norm_num)
  filter_upwards [hy,Filter.eventually_all.mpr (fun r => Filter.eventually_all.mpr (hsmall r)),
    Filter.eventually_all.mpr hmass] with n hyn hsn hmn
  apply normalize_profile_mem _ _ hmn
  intro r i
  exact mul_nonneg (hyn.1 r i) (hsn r i).le

theorem amplitude_test_normalizer_limits {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (y w : ι → Potential) (β x : Potential)
    (hy : ∀ᶠ n in l, y n ∈ unitDomain)
    (hc : ∀ᶠ n in l, ∀ r, (∑ i, (y n r i)^3*w n r i)=0)
    (hβ : ∀ r i, Tendsto (fun n => (y n r i)^3) l (𝓝 (β r i)))
    (hw : ∀ r i, Tendsto (fun n => w n r i) l (𝓝 (x r i))) :
    Tendsto (fun n => amplitudeTestNormalizer (q n) (y n) (w n)) l (𝓝 (1 : ℝ)) ∧
    Tendsto (fun n => (q n : ℝ)^4*(amplitudeTestNormalizer (q n) (y n) (w n)-1))
      l (𝓝 (-(∑ r, weightedSquare (β r) (x r)))) := by
  let N : Fin 3 → ι → ℝ := fun r n => vectorCubeNormalizer (amplitudeTest (q n) (y n) (w n) r)
  have hN : ∀ r, Tendsto (N r) l (𝓝 (1 : ℝ)) := fun r =>
    vector_cube_normalizer_limit _ (amplitude_test_mode_mass_limits q hq y w β x hy hc hβ hw r).1
  have hN4 : ∀ r, Tendsto (fun n => (q n : ℝ)^4*(N r n-1)) l
      (𝓝 (-weightedSquare (β r) (x r))) := by
    intro r
    have hm := amplitude_test_mode_mass_limits q hq y w β x hy hc hβ hw r
    convert vector_cube_normalizer_scaled_limit _ hm.1 hm.2 using 1
    ring
  constructor
  · simpa only [amplitudeTestNormalizer,one_mul] using ((hN 0).mul (hN 1)).mul (hN 2)
  · have h := three_normalizers_scaled_limit N (fun n => (q n : ℝ)^4)
      (fun r => -weightedSquare (β r) (x r)) hN hN4
    simpa only [amplitudeTestNormalizer,N,Fin.sum_univ_three,neg_add] using h

end DegreeSix.Tensor
