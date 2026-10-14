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

theorem amplitude_mode_pair_scale {T : ℕ} (v : Fin T → ℝ) (c : ℝ) :
    amplitudeModePair (fun t => c*v t) = c^2*amplitudeModePair v := by
  unfold amplitudeModePair
  simp only [← Finset.mul_sum, mul_pow]
  ring

theorem amplitude_sum_abs_le {ι : Type*} (s : Finset ι) (v : ι → ℝ)
    (η : ℝ) (hv : ∀ t ∈ s, |v t| ≤ η) :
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
    have hs := amplitude_sum_abs_le s v η hvs
    have hcross : |v a * ∑ t ∈ s, v t| ≤ (s.card : ℝ)*η^2 := by
      rw [abs_mul]
      calc
        |v a| * |∑ t ∈ s, v t| ≤ η*((s.card : ℝ)*η) :=
          mul_le_mul hva hs (abs_nonneg _) hη
        _ = _ := by ring
    rw [amplitude_pair_insert s a v ha]
    rw [Finset.card_insert_of_notMem ha, Nat.cast_add, Nat.cast_one]
    calc
      _ ≤ |amplitudeModePairOn s v| + |v a * ∑ t ∈ s, v t| :=
        abs_add_le _ _
      _ ≤ (s.card : ℝ)^2*η^2 + (s.card : ℝ)*η^2 :=
        add_le_add hp hcross
      _ ≤ ((s.card : ℝ)+1)^2*η^2 := by
        have hcard : (0 : ℝ) ≤ (s.card : ℝ) := Nat.cast_nonneg _
        nlinarith [mul_nonneg (by linarith : 0 ≤ (s.card : ℝ)+1)
          (sq_nonneg η)]

/-- A coarse cubic tail bound valid for every finite mode set. -/
theorem amplitude_remainder_abs_le {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (v : ι → ℝ) (η : ℝ)
    (hη : 0 ≤ η) (hη1 : η ≤ 1)
    (hv : ∀ t ∈ s, |v t| ≤ η) :
    |amplitudeProductRemainderOn s v| ≤
      ((s.card : ℝ)+1)^2*(4 : ℝ)^s.card*η^3 := by
  induction s using Finset.induction_on with
  | empty =>
    simp [amplitudeProductRemainderOn, amplitudeModePairOn]
    positivity
  | @insert a s ha ih =>
    have hva : |v a| ≤ η := hv a (Finset.mem_insert_self _ _)
    have hvs : ∀ t ∈ s, |v t| ≤ η := by
      intro t ht
      exact hv t (Finset.mem_insert_of_mem ht)
    have hrem := ih hvs
    have hpair := amplitude_pair_abs_le s v η hη hvs
    have hfactor : |1 + v a| ≤ 2 := by
      calc
        |1 + v a| ≤ |(1 : ℝ)| + |v a| := abs_add_le _ _
        _ ≤ 2 := by norm_num; linarith
    have hfirst : |(1 + v a)*amplitudeProductRemainderOn s v| ≤
        2*((s.card : ℝ)+1)^2*(4 : ℝ)^s.card*η^3 := by
      rw [abs_mul]
      calc
        _ ≤ 2*|amplitudeProductRemainderOn s v| :=
          mul_le_mul_of_nonneg_right hfactor (abs_nonneg _)
        _ ≤ 2*(((s.card : ℝ)+1)^2*(4 : ℝ)^s.card*η^3) :=
          mul_le_mul_of_nonneg_left hrem (by norm_num)
        _ = _ := by ring
    have hsecond : |v a * amplitudeModePairOn s v| ≤
        (s.card : ℝ)^2*η^3 := by
      rw [abs_mul]
      calc
        _ ≤ η*((s.card : ℝ)^2*η^2) :=
          mul_le_mul hva hpair (abs_nonneg _) hη
        _ = _ := by ring
    have hcoeff : 2*((s.card : ℝ)+1)^2*(4 : ℝ)^s.card +
        (s.card : ℝ)^2 ≤
        ((s.card : ℝ)+2)^2*(4 : ℝ)^(s.card+1) := by
      let N : ℝ := s.card
      let P : ℝ := (4 : ℝ)^s.card
      have hN : 0 ≤ N := Nat.cast_nonneg _
      have hP : 1 ≤ P := one_le_pow₀ (by norm_num)
      have hN2 : N^2 ≤ N^2*P := by
        nlinarith [mul_nonneg (sub_nonneg.mpr hP) (sq_nonneg N)]
      have hpoly : 2*(N+1)^2+N^2 ≤ 4*(N+2)^2 := by
        nlinarith [sq_nonneg N]
      have hscaled := mul_le_mul_of_nonneg_right hpoly (by positivity : 0 ≤ P)
      dsimp [N, P] at *
      calc
        _ ≤ (2*((s.card : ℝ)+1)^2 + (s.card : ℝ)^2)*
            (4 : ℝ)^s.card := by nlinarith [hN2]
        _ ≤ 4*((s.card : ℝ)+2)^2*(4 : ℝ)^s.card := by
          nlinarith only [hscaled]
        _ = _ := by rw [pow_succ]; ring
    rw [amplitude_remainder_insert s a v ha]
    rw [Finset.card_insert_of_notMem ha, Nat.cast_add, Nat.cast_one]
    calc
      _ ≤ |(1 + v a)*amplitudeProductRemainderOn s v| +
          |v a*amplitudeModePairOn s v| := abs_add_le _ _
      _ ≤ 2*((s.card : ℝ)+1)^2*(4 : ℝ)^s.card*η^3 +
          (s.card : ℝ)^2*η^3 := add_le_add hfirst hsecond
      _ = (2*((s.card : ℝ)+1)^2*(4 : ℝ)^s.card +
          (s.card : ℝ)^2)*η^3 := by ring
      _ ≤ ((s.card : ℝ)+2)^2*(4 : ℝ)^(s.card+1)*η^3 :=
        mul_le_mul_of_nonneg_right hcoeff (by positivity)
      _ = ((s.card : ℝ)+1+1)^2*(4 : ℝ)^(s.card+1)*η^3 := by ring

/-- Exact second-order expansion and a fixed-format cubic remainder. -/
theorem amplitude_product_cubic_bound {T : ℕ} (v : Fin T → ℝ)
    (η : ℝ) (hη : 0 ≤ η) (hη1 : η ≤ 1)
    (hv : ∀ t, |v t| ≤ η) :
    |amplitudeProductRemainder v| ≤
      ((T : ℝ)+1)^2*(4 : ℝ)^T*η^3 := by
  simpa only [amplitudeProductRemainder, Finset.card_univ,
    Fintype.card_fin] using
      amplitude_remainder_abs_le Finset.univ v η hη hη1
        (by intro t _; exact hv t)

end DegreeSix.GeneralTensor
