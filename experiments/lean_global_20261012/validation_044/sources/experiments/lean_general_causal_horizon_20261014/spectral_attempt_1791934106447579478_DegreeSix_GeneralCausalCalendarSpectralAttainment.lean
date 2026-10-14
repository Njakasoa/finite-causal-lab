import DegreeSix.GeneralCausalCalendarSpectralBound
import DegreeSix.GeneralTensorPositiveStationarity
import DegreeSix.GeneralTensorRelaxedDomain
import DegreeSix.CausalIncidenceCompletion
import Mathlib.Analysis.Calculus.Deriv.Slope

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Topology Classical
open DegreeSix.GeneralTensor Filter
variable {m T : ℕ} {L S : Type*} [Fintype L]

theorem unit_mode_positive_coordinate (hT : 0 < T)
    (p : Potential m T) (hp : p ∈ unitDomain m T) (t : Fin T) :
    ∃ i, 0 < p t i := by
  by_contra h
  push Not at h
  have hz (i : Fin m) : p t i = 0 := le_antisymm (h i) (hp.1 t i)
  have hh := hp.2 t
  simp only [hz, zero_pow (Nat.ne_of_gt hT), Finset.sum_const_zero] at hh
  norm_num at hh

theorem other_mode_product_nonnegative (p : Potential m T)
    (hp : p ∈ unitDomain m T) (t : Fin T) (e : Cell m T) :
    0 ≤ otherModeProduct p t e :=
  Finset.prod_nonneg (fun s _ => hp.1 s (e s))

theorem mode_slope_positive (hT : 0 < T) (A : RealTensor m T)
    (hA : ∀ e, 0 < A e) (p : Potential m T)
    (hp : p ∈ unitDomain m T) (t : Fin T) (i : Fin m) :
    0 < modeSlope A p t i := by
  choose j hj using (fun s => unit_mode_positive_coordinate hT p hp s)
  let e : Cell m T := Function.update j t i
  have he : e t = i := by simp [e]
  have hother : 0 < otherModeProduct p t e := by
    apply Finset.prod_pos
    intro s hs
    have hst : s ≠ t := Finset.ne_of_mem_erase hs
    simpa [e, hst] using hj s
  have hterm : 0 < (if e t = i then A e * otherModeProduct p t e else 0) := by
    rw [ite_eq_left he]
    exact mul_pos (hA e) hother
  apply hterm.trans_le
  unfold modeSlope
  exact Finset.single_le_sum (f := fun d => if d t = i then A d * otherModeProduct p t d else 0)
    (fun d _ => by
    split
    · exact mul_nonneg (hA d).le (other_mode_product_nonnegative p hp t d)
    · rfl) (Finset.mem_univ e)

/-- A zero coordinate of a maximizer has nonpositive outward derivative.
The hypothesis `2 ≤ T` makes the normalization derivative vanish there. -/
theorem maximizer_zero_coordinate_slope_nonpos (hm : 0 < m) (hT : 2 ≤ T)
    (A : RealTensor m T) (p : Potential m T) (hp : p ∈ unitDomain m T)
    (he : evaluate A p = DegreeSix.GeneralTensor.norm A) (t : Fin T) (i : Fin m) (hz : p t i = 0) :
    modeSlope A p t i ≤ 0 := by
  have hTpos : 0 < T := by omega
  have hTsub : T - 1 ≠ 0 := by omega
  let Q : ℝ → ℝ := fun δ =>
    (evaluate A p + δ * modeSlope A p t i) / variationRoot p t i δ
  have hroot0 : variationRoot p t i 0 = 1 := by simp [variationRoot, variationMass]
  have hQ0 : Q 0 = DegreeSix.GeneralTensor.norm A := by simp [Q, hroot0, he]
  have hmax (δ : ℝ) (hδ : 0 < δ) : Q δ ≤ Q 0 := by
    have hδpos : 0 < p t i + δ := by simpa [hz] using hδ
    have hmem := normalized_variation_mem hTpos p hp t i hδpos
    have hle := evaluate_le_norm hm hTpos A hmem
    have hid : Q δ = evaluate A (normalizedVariation p t i δ) := by
      rw [evaluate_normalized_variation, evaluate_additive_variation]
    rw [hid, hQ0]
    exact hle
  have hNum : HasDerivAt (fun δ : ℝ =>
      evaluate A p + δ * modeSlope A p t i) (modeSlope A p t i) 0 := by
    simpa only [id_eq, one_mul] using
      (((hasDerivAt_id (0 : ℝ)).mul_const (modeSlope A p t i)).const_add (evaluate A p))
  have hRoot : HasDerivAt (variationRoot p t i) 0 0 := by
    simpa [hz, zero_pow hTsub] using variation_root_hasDerivAt_zero hTpos p t i
  have hQ : HasDerivAt Q (modeSlope A p t i) 0 := by
    have hd := hNum.fun_div hRoot (by rw [hroot0]; norm_num)
    simpa [Q, hroot0] using hd
  apply le_of_tendsto hQ.tendsto_slope_zero_right
  filter_upwards [eventually_mem_nhdsWithin] with δ hδ
  have hδpos : 0 < δ := hδ
  simpa only [zero_add, smul_eq_mul] using
    mul_nonpos_of_nonneg_of_nonpos (inv_nonneg.mpr hδpos.le)
      (sub_nonpos.mpr (hmax δ hδpos))

/-- Strict positivity of the tensor forces every coordinate of every
actual maximizer to be positive for horizons at least two. -/
theorem positive_tensor_maximizer_positive (hm : 0 < m) (hT : 2 ≤ T)
    (A : RealTensor m T) (hA : ∀ e, 0 < A e) (p : Potential m T)
    (hp : p ∈ unitDomain m T) (he : evaluate A p = DegreeSix.GeneralTensor.norm A) :
    ∀ t i, 0 < p t i := by
  intro t i
  by_contra h
  have hz : p t i = 0 := le_antisymm (le_of_not_gt h) (hp.1 t i)
  have hs := maximizer_zero_coordinate_slope_nonpos hm hT A p hp he t i hz
  have hpos := mode_slope_positive (by omega : 0 < T) A hA p hp t i
  linarith

theorem positive_tensor_spectral_certificate (hm : 0 < m) (hT : 2 ≤ T)
    (A : RealTensor m T) (hA : ∀ e, 0 < A e) :
    ∃ p, p ∈ unitDomain m T ∧ (∀ t i, 0 < p t i) ∧
      evaluate A p = DegreeSix.GeneralTensor.norm A ∧
      ∀ t i, margin (weightedTensor A p) t i = DegreeSix.GeneralTensor.norm A * (p t i) ^ T := by
  have hTpos : 0 < T := by omega
  obtain ⟨p, hp, _, he⟩ := norm_maximizer hm hTpos A
  have hpos := positive_tensor_maximizer_positive hm hT A hA p hp he.symm
  exact ⟨p, hp, hpos, he.symm,
    positive_maximizer_weighted_margins hm hTpos A (fun e => (hA e).le) p hp hpos he.symm⟩

/-- Complete every subprobability inside its occupied calendar block. -/
def completedCalendarEmissions [Nonempty L] (f : Calendar T L S)
    (w : Fin T → S → L → ℝ) (hw : ∀ t s i, 0 ≤ w t s i)
    (hs : ∀ t s, (∑ i, w t s i) ≤ 1) : CalendarEmissions T L S :=
  fun t s => DegreeSix.Causal.fillProbability (w t s) (hw t s) (hs t s)
    (DegreeSix.Causal.blockRepresentative (f t) s)

theorem completed_calendar_dominates [Nonempty L] (f : Calendar T L S)
    (w : Fin T → S → L → ℝ) (hw : ∀ t s i, 0 ≤ w t s i)
    (hs : ∀ t s, (∑ i, w t s i) ≤ 1) (t : Fin T) (s : S) (i : L) :
    w t s i ≤ completedCalendarEmissions f w hw hs t s i :=
  DegreeSix.Causal.fill_probability_dominates _ _ _ _ _

theorem completed_calendar_supported [Nonempty L] (f : Calendar T L S)
    (w : Fin T → S → L → ℝ) (hw : ∀ t s i, 0 ≤ w t s i)
    (hs : ∀ t s, (∑ i, w t s i) ≤ 1)
    (hz : ∀ t s i, f t i ≠ s → w t s i = 0) :
    CalendarSupported f (completedCalendarEmissions f w hw hs) := by
  intro t s h i hi
  apply DegreeSix.Causal.fill_probability_zero _ _ _ _ _ (hz t s i hi)
  intro he
  apply hi
  rw [he]
  exact DegreeSix.Causal.block_representative_mem (f t) s h

def calendarProfileProduct (f : Calendar T L (Fin m)) (p : Potential m T)
    (i : L) : ℝ := ∏ t, p t (f t i)

theorem calendar_weighted_margin (f : Calendar T L (Fin m)) (p : Potential m T)
    (t : Fin T) (s : Fin m) :
    margin (weightedTensor (tensor f) p) t s =
      ∑ i, if f t i = s then calendarProfileProduct f p i else 0 := by
  have hh := tensor_sum f (fun e => if e t = s then ∏ r, p r (e r) else 0)
  have hl : margin (weightedTensor (tensor f) p) t s =
      ∑ e, tensor f e * (if e t = s then ∏ r, p r (e r) else 0) := by
    unfold margin weightedTensor
    apply Finset.sum_congr rfl
    intro e _
    by_cases h : e t = s <;> simp only [h, ite_true, ite_false, mul_zero]
  rw [hl, hh]
  rfl

theorem calendar_weighted_margin_le (f : Calendar T L (Fin m)) (B : RealTensor m T)
    (hB : ∀ e, tensor f e ≤ B e) (p : Potential m T)
    (hp : p ∈ unitDomain m T) (t : Fin T) (s : Fin m) :
    margin (weightedTensor (tensor f) p) t s ≤ margin (weightedTensor B p) t s := by
  unfold margin weightedTensor
  apply Finset.sum_le_sum
  intro e _
  by_cases h : e t = s
  · simp only [h, ite_true]
    exact mul_le_mul_of_nonneg_right (hB e) (Finset.prod_nonneg (fun r _ => hp.1 r (e r)))
  · simp only [h, ite_false, le_refl]

def spectralProposal (f : Calendar T L (Fin m)) (p : Potential m T) (v : ℝ)
    (t : Fin T) (s : Fin m) (i : L) : ℝ :=
  if f t i = s then calendarProfileProduct f p i / (v * (p t s) ^ T) else 0

theorem spectral_proposal_nonnegative (f : Calendar T L (Fin m)) (p : Potential m T)
    (hp : ∀ t i, 0 < p t i) (v : ℝ) (hv : 0 < v) :
    ∀ t s i, 0 ≤ spectralProposal f p v t s i := by
  intro t s i
  unfold spectralProposal
  split
  · exact div_nonneg (Finset.prod_nonneg (fun r _ => (hp r (f r i)).le))
      (mul_pos hv (pow_pos (hp t s) T)).le
  · rfl

theorem spectral_proposal_row_sum (f : Calendar T L (Fin m)) (p : Potential m T)
    (v : ℝ) (t : Fin T) (s : Fin m) :
    (∑ i, spectralProposal f p v t s i) =
      margin (weightedTensor (tensor f) p) t s / (v * (p t s) ^ T) := by
  rw [calendar_weighted_margin, Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : f t i = s <;> simp only [spectralProposal, h, ite_true, ite_false, zero_div]

theorem spectral_proposal_product (f : Calendar T L (Fin m)) (p : Potential m T)
    (hp : ∀ t i, 0 < p t i) (v : ℝ) (hv : 0 < v) (i : L) :
    (∏ t, spectralProposal f p v t (f t i) i) = 1 / v ^ T := by
  simp only [spectralProposal, ite_true]
  rw [Finset.prod_div_distrib, Finset.prod_mul_distrib]
  simp only [Finset.prod_const, Finset.card_univ, Fintype.card_fin, Finset.prod_pow]
  unfold calendarProfileProduct
  have hpne : (∏ t, p t (f t i)) ≠ 0 :=
    ne_of_gt (Finset.prod_pos (fun t _ => hp t (f t i)))
  field_simp [ne_of_gt hv, hpne]

/-- A positive majorant yields actual supported emissions on exactly the
original labels and states; no artificial cells are added to the calendar. -/
theorem positive_majorant_calendar [Nonempty L] (hm : 0 < m) (hT : 2 ≤ T)
    (f : Calendar T L (Fin m)) (B : RealTensor m T)
    (hB : ∀ e, 0 < B e) (hAB : ∀ e, tensor f e ≤ B e) :
    ∃ b : CalendarEmissions T L (Fin m), CalendarSupported f b ∧
      ∀ i, 1 / (DegreeSix.GeneralTensor.norm B) ^ T ≤ calendarSuccess f b i := by
  obtain ⟨p, hp, hpos, _, hmarg⟩ := positive_tensor_spectral_certificate hm hT B hB
  have hv := tensor_norm_positive_of_cell hm (by omega : 0 < T)
    B (fun _ => ⟨0, hm⟩) (hB _)
  let w := spectralProposal f p (DegreeSix.GeneralTensor.norm B)
  have hw : ∀ t s i, 0 ≤ w t s i := spectral_proposal_nonnegative f p hpos _ hv
  have hs (t : Fin T) (s : Fin m) : (∑ i, w t s i) ≤ 1 := by
    rw [spectral_proposal_row_sum]
    apply (div_le_one (mul_pos hv (pow_pos (hpos t s) T))).mpr
    exact (calendar_weighted_margin_le f B hAB p hp t s).trans_eq (hmarg t s)
  let b := completedCalendarEmissions f w hw hs
  have hb : CalendarSupported f b := completed_calendar_supported f w hw hs (by
    intro t s i hi
    simp only [w, spectralProposal, hi, ite_false])
  refine ⟨b, hb, ?_⟩
  intro i
  rw [← spectral_proposal_product f p hpos (DegreeSix.GeneralTensor.norm B) hv i]
  exact Finset.prod_le_prod (fun t _ => hw t (f t i) i)
    (fun t _ => completed_calendar_dominates f w hw hs t (f t i) i)

end DegreeSix.GeneralCausal
