import DegreeSix.GeneralCausalCalendarData
import DegreeSix.GeneralTensorNorm

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralCausal
open scoped BigOperators Classical
variable {m T : ℕ} {L : Type*} [Fintype L]

def calendarCell (f : Calendar T L (Fin m)) (i : L) :
    DegreeSix.GeneralTensor.Cell m T := fun t => f t i

/-- Multiplicity of a full calendar cell. Labels with equal cells stay distinct. -/
def tensorNat (f : Calendar T L (Fin m)) :
    DegreeSix.GeneralTensor.IntegerTensor m T :=
  fun e => (Finset.univ.filter (fun i => calendarCell f i = e)).card

def tensor (f : Calendar T L (Fin m)) : DegreeSix.GeneralTensor.RealTensor m T :=
  DegreeSix.GeneralTensor.integerToReal (tensorNat f)

theorem tensor_mass (f : Calendar T L (Fin m)) :
    (∑ e, tensorNat f e) = Fintype.card L := by
  simp only [tensorNat, Finset.card_filter]
  rw [Finset.sum_comm]
  simp

theorem tensor_sum (f : Calendar T L (Fin m))
    (w : DegreeSix.GeneralTensor.Cell m T → ℝ) :
    (∑ e, tensor f e * w e) = ∑ i, w (calendarCell f i) := by
  simp only [tensor, DegreeSix.GeneralTensor.integerToReal, tensorNat,
    Finset.card_filter, Nat.cast_sum, Nat.cast_ite, Nat.cast_one,
    Nat.cast_zero, Finset.sum_mul]
  rw [Finset.sum_comm]
  simp

theorem tensor_real_mass (f : Calendar T L (Fin m)) :
    (∑ e, tensor f e) = (Fintype.card L : ℝ) := by
  simpa using tensor_sum f (fun _ => 1)

theorem tensor_nonnegative (f : Calendar T L (Fin m)) :
    ∀ e, 0 ≤ tensor f e := fun _e => Nat.cast_nonneg _

theorem calendar_evaluate (f : Calendar T L (Fin m))
    (p : DegreeSix.GeneralTensor.Potential m T) :
    DegreeSix.GeneralTensor.evaluate (tensor f) p =
      ∑ i, ∏ t, p t (f t i) :=
  tensor_sum f (fun e => ∏ t, p t (e t))

def cellProfile (e : DegreeSix.GeneralTensor.Cell m T) :
    DegreeSix.GeneralTensor.Potential m T :=
  fun t i => if i = e t then 1 else 0

theorem cell_profile_mem (hT : 0 < T) (e : DegreeSix.GeneralTensor.Cell m T) :
    cellProfile e ∈ DegreeSix.GeneralTensor.unitDomain m T := by
  constructor
  · intro t i
    unfold cellProfile
    split <;> norm_num
  · intro t
    simp [cellProfile, ite_pow, zero_pow (Nat.ne_of_gt hT)]

theorem evaluate_cell_profile (A : DegreeSix.GeneralTensor.RealTensor m T)
    (e : DegreeSix.GeneralTensor.Cell m T) :
    DegreeSix.GeneralTensor.evaluate A (cellProfile e) = A e := by
  have hp (d : DegreeSix.GeneralTensor.Cell m T) :
      (∏ t, cellProfile e t (d t)) = if d = e then 1 else 0 := by
    by_cases hd : d = e
    · subst d
      simp [cellProfile]
    · rw [ite_eq_right hd]
      have hne : ∃ t, d t ≠ e t := Function.ne_iff.mp hd
      obtain ⟨t, ht⟩ := hne
      exact Finset.prod_eq_zero (Finset.mem_univ t) (by simp [cellProfile, ht])
  simp [DegreeSix.GeneralTensor.evaluate, hp]

theorem cell_le_tensor_norm (hm : 0 < m) (hT : 0 < T)
    (A : DegreeSix.GeneralTensor.RealTensor m T)
    (e : DegreeSix.GeneralTensor.Cell m T) : A e ≤ DegreeSix.GeneralTensor.norm A := by
  simpa only [evaluate_cell_profile] using
    DegreeSix.GeneralTensor.evaluate_le_norm hm hT A (cell_profile_mem hT e)

theorem tensor_norm_positive_of_cell (hm : 0 < m) (hT : 0 < T)
    (A : DegreeSix.GeneralTensor.RealTensor m T)
    (e : DegreeSix.GeneralTensor.Cell m T) (he : 0 < A e) :
    0 < DegreeSix.GeneralTensor.norm A :=
  he.trans_le (cell_le_tensor_norm hm hT A e)

theorem calendar_tensor_occupied_cell_positive (f : Calendar T L (Fin m)) (i : L) :
    0 < tensor f (calendarCell f i) := by
  have hi : i ∈ Finset.univ.filter (fun j => calendarCell f j = calendarCell f i) := by
    simp
  change 0 < ((Finset.univ.filter (fun j => calendarCell f j = calendarCell f i)).card : ℝ)
  exact_mod_cast Finset.card_pos.mpr ⟨i, hi⟩

theorem calendar_tensor_norm_positive [Nonempty L] (hm : 0 < m) (hT : 0 < T)
    (f : Calendar T L (Fin m)) : 0 < DegreeSix.GeneralTensor.norm (tensor f) := by
  let i : L := Classical.choice inferInstance
  exact tensor_norm_positive_of_cell hm hT (tensor f) (calendarCell f i)
    (calendar_tensor_occupied_cell_positive f i)

end DegreeSix.GeneralCausal
