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

end DegreeSix.GeneralCausal
