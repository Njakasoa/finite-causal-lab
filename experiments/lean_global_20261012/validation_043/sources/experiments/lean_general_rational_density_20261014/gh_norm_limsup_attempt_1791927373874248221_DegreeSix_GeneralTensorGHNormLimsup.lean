import DegreeSix.GeneralTensorGHAmplitudeLocalization
import DegreeSix.GeneralTensorMaximizerAmplitudeBounds
import DegreeSix.GeneralTensorMaximizerIGUpper

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology
open Filter

/-- A power-coordinate localization bound gives bounded exact inverse
amplitude coordinates; no convergence of maximizing vectors is supplied. -/
theorem inverse_amplitude_bound_of_q4_displacement {m T : ℕ}
    (hT : 0 < T) (q : ℕ) (hq : 0 < q) (x y : Potential m T)
    (hx : x ∈ unitDomain m T) (hyunit : y ∈ unitDomain m T)
    (hy : ∀ t i, 0 < y t i) (b K : ℝ) (hb : 0 < b) (hK : 0 ≤ K)
    (hfloor : ∀ t i, b ≤ (y t i)^T)
    (hloc : (q : ℝ)^4 * squaredDisplacement x y ≤ K)
    (hsmall : 2*((K+1)/b) ≤ (q : ℝ)^2) :
    ∀ t i, |inverseAmplitudePotential q x y t i| ≤ 4*((K+1)/b) := by
  have hcoord (t : Fin T) (i : Fin m) :
      (q : ℝ)^2 * |(x t i)^T-(y t i)^T| ≤ K+1 := by
    have hterm : ((x t i)^T-(y t i)^T)^2 ≤ squaredDisplacement x y := by
      unfold squaredDisplacement powerDisplacement
      calc
        _ ≤ ∑ j, ((x t j)^T-(y t j)^T)^2 :=
          Finset.single_le_sum (fun j _ => sq_nonneg _) (Finset.mem_univ i)
        _ ≤ ∑ s, ∑ j, ((x s j)^T-(y s j)^T)^2 :=
          Finset.single_le_sum (s := Finset.univ)
            (f := fun s : Fin T => ∑ j : Fin m, ((x s j)^T-(y s j)^T)^2)
            (fun s _ => Finset.sum_nonneg
            (fun j _ => sq_nonneg _)) (Finset.mem_univ t)
    have hmul := mul_le_mul_of_nonneg_left hterm
      (pow_nonneg (Nat.cast_nonneg q : (0 : ℝ) ≤ (q : ℝ)) 4)
    have hsq : ((q : ℝ)^2 * |(x t i)^T-(y t i)^T|)^2 ≤ K := by
      rw [mul_pow, sq_abs]
      nlinarith [hmul, hloc]
    nlinarith [sq_nonneg ((q : ℝ)^2 * |(x t i)^T-(y t i)^T|-1)]
  have hratio : ∀ t i, (q : ℝ)^2 * |x t i/y t i-1| ≤ (K+1)/b := by
    intro t i
    exact amplitude_ratio_scaled_bound hT (x t i) (y t i) (q : ℝ) b (K+1)
      (hx.1 t i) (hy t i) hb (hfloor t i) (hcoord t i)
  exact (inverse_amplitude_bound_of_scaled_ratio q hq x y hyunit
    ((K+1)/b) (by positivity) hsmall hratio).2

/-- A fixed positive limiting dominant support and a bounded recovery
offset produce a uniform bound for the inverse coordinates of EVERY true
maximizer. All row orientations are independent. -/
theorem gh_inverse_amplitude_eventually_bounded {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t) = r)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T) (B : RealTensor m T)
    (D b K : ℝ) (hD : 0 ≤ D) (hb : 0 < b) (hK : 0 ≤ K)
    (hB : ∀ e ∈ rowDominantLayerCells high r, b ≤ B e)
    (hdata : ∀ᶠ n in atTop,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i = if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0) ∧
      (∀ t i, |centeredLayerDeviation r (q n) (A n) high t i| ≤ D) ∧
      (∀ e, |integerToReal (A n) e-(q n : ℝ)*B e| ≤ K)) :
    ∃ W : ℝ, 0 ≤ W ∧ ∀ᶠ n in atTop,
      ∀ x : Potential m T, x ∈ unitDomain m T →
        evaluate (integerToReal (A n)) x = norm (integerToReal (A n)) →
        ∀ t i, |inverseAmplitudePotential (q n) x
          (ghAmplitudePotential hm hT hr hrm high (q n)) t i| ≤ W := by
  let L : ℝ := ((T*m : ℕ) : ℝ) * ((2 : ℝ)^T*D)^2 /
    (layerGraphGamma m T (b/2))^2
  let f : ℝ := 1/(2*(m : ℝ))
  let C : ℝ := (L+1)/f
  have hL : 0 ≤ L := by dsimp [L]; positivity
  have hf : 0 < f := by dsimp [f]; positivity
  have hC : 0 ≤ C := by dsimp [C]; positivity
  have hfloor : ∀ᶠ n in atTop, ∀ t i,
      f ≤ (ghAmplitudePotential hm hT hr hrm high (q n) t i)^T := by
    apply eventually_all.mpr
    intro t
    apply eventually_all.mpr
    intro i
    have hm0 : (0 : ℝ) < (m : ℝ) := by exact_mod_cast (show 0 < m by omega)
    have hfsmall : f < 1/(m : ℝ) := by
      dsimp [f]
      apply (div_lt_div_iff₀ (by positivity : 0 < 2*(m : ℝ)) hm0).2
      linarith
    exact (gh_amplitude_coordinate_power_limit hm hT hr hrm high hh q hq t i).eventually
      (le_mem_nhds hfsmall)
  have hlarge : ∀ᶠ n in atTop, 1 ≤ q n ∧
      2*K ≤ (q n : ℝ)*b ∧ 2*C ≤ (q n : ℝ)^2 := by
    let N : ℕ := max (⌈2*K/b⌉₊+1) (⌈2*C⌉₊+1)
    filter_upwards [hq.eventually (eventually_ge_atTop N)] with n hn
    have hnat : 1 ≤ q n := by dsimp [N] at hn; omega
    have hqn : (1 : ℝ) ≤ (q n : ℝ) := by exact_mod_cast hnat
    have h1 : ⌈2*K/b⌉₊ ≤ q n := by dsimp [N] at hn; omega
    have h2 : ⌈2*C⌉₊ ≤ q n := by dsimp [N] at hn; omega
    have h1r : (⌈2*K/b⌉₊ : ℝ) ≤ (q n : ℝ) := by exact_mod_cast h1
    have h2r : (⌈2*C⌉₊ : ℝ) ≤ (q n : ℝ) := by exact_mod_cast h2
    have hqb : 2*K/b ≤ (q n : ℝ) := (Nat.le_ceil _).trans h1r
    have hqc : 2*C ≤ (q n : ℝ) := (Nat.le_ceil _).trans h2r
    refine ⟨hnat, (div_le_iff₀ hb).mp hqb, ?_⟩
    nlinarith
  refine ⟨4*C, by positivity, ?_⟩
  filter_upwards [hdata, hfloor, hlarge] with n hn hfn hln
  intro x hx hmax
  let y := ghAmplitudePotential hm hT hr hrm high (q n)
  have hz : 0 < ghAmplitudeRoot hm hT hr hrm (q n) := by
    have hs := (finite_gh_positive_root_spec hm hT hr hrm hln.1).1
    change 1 < ghAmplitudeRoot hm hT hr hrm (q n) at hs
    linarith
  have hy : ∀ t i, 0 < y t i := row_scalar_potential_pos
    (by omega : 0 < m) high hz
  have hyunit : y ∈ unitDomain m T := row_scalar_mem
    (by omega : 0 < m) (by omega : 0 < T) high hz
  have hloc : (q n : ℝ)^4*squaredDisplacement x y ≤ L :=
    gh_row_maximizer_q4_of_positive_limit hm hT hr hrm hregular hln.1
      (A n) hn.1 high hh hn.2.1 hn.2.2.1 D hD hn.2.2.2.1
      B b K hb hK hB hn.2.2.2.2 hln.2.1 x hx hmax
  exact inverse_amplitude_bound_of_q4_displacement
    (by omega : 0 < T) (q n) (by omega) x y hx hyunit hy
    f L hf hL hfn hloc hln.2.2

/-- A uniform cell offset derives cellwise convergence; it is not an extra
asymptotic premise of the GH norm upper bound. -/
theorem bounded_natural_offset_ratio_limit {ι : Type*} {l : Filter ι}
    {m T : ℕ} (q : ι → ℕ) (hq : Tendsto q l atTop)
    (A : ι → IntegerTensor m T) (B : RealTensor m T) (K : ℝ)
    (hoffset : ∀ᶠ n in l, ∀ e,
      |integerToReal (A n) e-(q n : ℝ)*B e| ≤ K) (e : Cell m T) :
    Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)) l (𝓝 (B e)) := by
  have hi := amplitude_inverse_natural_limit q hq
  have hupper : Tendsto (fun n => K/(q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, mul_zero] using hi.const_mul K
  have hlower : Tendsto (fun n => -K/(q n : ℝ)) l (𝓝 (0 : ℝ)) := by
    simpa only [div_eq_mul_inv, mul_zero] using hi.const_mul (-K)
  have hclose : ∀ᶠ n in l,
      |(A n e : ℝ)/(q n : ℝ)-B e| ≤ K/(q n : ℝ) := by
    filter_upwards [hoffset, hq.eventually (eventually_ge_atTop (1 : ℕ))]
      with n hn hqn
    have hq0 : (0 : ℝ) < (q n : ℝ) := by exact_mod_cast (show 0 < q n by omega)
    have he : (A n e : ℝ)/(q n : ℝ)-B e =
        ((A n e : ℝ)-(q n : ℝ)*B e)/(q n : ℝ) := by field_simp
    rw [he, abs_div, abs_of_pos hq0]
    exact (div_le_div_iff_of_pos_right hq0).mpr (hn e)
  have hd : Tendsto (fun n => (A n e : ℝ)/(q n : ℝ)-B e)
      l (𝓝 (0 : ℝ)) := by
    apply hlower.squeeze' hupper
    · filter_upwards [hclose] with n hn
      simpa only [neg_div] using (abs_le.mp hn).1
    · filter_upwards [hclose] with n hn
      exact (abs_le.mp hn).2
  simpa only [sub_add_cancel, zero_add] using hd.add
    (tendsto_const_nhds : Tendsto (fun _ : ι => B e) l (𝓝 (B e)))

/-- The real norm upper bound is now derived from actual natural GH data,
a constant centered profile, positive limiting dominant cells and a fixed
cell offset. Reference limits, residual limits, maximizers, and their
compact amplitude clusters are constructed within the proof. -/
theorem gh_norm_eventual_upper_from_positive_limit {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (hregular : T = 2 →
      0 < DegreeSix.GeneralPopulation.IG.layerRemainder m T r)
    (high : Fin T → Fin m → Bool) (hh : ∀ t, highSize (high t) = r)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T) (B : RealTensor m T) (δ : Potential m T)
    (D b K L : ℝ) (hD : 0 ≤ D) (hb : 0 < b) (hK : 0 ≤ K)
    (hδbound : ∀ t i, |δ t i| ≤ D)
    (hB : ∀ e ∈ rowDominantLayerCells high r, b ≤ B e)
    (hstructure : ∀ᶠ n in atTop,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i = if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0))
    (hprofile : ∀ᶠ n in atTop, ∀ t i,
      centeredLayerDeviation r (q n) (A n) high t i = δ t i)
    (hoffset : ∀ᶠ n in atTop, ∀ e,
      |integerToReal (A n) e-(q n : ℝ)*B e| ≤ K)
    (henergy : igProfileEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal))
    (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n in atTop, (q n : ℝ)^3 *
      (norm (integerToReal (A n))-relaxedMinimum m T (q n) r) < L+ε := by
  let y : ℕ → Potential m T := fun n => ghAmplitudePotential hm hT hr hrm high (q n)
  have hcell := bounded_natural_offset_ratio_limit q hq A B K hoffset
  have hprofilelim : ∀ t i, Tendsto
      (fun n => centeredLayerDeviation r (q n) (A n) high t i)
      atTop (𝓝 (δ t i)) := by
    intro t i
    have he : (fun n => centeredLayerDeviation r (q n) (A n) high t i) =ᶠ[atTop]
        fun _ => δ t i := by
      filter_upwards [hprofile] with n hn
      exact hn t i
    exact (tendsto_congr' he).mpr tendsto_const_nhds
  have hdata : ∀ᶠ n in atTop,
      A n ∈ integerDomain m T (q n) r ∧
      (∀ t i, naturalMargin (A n) t i = if high t i = true then q n+1 else q n) ∧
      (∀ e, rowHighCount high e ≠ finiteGHK m T r (q n) →
        rowHighCount high e ≠ finiteGHK m T r (q n)+1 → A n e=0) ∧
      (∀ t i, |centeredLayerDeviation r (q n) (A n) high t i| ≤ D) ∧
      (∀ e, |integerToReal (A n) e-(q n : ℝ)*B e| ≤ K) := by
    filter_upwards [hstructure, hprofile, hoffset] with n hs hp ho
    refine ⟨hs.1, hs.2.1, hs.2.2, ?_, ho⟩
    intro t i
    rw [hp t i]
    exact hδbound t i
  obtain ⟨W, _hW0, hW⟩ := gh_inverse_amplitude_eventually_bounded
    hm hT hr hrm hregular high hh q hq A B D b K hD hb hK hB hdata
  have hA : ∀ᶠ n in atTop, ∀ e, 0 ≤ integerToReal (A n) e :=
    Eventually.of_forall (fun n e => Nat.cast_nonneg _)
  have hy : ∀ᶠ n in atTop, y n ∈ unitDomain m T :=
    gh_amplitude_potential_mem hm hT hr hrm high q hq
  have hypos : ∀ᶠ n in atTop, ∀ t i, 0 < y n t i := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hqn
    have hz : 0 < ghAmplitudeRoot hm hT hr hrm (q n) := by
      have hs := (finite_gh_positive_root_spec hm hT hr hrm hqn).1
      change 1 < ghAmplitudeRoot hm hT hr hrm (q n) at hs
      linarith
    exact row_scalar_potential_pos (by omega : 0 < m) high hz
  have hβ := gh_amplitude_coordinate_power_limit hm hT hr hrm high hh q hq
  have hweighted := gh_amplitude_weighted_limit hm hT hr hrm high hh q hq A B hcell
  have hres : ∀ t i, Tendsto (fun n => (q n : ℝ) *
      amplitudeResidualGeneral (integerToReal (A n)) (y n)
        (evaluate (integerToReal (A n)) (y n)) t i) atTop
      (𝓝 (-(scalarRootSlope m T r/(m : ℝ))*δ t i)) := by
    intro t i
    convert gh_amplitude_residual_limit hm hT hr hrm high hh q hq A
      hstructure δ hprofilelim t i using 1
    ring_nf
  have hvalue := gh_amplitude_value_limit hm hT hr hrm high hh q hq A hstructure
  have hmarginNat : ∀ᶠ n in atTop, ∀ t i,
      naturalMargin (A n) t i = if high t i = true then q n+1 else q n := by
    filter_upwards [hstructure] with n hn
    exact hn.2.1
  have hmargin := gh_limit_tensor_unit_margins q hq A B high hmarginNat hcell
  have heval : ∀ᶠ n in atTop, evaluate (integerToReal (A n)) (y n) =
      relaxedMinimum m T (q n) r := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ)), hstructure]
      with n hqn hn
    exact gh_amplitude_evaluate_exact hm hT hr hrm hqn (A n) hn.1
      high hh hn.2.1 hn.2.2
  have henergy' : amplitudeEnergyGeneral B δ (scalarRootSlope m T r) ≤ (L : EReal) := by
    rwa [ig_profile_energy_eq_amplitude_energy (by omega : 0 < m) (by omega : 0 < T)] at henergy
  have hW' : ∀ᶠ n in atTop, ∀ x : Potential m T,
      x ∈ unitDomain m T → norm (integerToReal (A n)) = evaluate (integerToReal (A n)) x →
      ∀ t i, |inverseAmplitudePotential (q n) x (y n) t i| ≤ W := by
    filter_upwards [hW] with n hn
    intro x hx hmax
    exact hn x hx hmax.symm
  have hupper := singular_ig_true_norm_eventual_upper (by omega : 0 < m) hT q
    (fun n => integerToReal (A n)) y B δ (scalarRootSlope m T r) W L
    hq hA hy hypos hβ hweighted hres hvalue hmargin henergy' hW' ε hε
  filter_upwards [hupper, heval] with n hn he
  rwa [he] at hn

end DegreeSix.GeneralTensor
