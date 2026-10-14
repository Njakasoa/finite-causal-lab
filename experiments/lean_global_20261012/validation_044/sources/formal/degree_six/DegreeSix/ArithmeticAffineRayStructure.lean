import DegreeSix.ArithmeticAffineRigidity
import DegreeSix.NearIndividualBalance

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open Filter DegreeSix.Coupling

theorem margin_affine_tensor (a : ℝ) (B C : RealTensor) (r : Fin 3) (i : Labels) :
    margin (fun e => a * B e + C e) r i = a * margin B r i + margin C r i := by
  unfold margin
  calc
    _ = ∑ e, (a * (if coordinate e r = i then B e else 0) +
        (if coordinate e r = i then C e else 0)) := by
      apply Finset.sum_congr rfl
      intro e _
      split_ifs <;> ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum]

/-- A genuinely near-optimal integer affine ray has one fixed orientation
    in the original coordinates. Neither balanced margins nor central support
    is assumed: both are derived from the true norm proximity. -/
theorem near_affine_ray_fixed_structure (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor) (hA : ∀ n, A n ∈ integerDomain (q n))
    (B C : RealTensor)
    (hform : ∀ n e, castTensor (A n) e = (q n : ℝ) * B e + C e)
    (K : ℝ) (hK : 0 ≤ K)
    (hnear : ∀ᶠ n in atTop,
      norm (castTensor (A n)) - relaxedMinimum (q n) ≤ K / (q n : ℝ)^3) :
    ∃ σ : HighTypes,
      (∀ r i, σ r i ≤ 1) ∧ (∀ r, (∑ i, σ r i) = 10) ∧
      (∀ r i, margin B r i = 1) ∧
      (∀ r i, margin C r i = (σ r i : ℝ)) ∧
      (∀ n r i, naturalMargin (A n) r i = q n + σ r i) ∧
      (∀ e, 0 ≤ B e) ∧
      (∀ e, ¬centralTypesCell σ e → B e = 0 ∧ C e = 0) := by
  classical
  obtain ⟨Q, hQ, hstructure⟩ := near_integer_balanced_central_groups K hK
  have hlarge : ∀ᶠ n in atTop, Q ≤ q n := hq.eventually (eventually_ge_atTop Q)
  have hmargin (n : ℕ) (r : Fin 3) (i : Labels) :
      margin (castTensor (A n)) r i =
        (q n : ℝ) * margin B r i + margin C r i := by
    rw [show castTensor (A n) = (fun e => (q n : ℝ) * B e + C e) from funext (hform n)]
    exact margin_affine_tensor _ _ _ _ _
  have hwindow (r : Fin 3) (i : Labels) : ∀ᶠ n in atTop,
      margin B r i * (q n : ℝ) + margin C r i = (q n : ℝ) ∨
        margin B r i * (q n : ℝ) + margin C r i = (q n : ℝ) + 1 := by
    filter_upwards [hnear, hlarge] with n hn hqn
    obtain ⟨τ, hτ, _, _, hm, _⟩ := hstructure (q n) hqn (A n) (hA n) hn
    have he := hmargin n r i
    rw [cast_tensor_margin, hm] at he
    have ht : τ r i = 0 ∨ τ r i = 1 := by have := hτ r i; omega
    rcases ht with ht | ht
    · left; rw [ht, add_zero] at he; nlinarith [he]
    · right; rw [ht, Nat.cast_add, Nat.cast_one] at he; nlinarith [he]
  have hrigid (r : Fin 3) (i : Labels) :
      margin B r i = 1 ∧ (margin C r i = 0 ∨ margin C r i = 1) :=
    Arithmetic.affine_unit_window_rigid _ _ q hq (hwindow r i)
  let σ : HighTypes := fun r i => if margin C r i = 0 then 0 else 1
  have hσ : ∀ r i, σ r i ≤ 1 := by intro r i; dsimp [σ]; split_ifs <;> omega
  have hC : ∀ r i, margin C r i = (σ r i : ℝ) := by
    intro r i
    rcases (hrigid r i).2 with h | h
    · simp [σ, h]
    · simp [σ, h]
  have hdegrees (n : ℕ) (r : Fin 3) (i : Labels) :
      naturalMargin (A n) r i = q n + σ r i := by
    have he := hmargin n r i
    rw [cast_tensor_margin, (hrigid r i).1, mul_one, hC] at he
    exact_mod_cast he
  have hs : ∀ r, (∑ i, σ r i) = 10 := by
    intro r
    have he := sum_margins (castTensor (A 0)) r
    rw [integer_mass_real (q 0) (hA 0)] at he
    simp only [cast_tensor_margin, hdegrees, Nat.cast_add, Nat.cast_ofNat, Finset.sum_add_distrib,
      Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at he
    have hz : (∑ i, (σ r i : ℝ)) = 10 := by linarith
    exact_mod_cast hz
  have hcentral : ∀ᶠ n in atTop, ∀ e, ¬centralTypesCell σ e → A n e = 0 := by
    filter_upwards [hnear, hlarge] with n hn hqn
    obtain ⟨τ, _, _, _, hm, hc⟩ := hstructure (q n) hqn (A n) (hA n) hn
    have hτσ : τ = σ := by
      funext r i
      have h1 := hm r i
      have h2 := hdegrees n r i
      omega
    rwa [hτσ] at hc
  have hB : ∀ e, 0 ≤ B e := by
    intro e
    apply Arithmetic.affine_nonnegative_slope (B e) (C e) q hq
    apply Filter.Eventually.of_forall
    intro n
    rw [mul_comm, ← hform]
    exact Nat.cast_nonneg _
  have hzero : ∀ e, ¬centralTypesCell σ e → B e = 0 ∧ C e = 0 := by
    intro e he
    apply Arithmetic.affine_zero_rigid (B e) (C e) q hq
    filter_upwards [hcentral] with n hn
    rw [mul_comm, ← hform]
    simp only [castTensor, hn e he, Nat.cast_zero]
  exact ⟨σ, hσ, hs, fun r i => (hrigid r i).1, hC, hdegrees, hB, hzero⟩

end DegreeSix.Tensor
