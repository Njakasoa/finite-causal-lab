import DegreeSix.MaximizerAmplitudes
import DegreeSix.UnitAmplitudeLimits
import DegreeSix.LayerLimitFeasibility

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter

theorem tensor_maximizer_sequence (A : ℕ → RealTensor) :
    ∃ p : ℕ → Potential, ∀ n, p n∈unitDomain ∧ evaluate (A n) (p n)=norm (A n) := by
  have h : ∀ n, ∃ p : Potential, p∈unitDomain ∧ evaluate (A n) p=norm (A n) := by
    intro n
    obtain ⟨p,hp,_,he⟩ := norm_maximizer (A n)
    exact ⟨p,hp,he.symm⟩
  exact Classical.axiomOfChoice h

theorem positive_parameter_limit_central_lower (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → RealTensor) (C : RealTensor)
    (hlim : ∀ e, Tendsto (fun n => A n e/(q n : ℝ)) atTop (𝓝 (C e)))
    (hpos : ∀ e, centralCell e → 0<C e) :
    ∃ κ : ℝ, 0<κ ∧ ∀ᶠ n in atTop, ∀ e, centralCell e → κ*(q n : ℝ)≤A n e := by
  let f : Cell → ℝ := fun e => if centralCell e then C e else 1
  have hf : ∀ e, 0<f e := by
    intro e
    dsimp [f]
    split
    · exact hpos e (by assumption)
    · norm_num
  obtain ⟨e0,_,hmin⟩ := Finset.exists_min_image (Finset.univ : Finset Cell) f Finset.univ_nonempty
  let κ := f e0/2
  have hκ : 0<κ := by dsimp [κ]; positivity [hf e0]
  refine ⟨κ,hκ,?_⟩
  have he : ∀ e, ∀ᶠ n in atTop, centralCell e → κ≤A n e/(q n : ℝ) := by
    intro e
    by_cases hc : centralCell e
    · have hκC : κ<C e := by
        have hm := hmin e (Finset.mem_univ e)
        simp only [f,hc,ite_true] at hm
        dsimp [κ]
        linarith [hf e0]
      filter_upwards [(tendsto_order.mp (hlim e)).1 κ hκC] with n hn
      exact fun _ => hn.le
    · exact Filter.Eventually.of_forall (fun _ h => (hc h).elim)
  filter_upwards [Filter.eventually_all.mpr he,hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn hqn
  intro e hc
  have hqp : 0<(q n : ℝ) := by exact_mod_cast (show 0<q n by omega)
  exact (le_div_iff₀ hqp).mp (hn e hc)

theorem convergent_first_layer_profiles_bounded (q : ℕ → ℕ) (B : ℕ → Weights) (δ : Potential)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i))) :
    ∃ R : ℝ, 0≤R ∧ ∀ᶠ n in atTop, ∀ r i,
      |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i|≤R := by
  let R : ℝ := ∑ r, ∑ i, (|δ r i|+1)
  have hR : 0≤R := Finset.sum_nonneg (fun r _ => Finset.sum_nonneg (fun i _ => by positivity))
  have hcoord (r : Fin 3) (i : Labels) : |δ r i|+1≤R := by
    calc
      _ ≤ ∑ j : Labels, (|δ r j|+1) :=
        Finset.single_le_sum (fun j _ => by positivity) (Finset.mem_univ i)
      _ ≤ R := by
        change (∑ j : Labels, (|δ r j|+1))≤∑ s : Fin 3, ∑ j : Labels, (|δ s j|+1)
        exact Finset.single_le_sum (f := fun s : Fin 3 => ∑ j : Labels, (|δ s j|+1))
          (fun s _ => Finset.sum_nonneg (fun j _ => add_nonneg (abs_nonneg _) (by norm_num)))
          (Finset.mem_univ r)
  have he : ∀ r i, ∀ᶠ n in atTop,
      |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i|≤R := by
    intro r i
    have hz : Tendsto (fun n => |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i-δ r i|)
        atTop (𝓝 (0 : ℝ)) := by
      simpa only [sub_self,abs_zero] using ((hδ r i).sub_const (δ r i)).abs
    filter_upwards [(tendsto_order.mp hz).2 1 (by norm_num)] with n hn
    have ht : |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i|≤
        |Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i-δ r i|+|δ r i| := by
      calc
        _ = |(Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i-δ r i)+δ r i| := by congr 1; ring
        _ ≤ _ := abs_add_le _ _
    linarith [hcoord r i]
  exact ⟨R,hR,Filter.eventually_all.mpr (fun r => Filter.eventually_all.mpr (he r))⟩

theorem bounded_potential_compact_subsequence (x : ℕ → Potential) {D : ℝ} (_hD : 0≤D)
    (hx : ∀ᶠ n in atTop, ∀ r i, (x n r i)^2≤D) :
    ∃ w : Potential, ∃ φ : ℕ → ℕ, StrictMono φ ∧
      ∀ r i, Tendsto (fun n => x (φ n) r i) atTop (𝓝 (w r i)) := by
  let S : Set Potential := Set.Icc (fun _ _ => -(D+1)) (fun _ _ => D+1)
  have hc : IsCompact S := isCompact_Icc
  have hs : ∀ᶠ n in atTop, x n∈S := by
    filter_upwards [hx] with n hn
    constructor <;> intro r i <;>
      nlinarith only [hn r i,sq_nonneg (x n r i-1),sq_nonneg (x n r i+1)]
  obtain ⟨w,_,φ,hφ,hlim⟩ := hc.tendsto_subseq' hs.frequently
  refine ⟨w,φ,hφ,?_⟩
  intro r i
  have he : Continuous (fun z : Potential => z r i) := by fun_prop
  exact he.continuousAt.tendsto.comp hlim

/-- Every sequence of actual maximizers has a compact subsequence of scaled
    amplitudes with centered limit. The positive cell floor and profile bound
    are derived from the displayed limits, rather than assumed separately. -/
theorem positive_maximizer_amplitude_subsequence (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : RealTensor) (δ : Potential) (p : ℕ → Potential)
    (hlim : ∀ e, Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) atTop (𝓝 (C e)))
    (hpos : ∀ e, centralCell e → 0<C e)
    (hn : ∀ᶠ n in atTop, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i)))
    (hp : ∀ᶠ n in atTop, p n∈unitDomain ∧ evaluate (mergedTensor (B n)) (p n)=norm (mergedTensor (B n))) :
    ∃ w : Potential, centered w ∧ ∃ φ : ℕ → ℕ, StrictMono φ ∧
      ∀ r i, Tendsto (fun n => scaledRelativeAmplitude (q (φ n))
        (normalizedReference (scalarParameter (q (φ n)))) (p (φ n)) r i) atTop (𝓝 (w r i)) := by
  obtain ⟨κ,hκ,hlo⟩ := positive_parameter_limit_central_lower q hq _ C hlim hpos
  obtain ⟨R,hR,hbd⟩ := convergent_first_layer_profiles_bounded q B δ hδ
  let x : ℕ → Potential := fun n => scaledRelativeAmplitude (q n) (normalizedReference (scalarParameter (q n))) (p n)
  have hbound : ∀ᶠ n in atTop, ∀ r i, (x n r i)^2≤1024*localizationConstant κ R := by
    filter_upwards [hn,hs,hm,hlo,hbd,hp,hq.eventually (eventually_ge_atTop (6 : ℕ))] with
      n hnn hsn hmn hln hbn hpn hqn
    exact central_maximizer_amplitude_square_bound (q n) hqn (B n) hnn hsn hmn hκ hR hln hbn hpn.1 hpn.2
  have hD : 0≤1024*localizationConstant κ R := by unfold localizationConstant; positivity
  obtain ⟨w,φ,hφ,hx⟩ := bounded_potential_compact_subsequence x hD hbound
  have hqφ : Tendsto (fun n => q (φ n)) atTop atTop := hq.comp hφ.tendsto_atTop
  have hy : ∀ᶠ n in atTop, normalizedReference (scalarParameter (q (φ n)))∈unitDomain := by
    filter_upwards [hqφ.eventually (eventually_ge_atTop (6 : ℕ))] with n hqn
    exact normalized_reference_mem (scalar_parameter_small_bounds _ hqn).1
  have hunit : ∀ᶠ n in atTop, amplitudeTest (q (φ n))
      (normalizedReference (scalarParameter (q (φ n)))) (x (φ n))∈unitDomain := by
    filter_upwards [hφ.tendsto_atTop.eventually hp,hqφ.eventually (eventually_ge_atTop (6 : ℕ))] with n hpn hqn
    rw [scaled_relative_amplitude_reconstruct _ (by omega) _ _
      (normalized_reference_positive (scalar_parameter_small_bounds _ hqn).1)]
    exact hpn.1
  have hc : centered w := unit_uniform_amplitude_limit_centered (fun n => q (φ n)) hqφ _ _ w hy hunit
    (fun r i => (reference_cube_limit r i).comp hqφ) hx
  exact ⟨w,hc,φ,hφ,hx⟩

end DegreeSix.Tensor
