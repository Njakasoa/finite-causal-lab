import DegreeSix.CentralAmplitudeLowerTests

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology
open DegreeSix.Coupling Filter

theorem relaxed_degree_target_identity (q : ℝ) (r : Fin 3) (i : Labels) :
    relaxedDegree q r i=(q-5)*target 0 r i := by
  unfold relaxedDegree target categoryTarget
  by_cases h : (category r i).val<2 <;> simp only [h,ite_true,ite_false] <;> norm_num <;> ring

theorem second_target_complement (r : Fin 3) (i : Labels) :
    target 1 r i=1-target 0 r i := by
  simp [target,categoryTarget]

theorem scaled_relaxed_degree_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (r : Fin 3) (i : Labels) :
    Tendsto (fun n => relaxedDegree (q n) r i/(q n : ℝ)) l (𝓝 (target 0 r i)) := by
  have hi := inverse_natural_sequence_limit q hq
  have he : (fun n => relaxedDegree (q n) r i/(q n : ℝ)) =ᶠ[l]
      (fun n => (1-5*(q n : ℝ)⁻¹)*target 0 r i) := by
    filter_upwards [hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hn
    rw [relaxed_degree_target_identity]
    have hq0 : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
    field_simp
  apply (tendsto_congr' he).mpr
  have hh : Tendsto (fun n => (1 : ℝ)-5*(q n : ℝ)⁻¹) l (𝓝 ((1 : ℝ)-5*0)) :=
    tendsto_const_nhds.sub (hi.const_mul 5)
  simpa only [mul_zero,sub_zero,one_mul] using hh.mul_const (target 0 r i)

theorem scaled_first_layer_margin_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (δ : Potential)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) (r : Fin 3) (i : Labels) :
    Tendsto (fun n => Coupling.margin (B n) 0 r i/(q n : ℝ)) l (𝓝 (target 0 r i)) := by
  have hz : Tendsto (fun n => (Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)*
      (q n : ℝ)⁻¹) l (𝓝 (0 : ℝ)) := by
    simpa only [mul_zero] using (hδ r i).mul (inverse_natural_sequence_limit q hq)
  have hd := scaled_relaxed_degree_limit q hq r i
  convert hz.add hd using 1
  · funext n
    ring
  · ring

theorem scaled_layer_margin_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (B : ι → Weights) (C : Weights)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) l (𝓝 (C a i j k)))
    (a : Fin 2) (r : Fin 3) (i : Labels) :
    Tendsto (fun n => Coupling.margin (B n) a r i/(q n : ℝ)) l (𝓝 (Coupling.margin C a r i)) := by
  fin_cases r
  · simpa [Coupling.margin,Finset.sum_div] using tendsto_finsetSum Finset.univ (fun j _ =>
      tendsto_finsetSum Finset.univ (fun k _ => hlim a i j k))
  · simpa [Coupling.margin,Finset.sum_div] using tendsto_finsetSum Finset.univ (fun j _ =>
      tendsto_finsetSum Finset.univ (fun k _ => hlim a j i k))
  · simpa [Coupling.margin,Finset.sum_div] using tendsto_finsetSum Finset.univ (fun j _ =>
      tendsto_finsetSum Finset.univ (fun k _ => hlim a j k i))

theorem scaled_second_layer_margin_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (δ : Potential)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) (r : Fin 3) (i : Labels) :
    Tendsto (fun n => Coupling.margin (B n) 1 r i/(q n : ℝ)) l (𝓝 (target 1 r i)) := by
  have he : (fun n => Coupling.margin (B n) 1 r i/(q n : ℝ)) =ᶠ[l]
      (fun n => 1+(highIndicator r i : ℝ)*(q n : ℝ)⁻¹-Coupling.margin (B n) 0 r i/(q n : ℝ)) := by
    filter_upwards [hm,hq.eventually (eventually_ge_atTop (1 : ℕ))] with n hmn hn
    have hq0 : (q n : ℝ) ≠ 0 := by exact_mod_cast (show q n ≠ 0 by omega)
    have heq : Coupling.margin (B n) 1 r i=(q n : ℝ)+highIndicator r i-Coupling.margin (B n) 0 r i := by
      linarith [hmn r i]
    rw [heq]
    field_simp
  apply (tendsto_congr' he).mpr
  rw [second_target_complement]
  simpa only [mul_zero,add_zero] using
    (tendsto_const_nhds.add ((inverse_natural_sequence_limit q hq).const_mul (highIndicator r i : ℝ))).sub
      (scaled_first_layer_margin_limit q hq B δ hδ r i)

/-- Feasibility of the limiting coupling is derived from the actual scaled
    layers, their nonnegative central support, balanced total margins and
    convergent first-layer errors. No positivity or invertibility is required. -/
theorem limiting_layer_coupling_feasible {ι : Type*} {l : Filter ι} [NeBot l]
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights) (δ : Potential)
    (hn : ∀ᶠ n in l, ∀ a i j k, 0 ≤ B n a i j k)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) l (𝓝 (C a i j k)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) : Feasible C := by
  refine ⟨?_,?_,?_⟩
  · intro a i j k
    apply ge_of_tendsto (hlim a i j k)
    filter_upwards [hn] with n hnn
    exact div_nonneg (hnn a i j k) (Nat.cast_nonneg _)
  · intro a i j k ha
    have he : (fun n => B n a i j k/(q n : ℝ)) =ᶠ[l] (fun _ => 0) := by
      filter_upwards [hs] with n hsn
      rw [hsn a i j k ha,zero_div]
    exact tendsto_nhds_unique (hlim a i j k) ((tendsto_congr' he).mpr tendsto_const_nhds)
  · intro a r i
    have hc := scaled_layer_margin_limit q B C hlim a r i
    fin_cases a
    · exact tendsto_nhds_unique hc (scaled_first_layer_margin_limit q hq B δ hδ r i)
    · exact tendsto_nhds_unique hc (scaled_second_layer_margin_limit q hq B δ hm hδ r i)

theorem merged_scaled_layer_limit {ι : Type*} {l : Filter ι}
    (q : ι → ℕ) (B : ι → Weights) (C : Weights)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) l (𝓝 (C a i j k))) (e : Cell) :
    Tendsto (fun n => mergedTensor (B n) e/(q n : ℝ)) l (𝓝 (mergedTensor C e)) := by
  simpa only [mergedTensor,Finset.sum_div] using
    tendsto_finsetSum Finset.univ (fun a _ => hlim a e.1 e.2.1 e.2.2)

/-- The cluster lower bound now has no assumed limiting feasibility and no
    assumed test values or domination. It uses actual cell limits of layers. -/
theorem feasible_layer_cluster_energy_bound {ι : Type*} {l : Filter ι} [NeBot l]
    (q : ι → ℕ) (hq : Tendsto q l atTop) (B : ι → Weights) (C : Weights) (δ : Potential)
    (hn : ∀ᶠ n in l, ∀ a i j k, 0 ≤ B n a i j k)
    (hs : ∀ᶠ n in l, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in l, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) l (𝓝 (C a i j k)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      l (𝓝 (δ r i))) {L : ℝ}
    (hgap : Tendsto (fun n => (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))) l (𝓝 L)) :
    Coupling.energy C δ≤((L/gamma : ℝ) : EReal) :=
  central_sequence_cluster_energy_bound q hq B C
    (limiting_layer_coupling_feasible q hq B C δ hn hs hm hlim hδ) δ hs hm
    (merged_scaled_layer_limit q B C hlim) hδ hgap

end DegreeSix.Tensor
