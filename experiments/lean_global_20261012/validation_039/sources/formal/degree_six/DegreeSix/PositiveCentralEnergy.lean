import DegreeSix.CentralFiniteEnergyLimit

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter

theorem positive_central_coefficient_floor (A : RealTensor)
    (hpos : ∀ e, centralCell e → 0<A e) :
    ∃ κ : ℝ, 0<κ ∧ ∀ e, centralCell e → κ≤A e := by
  let f : Cell → ℝ := fun e => if centralCell e then A e else 1
  have hf : ∀ e, 0<f e := by
    intro e
    dsimp [f]
    split
    · exact hpos e (by assumption)
    · norm_num
  obtain ⟨e0,_,hmin⟩ := Finset.exists_min_image (Finset.univ : Finset Cell) f Finset.univ_nonempty
  refine ⟨f e0,hf e0,?_⟩
  intro e he
  simpa only [f,he,ite_true] using hmin e (Finset.mem_univ e)

theorem centered_potential_graph_coercivity (p : Potential) (hp : centered p) :
    dot p p≤192*centralGraphEnergy p := by
  have hm : (∑ r : Fin 3, ∑ i : Labels, (1/16 : ℝ))=3 := by norm_num
  have hz : (∑ r, ∑ i, (1/16 : ℝ)*p r i)=0 := by
    have hzr (r : Fin 3) : (∑ i, (1/16 : ℝ)*p r i)=0 := by
      rw [← Finset.mul_sum,hp r,mul_zero]
    simp only [hzr,Finset.sum_const_zero]
  have hb := centered_vertex_graph_bound (fun _ _ => (1/16 : ℝ)) p
    (fun _ _ => by norm_num) hm hz
  calc
    dot p p = ∑ r, ∑ i, (p r i)^2 := by simp only [dot,pow_two]
    _ ≤ ∑ _r : Fin 3, ∑ _i : Labels, (4*centralGraphEnergy p) :=
      Finset.sum_le_sum (fun r _ => Finset.sum_le_sum (fun i _ => hb r i))
    _ = 192*centralGraphEnergy p := by
      simp only [Finset.sum_const,Finset.card_univ,Fintype.card_fin,nsmul_eq_mul]
      ring

theorem central_quadratic_graph_lower (C : Weights) (hn : ∀ a i j k, 0≤C a i j k)
    {κ : ℝ} (hl : ∀ e, centralCell e → κ≤mergedTensor C e) (p : Potential) :
    κ*centralGraphEnergy p≤quadratic C p := by
  have he : tensorGraphQuadratic (mergedTensor C) p=∑ e, mergedTensor C e*edgeEnergy p e := by
    unfold tensorGraphQuadratic edgeEnergy
    apply Finset.sum_congr rfl
    intro e _
    ring
  rw [← tensor_graph_quadratic_merged,he]
  unfold centralGraphEnergy
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro e _
  by_cases hc : centralCell e
  · simp only [hc,ite_true]
    exact mul_le_mul_of_nonneg_right (hl e hc) (edge_energy_nonnegative p e)
  · simp only [hc,ite_false,mul_zero]
    exact mul_nonneg (merged_nonnegative hn e) (edge_energy_nonnegative p e)

/-- A positive central coupling has a finite full variational energy for
    every real profile. The graph estimate and finite quadratic envelope
    prove finiteness; no inverse or assumed energy value is used. -/
theorem positive_central_energy_finite (C : Weights) (hn : ∀ a i j k, 0≤C a i j k)
    (hpos : ∀ e, centralCell e → 0<mergedTensor C e) (δ : Potential) :
    ∃ E : ℝ, Coupling.energy C δ=(E : EReal) := by
  obtain ⟨κ,hκ,hfloor⟩ := positive_central_coefficient_floor (mergedTensor C) hpos
  let c : ℝ := κ/192
  have hc : 0<c := by dsimp [c]; positivity
  let R : ℝ := ∑ r, ∑ i, (2*δ r i)^2/(4*c)
  have hR : EnergyBound C δ R := by
    intro p hp
    have hg := centered_potential_graph_coercivity p hp
    have hlow := central_quadratic_graph_lower C hn hfloor p
    have hm := mul_le_mul_of_nonneg_left hg (show 0≤κ/192 by positivity)
    have hcoer : c*dot p p≤quadratic C p := by dsimp [c]; linarith
    have hb : (∑ r, ∑ i, (2*δ r i*p r i-c*(p r i)^2))≤R :=
      Finset.sum_le_sum (fun r _ => Finset.sum_le_sum (fun i _ => quadratic_envelope (2*δ r i) (p r i) hc))
    have he : (∑ r, ∑ i, (2*δ r i*p r i-c*(p r i)^2))=2*dot δ p-c*dot p p := by
      simp only [Finset.sum_sub_distrib,mul_assoc,← Finset.mul_sum,dot,pow_two]
    rw [he] at hb
    unfold objective
    linarith
  have hu := (bound_iff_energy_le C δ R).mp hR
  have hnt : Coupling.energy C δ≠⊤ := ne_top_of_le_ne_top (EReal.coe_ne_top R) hu
  have hnb : Coupling.energy C δ≠⊥ := ne_bot_of_le_ne_bot (EReal.coe_ne_bot (0 : ℝ)) (energy_nonneg C δ)
  exact ⟨(Coupling.energy C δ).toReal,(EReal.coe_toReal hnt hnb).symm⟩

/-- Full equality of the actual norm-gap limit at every strictly positive
    central coupling. The finite energy and limiting feasibility are derived
    from the cell limits and positivity, rather than assumed. -/
theorem positive_central_norm_gap_limit (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (B : ℕ → Weights) (C : Weights) (δ : Potential)
    (hpos : ∀ e, centralCell e → 0<mergedTensor C e)
    (hn : ∀ᶠ n in atTop, ∀ a i j k, 0≤B n a i j k)
    (hs : ∀ᶠ n in atTop, ∀ a i j k, ¬allowed a i j k → B n a i j k=0)
    (hm : ∀ᶠ n in atTop, ∀ r i, Coupling.margin (B n) 0 r i+Coupling.margin (B n) 1 r i=
      (q n : ℝ)+highIndicator r i)
    (hlim : ∀ a i j k, Tendsto (fun n => B n a i j k/(q n : ℝ)) atTop (𝓝 (C a i j k)))
    (hδ : ∀ r i, Tendsto (fun n => Coupling.margin (B n) 0 r i-relaxedDegree (q n) r i)
      atTop (𝓝 (δ r i))) :
    ∃ E : ℝ, Coupling.energy C δ=(E : EReal) ∧
      Tendsto (fun n => (q n : ℝ)^3*(norm (mergedTensor (B n))-relaxedMinimum (q n))) atTop (𝓝 (gamma*E)) := by
  have hC := limiting_layer_coupling_feasible q hq B C δ hn hs hm hlim hδ
  obtain ⟨E,hE⟩ := positive_central_energy_finite C hC.1 hpos δ
  exact ⟨E,hE,positive_central_finite_energy_limit q hq B C δ E hE hpos hn hs hm hlim hδ⟩

end DegreeSix.Tensor
