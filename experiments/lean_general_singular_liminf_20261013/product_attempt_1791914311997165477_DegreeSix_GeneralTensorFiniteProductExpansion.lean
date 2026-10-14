import DegreeSix.GeneralTensorAmplitudeTestData

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

def amplitudeModePairOn {ι : Type*} (s : Finset ι) (v : ι → ℝ) : ℝ :=
  ((∑ t ∈ s, v t)^2 - ∑ t ∈ s, (v t)^2) / 2

def amplitudeProductRemainderOn {ι : Type*} (s : Finset ι) (v : ι → ℝ) : ℝ :=
  (∏ t ∈ s, (1 + v t)) - 1 - (∑ t ∈ s, v t) - amplitudeModePairOn s v

def amplitudeProductRemainder {T : ℕ} (v : Fin T → ℝ) : ℝ :=
  amplitudeProductRemainderOn Finset.univ v

theorem amplitude_pair_insert {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (a : ι) (v : ι → ℝ) (ha : a ∉ s) :
    amplitudeModePairOn (insert a s) v =
      amplitudeModePairOn s v + v a * ∑ t ∈ s, v t := by
  simp only [amplitudeModePairOn, Finset.sum_insert ha]
  ring

theorem amplitude_remainder_insert {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (a : ι) (v : ι → ℝ) (ha : a ∉ s) :
    amplitudeProductRemainderOn (insert a s) v =
      (1 + v a) * amplitudeProductRemainderOn s v +
        v a * amplitudeModePairOn s v := by
  simp only [amplitudeProductRemainderOn, Finset.prod_insert ha,
    Finset.sum_insert ha]
  rw [amplitude_pair_insert s a v ha]
  ring

theorem amplitude_product_second_order_exact {T : ℕ} (v : Fin T → ℝ) :
    (∏ t, (1 + v t)) = 1 + (∑ t, v t) +
      amplitudeModePair v + amplitudeProductRemainder v := by
  unfold amplitudeProductRemainder amplitudeProductRemainderOn
    amplitudeModePair amplitudeModePairOn
  ring

theorem amplitude_sum_abs_le {ι : Type*} (s : Finset ι) (v : ι → ℝ)
    (η : ℝ) (hη : 0 ≤ η) (hv : ∀ t ∈ s, |v t| ≤ η) :
    |∑ t ∈ s, v t| ≤ (s.card : ℝ)*η := by
  calc
    |∑ t ∈ s, v t| ≤ ∑ t ∈ s, |v t| := Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _t ∈ s, η := Finset.sum_le_sum (by
      intro t ht
      exact hv t ht)
    _ = (s.card : ℝ)*η := by simp

theorem amplitude_pair_abs_le {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (v : ι → ℝ) (η : ℝ) (hη : 0 ≤ η)
    (hv : ∀ t ∈ s, |v t| ≤ η) :
    |amplitudeModePairOn s v| ≤ (s.card : ℝ)^2*η^2 := by
  induction s using Finset.induction_on with
  | empty => simp [amplitudeModePairOn]
  | @insert a s ha ih =>
    have hva : |v a| ≤ η := hv a (Finset.mem_insert_self _ _)
    have hvs : ∀ t ∈ s, |v t| ≤ η := by
      intro t ht
      exact hv t (Finset.mem_insert_of_mem ht)
    have hp := ih hvs
    have hs := amplitude_sum_abs_le s v η hη hvs
    have hcross : |v a * ∑ t ∈ s, v t| ≤ (s.card : ℝ)*η^2 := by
      rw [abs_mul]
      calc
        |v a|*|∑ t ∈ s, v t| ≤ η*((s.card : ℝ)*η) :=
          mul_le_mul hva hs (abs_nonneg _) hη
        _ = _ := by ring
    rw [amplitude_pair_insert s a v ha]
    rw [Finset.card_insert_of_not_mem ha, Nat.cast_add, Nat.cast_one]
    calc
      _ ≤ |amplitudeModePairOn s v| + |v a * ∑ t ∈ s, v t| :=
        abs_add_le _ _
      _ ≤ (s.card : ℝ)^2*η^2 + (s.card : ℝ)*η^2 :=
        add_le_add hp hcross
      _ ≤ ((s.card : ℝ)+1)^2*η^2 := by
        have hcard : (0 : ℝ) ≤ (s.card : ℝ) := Nat.cast_nonneg _
        nlinarith [mul_nonneg (by linarith : 0 ≤ (s.card : ℝ)+1)
          (sq_nonneg η)]

end DegreeSix.GeneralTensor
