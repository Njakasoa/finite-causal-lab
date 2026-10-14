import DegreeSix.CausalIncidenceCompletion
import DegreeSix.TensorPositiveStationarity

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
open DegreeSix.Coupling
variable {L : Type*} [Fintype L]

def calendarProfileProduct (f : Calendar L D6State) (p : Potential) (i : L) : ℝ :=
  p 0 (f 0 i)*p 1 (f 1 i)*p 2 (f 2 i)

omit [Fintype L] in
theorem calendar_cell_coordinate (f : Calendar L D6State) (i : L) (r : Fin 3) :
    Tensor.coordinate (calendarCell f i) r=f r i := by fin_cases r <;> rfl

theorem calendar_weighted_margin (f : Calendar L D6State) (p : Potential)
    (r : Fin 3) (s : D6State) :
    Tensor.margin (Tensor.weightedTensor (Tensor.castTensor (calendarTensor f)) p) r s=
      ∑ i, if f r i=s then calendarProfileProduct f p i else 0 := by
  have hh := calendar_tensor_sum f (fun e => if Tensor.coordinate e r=s then
    p 0 e.1*p 1 e.2.1*p 2 e.2.2 else 0)
  have hl : Tensor.margin (Tensor.weightedTensor (Tensor.castTensor (calendarTensor f)) p) r s=
      ∑ e, (calendarTensor f e : ℝ)*(if Tensor.coordinate e r=s then
        p 0 e.1*p 1 e.2.1*p 2 e.2.2 else 0) := by
    unfold Tensor.margin Tensor.weightedTensor Tensor.castTensor
    apply Finset.sum_congr rfl
    intro e _
    by_cases h : Tensor.coordinate e r=s <;> simp only [h,ite_true,ite_false,mul_zero]
  rw [hl,hh]
  apply Finset.sum_congr rfl
  intro i _
  rw [calendar_cell_coordinate]
  rfl

theorem calendar_weighted_margin_le (f : Calendar L D6State) (B : Tensor.RealTensor)
    (hB : ∀ e, Tensor.castTensor (calendarTensor f) e ≤ B e)
    (p : Potential) (hp : p∈Tensor.unitDomain) (r : Fin 3) (s : D6State) :
    Tensor.margin (Tensor.weightedTensor (Tensor.castTensor (calendarTensor f)) p) r s ≤
      Tensor.margin (Tensor.weightedTensor B p) r s := by
  unfold Tensor.margin Tensor.weightedTensor
  apply Finset.sum_le_sum
  intro e _
  by_cases h : Tensor.coordinate e r=s
  · simp only [h,ite_true]
    exact mul_le_mul_of_nonneg_right (hB e)
      (mul_nonneg (mul_nonneg (hp.1 0 _) (hp.1 1 _)) (hp.1 2 _))
  · simp only [h,ite_false,le_refl]

def spectralProposal (f : Calendar L D6State) (p : Potential) (v : ℝ)
    (r : Fin 3) (s : D6State) (i : L) : ℝ :=
  if f r i=s then calendarProfileProduct f p i/(v*(p r s)^3) else 0

omit [Fintype L] in
theorem spectral_proposal_nonnegative (f : Calendar L D6State) (p : Potential)
    (hp : ∀ r i, 0 < p r i) (v : ℝ) (hv : 0 < v) :
    ∀ r s i, 0 ≤ spectralProposal f p v r s i := by
  intro r s i
  unfold spectralProposal
  split
  · apply div_nonneg
    · exact (mul_pos (mul_pos (hp 0 _) (hp 1 _)) (hp 2 _)).le
    · exact (mul_pos hv (pow_pos (hp r s) 3)).le
  · rfl

theorem spectral_proposal_row_sum (f : Calendar L D6State) (p : Potential) (v : ℝ)
    (r : Fin 3) (s : D6State) :
    (∑ i, spectralProposal f p v r s i)=
      Tensor.margin (Tensor.weightedTensor (Tensor.castTensor (calendarTensor f)) p) r s/
        (v*(p r s)^3) := by
  rw [calendar_weighted_margin,Finset.sum_div]
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : f r i=s <;> simp only [spectralProposal,h,ite_true,ite_false,zero_div]

omit [Fintype L] in
theorem spectral_proposal_product (f : Calendar L D6State) (p : Potential)
    (hp : ∀ r i, 0 < p r i) (v : ℝ) (hv : 0 < v) (i : L) :
    spectralProposal f p v 0 (f 0 i) i*
      (spectralProposal f p v 1 (f 1 i) i*spectralProposal f p v 2 (f 2 i) i)=1/v^3 := by
  simp only [spectralProposal,ite_true,calendarProfileProduct]
  field_simp [ne_of_gt hv,ne_of_gt (hp 0 (f 0 i)),ne_of_gt (hp 1 (f 1 i)),
    ne_of_gt (hp 2 (f 2 i))]

/-- A strictly positive majorizing tensor supplies an actual normalized
    calendar on the original labels and states. Artificial cells are never
    added to the machine's label space. -/
theorem positive_majorant_calendar [Nonempty L] (f : Calendar L D6State)
    (B : Tensor.RealTensor) (hB : ∀ e, 0 < B e)
    (hAB : ∀ e, Tensor.castTensor (calendarTensor f) e ≤ B e) :
    ∃ b : CalendarEmissions L D6State, CalendarSupported f b ∧
      ∀ i, 1/(Tensor.norm B)^3 ≤ b 0 (f 0 i) i*(b 1 (f 1 i) i*b 2 (f 2 i) i) := by
  obtain ⟨p,hp,hpos,_,hm⟩ := Tensor.positive_tensor_spectral_certificate B hB
  have hv := Tensor.norm_positive_of_cell B (0,0,0) (hB _)
  let w := spectralProposal f p (Tensor.norm B)
  have hw : ∀ r s i, 0 ≤ w r s i := spectral_proposal_nonnegative f p hpos _ hv
  have hs (r : Fin 3) (s : D6State) : (∑ i, w r s i) ≤ 1 := by
    rw [spectral_proposal_row_sum]
    apply (div_le_one (mul_pos hv (pow_pos (hpos r s) 3))).mpr
    exact (calendar_weighted_margin_le f B hAB p hp r s).trans_eq (hm r s)
  let b := completedCalendarEmissions f w hw hs
  have hb : CalendarSupported f b := completed_calendar_supported f w hw hs (by
    intro r s i hi; simp only [w,spectralProposal,hi,ite_false])
  refine ⟨b,hb,?_⟩
  intro i
  rw [← spectral_proposal_product f p hpos (Tensor.norm B) hv i]
  exact mul_le_mul (completed_calendar_dominates f w hw hs 0 (f 0 i) i)
    (mul_le_mul (completed_calendar_dominates f w hw hs 1 (f 1 i) i)
      (completed_calendar_dominates f w hw hs 2 (f 2 i) i) (hw 2 _ _) ((b 1 _).nonnegative i))
    (mul_nonneg (hw 1 _ _) (hw 2 _ _)) ((b 0 _).nonnegative i)

end DegreeSix.Causal
