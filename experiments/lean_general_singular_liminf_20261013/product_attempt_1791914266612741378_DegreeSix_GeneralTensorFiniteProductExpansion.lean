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

end DegreeSix.GeneralTensor
