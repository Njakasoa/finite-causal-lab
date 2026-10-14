import DegreeSix.GeneralTensorRelaxedDomain
import DegreeSix.IntegerBlockBalancing
import DegreeSix.BalancedBlockCounts

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators

abbrev DegreeTable (m T : ℕ) := (Fin T × Fin m) → ℕ

def HasMargins {m T : ℕ} (D : DegreeTable m T) (A : RealTensor m T) : Prop :=
  ∀ t i, margin A t i = (D (t, i) : ℝ)

theorem exists_natural_margin_table {m T q r : ℕ}
    {A : RealTensor m T} (hA : A ∈ relaxedDomain m T q r) :
    ∃ D : DegreeTable m T, HasMargins D A := by
  have hint := ((relaxed_iff_integer_margins m T q r A).mp hA).2.2
  let D : DegreeTable m T := fun s => Classical.choose (hint s.1 s.2)
  exact ⟨D, fun t i => Classical.choose_spec (hint t i)⟩

/-- A whole tensor is relabelled independently in every mode. -/
def cellRelabel {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m)) :
    Cell m T ≃ Cell m T := Equiv.piCongrRight σ

def permuteTensor {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (A : RealTensor m T) : RealTensor m T :=
  fun e => A (cellRelabel σ e)

def relabelPotential {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (x : Potential m T) : Potential m T :=
  fun t i => x t (σ t i)

theorem unit_domain_relabel {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    {x : Potential m T} (hx : x ∈ unitDomain m T) :
    relabelPotential σ x ∈ unitDomain m T := by
  refine ⟨fun t i => hx.1 t (σ t i), ?_⟩
  intro t
  change (∑ i, (x t (σ t i)) ^ T) = 1
  rw [Equiv.sum_comp (σ t) (fun i => (x t i) ^ T)]
  exact hx.2 t

theorem evaluate_permute {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (A : RealTensor m T) (x : Potential m T) :
    evaluate (permuteTensor σ A) (relabelPotential σ x) = evaluate A x := by
  unfold evaluate permuteTensor relabelPotential
  change (∑ e, A (cellRelabel σ e) *
    ∏ t, x t ((cellRelabel σ e) t)) = ∑ e, A e * ∏ t, x t (e t)
  exact Equiv.sum_comp (cellRelabel σ) (fun e => A e * ∏ t, x t (e t))

theorem norm_permute {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T) :
    norm (permuteTensor σ A) = norm A := by
  apply le_antisymm
  · obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT (permuteTensor σ A)
    let y := relabelPotential (fun t => (σ t).symm) x
    have hy : y ∈ unitDomain m T := unit_domain_relabel _ hx
    have hback : relabelPotential σ y = x := by
      funext t i
      simp [y, relabelPotential]
    rw [he, ← hback, evaluate_permute]
    exact evaluate_le_norm hm hT A hy
  · obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT A
    rw [he, ← evaluate_permute σ A x]
    exact evaluate_le_norm hm hT _ (unit_domain_relabel σ hx)

theorem mass_permute {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (A : RealTensor m T) : mass (permuteTensor σ A) = mass A := by
  unfold mass permuteTensor
  exact Equiv.sum_comp (cellRelabel σ) A

theorem margin_permute {m T : ℕ} (σ : Fin T → Equiv.Perm (Fin m))
    (A : RealTensor m T) (t : Fin T) (i : Fin m) :
    margin (permuteTensor σ A) t i = margin A t (σ t i) := by
  unfold margin permuteTensor
  calc
    (∑ e, if e t = i then A (cellRelabel σ e) else 0) =
        ∑ e, if (cellRelabel σ e) t = σ t i then A (cellRelabel σ e) else 0 := by
      apply Finset.sum_congr rfl
      intro e _
      simp [cellRelabel]
    _ = ∑ e, if e t = σ t i then A e else 0 := by
      exact Equiv.sum_comp (cellRelabel σ)
        (fun e => if e t = σ t i then A e else 0)

def mixTensor {m T : ℕ} (a : ℝ) (A B : RealTensor m T) : RealTensor m T :=
  fun e => (1 - a) * A e + a * B e

theorem mix_tensor_nonnegative {m T : ℕ} {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    {A B : RealTensor m T} (hA : ∀ e, 0 ≤ A e) (hB : ∀ e, 0 ≤ B e) :
    ∀ e, 0 ≤ mixTensor a A B e := by
  intro e
  exact add_nonneg (mul_nonneg (sub_nonneg.mpr ha') (hA e))
    (mul_nonneg ha (hB e))

theorem mass_mix {m T : ℕ} (a : ℝ) (A B : RealTensor m T) :
    mass (mixTensor a A B) = (1 - a) * mass A + a * mass B := by
  simp only [mass, mixTensor, Finset.sum_add_distrib, Finset.mul_sum]

theorem margin_mix {m T : ℕ} (a : ℝ) (A B : RealTensor m T)
    (t : Fin T) (i : Fin m) :
    margin (mixTensor a A B) t i =
      (1 - a) * margin A t i + a * margin B t i := by
  unfold margin mixTensor
  calc
    (∑ e, if e t = i then (1 - a) * A e + a * B e else 0) =
        ∑ e, ((1 - a) * (if e t = i then A e else 0) +
          a * (if e t = i then B e else 0)) := by
      apply Finset.sum_congr rfl
      intro e _
      split_ifs <;> ring
    _ = _ := by rw [Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum]

theorem evaluate_mix {m T : ℕ} (a : ℝ) (A B : RealTensor m T)
    (x : Potential m T) :
    evaluate (mixTensor a A B) x =
      (1 - a) * evaluate A x + a * evaluate B x := by
  simp only [evaluate, mixTensor, add_mul, mul_assoc, Finset.sum_add_distrib,
    ← Finset.mul_sum]

theorem norm_mix_le {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1) (A B : RealTensor m T) :
    norm (mixTensor a A B) ≤ (1 - a) * norm A + a * norm B := by
  obtain ⟨x, hx, _, he⟩ := norm_maximizer hm hT (mixTensor a A B)
  rw [he, evaluate_mix]
  have hA := evaluate_le_norm hm hT A hx
  have hB := evaluate_le_norm hm hT B hx
  exact add_le_add (mul_le_mul_of_nonneg_left hA (sub_nonneg.mpr ha'))
    (mul_le_mul_of_nonneg_left hB ha)

theorem norm_permute_mix_le {m T : ℕ} (hm : 0 < m) (hT : 0 < T)
    {a : ℝ} (ha : 0 ≤ a) (ha' : a ≤ 1)
    (σ : Fin T → Equiv.Perm (Fin m)) (A : RealTensor m T) :
    norm (mixTensor a A (permuteTensor σ A)) ≤ norm A := by
  have h := norm_mix_le hm hT ha ha' A (permuteTensor σ A)
  rw [norm_permute hm hT] at h
  nlinarith

/-- This transposition acts only in the chosen mode. -/
def swapLabels {m T : ℕ} (t : Fin T) (i j : Fin m) :
    Fin T → Equiv.Perm (Fin m) :=
  fun s => if s = t then Equiv.swap i j else Equiv.refl (Fin m)

theorem margin_transfer_mix {m T : ℕ} (D : DegreeTable m T)
    (A : RealTensor m T) (hD : HasMargins D A)
    (t : Fin T) (i j : Fin m) (hd : D (t, j) + 2 ≤ D (t, i)) :
    HasMargins (DegreeSix.Blocks.transfer D (t, i) (t, j))
      (mixTensor (1 / ((D (t, i) : ℝ) - (D (t, j) : ℝ))) A
        (permuteTensor (swapLabels t i j) A)) := by
  have hne : i ≠ j := by
    intro he
    subst j
    omega
  have hr : (D (t, j) : ℝ) + 2 ≤ (D (t, i) : ℝ) := by
    exact_mod_cast hd
  have hw := DegreeSix.Coupling.balancing_weight hr
  intro s k
  rw [margin_mix, margin_permute, hD s k, hD s (swapLabels t i j s k)]
  by_cases hs : s = t
  · subst s
    by_cases hi : k = i
    · subst k
      simp only [DegreeSix.Blocks.transfer, swapLabels, ite_true,
        Equiv.swap_apply_left]
      rw [Nat.cast_sub (by omega : 1 ≤ D (t, i)), Nat.cast_one]
      nlinarith [hw.2.2.1]
    by_cases hj : k = j
    · subst k
      simp only [DegreeSix.Blocks.transfer, Prod.mk.injEq, true_and,
        Ne.symm hne, ite_false, ite_true, swapLabels,
        Equiv.swap_apply_right, Nat.cast_add, Nat.cast_one]
      nlinarith [hw.2.2.2]
    · simp only [DegreeSix.Blocks.transfer, Prod.mk.injEq, true_and,
        hi, hj, ite_false, swapLabels, ite_true,
        Equiv.swap_apply_of_ne_of_ne hi hj]
      ring
  · have hsi : (s, k) ≠ (t, i) := by
      intro he
      exact hs (congrArg Prod.fst he)
    have hsj : (s, k) ≠ (t, j) := by
      intro he
      exact hs (congrArg Prod.fst he)
    simp only [DegreeSix.Blocks.transfer, hsi, hsj, ite_false,
      swapLabels, hs, Equiv.refl_apply]
    ring

def MarginCertificate (m T q r : ℕ) (D : DegreeTable m T) (R : ℝ) : Prop :=
  ∃ A, A ∈ relaxedDomain m T q r ∧ HasMargins D A ∧ norm A ≤ R

/-- A unit transfer changes actual real tensor slices. It preserves the
integrality of every marginal and does not increase the genuine norm. -/
theorem margin_certificate_transfer {m T q r : ℕ} (hm : 0 < m) (hT : 0 < T)
    {D : DegreeTable m T} {R : ℝ}
    (hc : MarginCertificate m T q r D R)
    (t : Fin T) (i j : Fin m) (hd : D (t, j) + 2 ≤ D (t, i)) :
    MarginCertificate m T q r
      (DegreeSix.Blocks.transfer D (t, i) (t, j)) R := by
  obtain ⟨A, hA, hD, hR⟩ := hc
  let w : ℝ := 1 / ((D (t, i) : ℝ) - (D (t, j) : ℝ))
  let σ := swapLabels t i j
  let X := mixTensor w A (permuteTensor σ A)
  have hw := DegreeSix.Coupling.balancing_weight
    (by exact_mod_cast hd : (D (t, j) : ℝ) + 2 ≤ (D (t, i) : ℝ))
  have hX : HasMargins (DegreeSix.Blocks.transfer D (t, i) (t, j)) X :=
    margin_transfer_mix D A hD t i j hd
  refine ⟨X, ?_, hX, ?_⟩
  · apply (relaxed_iff_integer_margins m T q r X).mpr
    refine ⟨mix_tensor_nonnegative hw.1 hw.2.1 hA.1
      (fun e => hA.1 (cellRelabel σ e)), ?_, ?_⟩
    · change mass (mixTensor w A (permuteTensor σ A)) = _
      rw [mass_mix, mass_permute, hA.2.1]
      ring
    · intro s k
      exact ⟨DegreeSix.Blocks.transfer D (t, i) (t, j) (s, k), hX s k⟩
  · exact (norm_permute_mix_le hm hT hw.1 hw.2.1 σ A).trans hR

theorem margin_certificate_moves {m T q r : ℕ} (hm : 0 < m) (hT : 0 < T)
    {D E : DegreeTable m T} {R : ℝ}
    (h : DegreeSix.Blocks.Moves (fun s : Fin T × Fin m => s.1) D E)
    (hc : MarginCertificate m T q r D R) :
    MarginCertificate m T q r E R := by
  induction h with
  | refl => exact hc
  | step prior x y hγ hd ih =>
    obtain ⟨t, i⟩ := x
    obtain ⟨s, j⟩ := y
    change t = s at hγ
    subst s
    exact margin_certificate_transfer hm hT ih t i j hd

theorem has_margins_sum {m T q r : ℕ} {A : RealTensor m T}
    (hA : A ∈ relaxedDomain m T q r)
    {D : DegreeTable m T} (hD : HasMargins D A) (t : Fin T) :
    (∑ i, D (t, i)) = m * q + r := by
  have he := sum_margins A t
  have hd (s : Fin T) (i : Fin m) : margin A s i = (D (s, i) : ℝ) := hD s i
  simp only [hd] at he
  rw [hA.2.1] at he
  exact_mod_cast he

/-- Strong descent of the natural square sum; no bound on the search or
pre-balanced marginal profile is assumed. -/
theorem exists_balanced_tensor {m T q r : ℕ} (hm : 0 < m) (hT : 0 < T)
    {A : RealTensor m T} (hA : A ∈ relaxedDomain m T q r) :
    ∃ (D : DegreeTable m T) (B : RealTensor m T),
      B ∈ relaxedDomain m T q r ∧ HasMargins D B ∧
        norm B ≤ norm A ∧
        (∀ t i j, D (t, i) ≤ D (t, j) + 1) := by
  obtain ⟨D, hD⟩ := exists_natural_margin_table hA
  obtain ⟨E, h, hb⟩ := DegreeSix.Blocks.exists_balanced_moves
    (fun s : Fin T × Fin m => s.1) D
  obtain ⟨B, hB, hE, hR⟩ := margin_certificate_moves hm hT h
    (show MarginCertificate m T q r D (norm A) from ⟨A, hA, hD, le_rfl⟩)
  exact ⟨E, B, hB, hE, hR, fun t i j => hb (t, i) (t, j) rfl⟩

def BalancedDegrees {m T : ℕ} (D : DegreeTable m T) : Prop :=
  ∀ t i j, D (t, i) ≤ D (t, j) + 1

theorem balanced_degrees_levels {m T q r : ℕ}
    (hr0 : 0 < r) (hrm : r < m) (D : DegreeTable m T)
    (hs : ∀ t, (∑ i, D (t, i)) = m * q + r)
    (hb : BalancedDegrees D) :
    ∀ t i, q ≤ D (t, i) ∧ D (t, i) ≤ q + 1 := by
  intro t i
  apply DegreeSix.Blocks.balanced_two_levels Finset.univ (fun i => D (t, i)) q
    (fun i _ j _ => hb t i j)
  · simp only [Finset.card_univ, Fintype.card_fin, hs]
    omega
  · simp only [Finset.card_univ, Fintype.card_fin, hs, Nat.mul_succ]
    omega
  · exact Finset.mem_univ i

theorem balanced_degrees_high_count {m T q r : ℕ}
    (hr0 : 0 < r) (hrm : r < m) (D : DegreeTable m T)
    (hs : ∀ t, (∑ i, D (t, i)) = m * q + r)
    (hb : BalancedDegrees D) (t : Fin T) :
    (Finset.univ.filter (fun i => D (t, i) = q + 1)).card = r := by
  have he := DegreeSix.Blocks.two_level_sum Finset.univ
    (fun i => D (t, i)) q
    (fun i _ => balanced_degrees_levels hr0 hrm D hs hb t i)
  simp only [Finset.card_univ, Fintype.card_fin, hs] at he
  omega

def degreeHigh {m T : ℕ} (q : ℕ) (D : DegreeTable m T)
    (t : Fin T) (i : Fin m) : ℕ :=
  if D (t, i) = q + 1 then 1 else 0

theorem balanced_degree_eq {m T q r : ℕ}
    (hr0 : 0 < r) (hrm : r < m) (D : DegreeTable m T)
    (hs : ∀ t, (∑ i, D (t, i)) = m * q + r)
    (hb : BalancedDegrees D) (t : Fin T) (i : Fin m) :
    D (t, i) = q + degreeHigh q D t i := by
  have hi := balanced_degrees_levels hr0 hrm D hs hb t i
  unfold degreeHigh
  split_ifs <;> omega

theorem balanced_degree_high_sum {m T q r : ℕ}
    (hr0 : 0 < r) (hrm : r < m) (D : DegreeTable m T)
    (hs : ∀ t, (∑ i, D (t, i)) = m * q + r)
    (hb : BalancedDegrees D) (t : Fin T) :
    (∑ i, degreeHigh q D t i) = r := by
  simp only [degreeHigh, ← Finset.card_filter]
  exact balanced_degrees_high_count hr0 hrm D hs hb t

/-- Every feasible GH tensor has a no-worse competitor with exactly `r`
high margins in each independent mode. -/
theorem exists_two_level_tensor {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr0 : 0 < r) (hrm : r < m)
    {A : RealTensor m T} (hA : A ∈ relaxedDomain m T q r) :
    ∃ (D : DegreeTable m T) (B : RealTensor m T),
      B ∈ relaxedDomain m T q r ∧ HasMargins D B ∧
        norm B ≤ norm A ∧ BalancedDegrees D ∧
        (∀ t i, D (t, i) = q + degreeHigh q D t i) ∧
        (∀ t, (∑ i, degreeHigh q D t i) = r) := by
  obtain ⟨D, B, hB, hD, hN, hb⟩ := exists_balanced_tensor hm hT hA
  have hs := has_margins_sum hB hD
  exact ⟨D, B, hB, hD, hN, hb, balanced_degree_eq hr0 hrm D hs hb,
    balanced_degree_high_sum hr0 hrm D hs hb⟩

/-- The actual minimum is attained within the balanced-margin stratum;
this is an existential reduction and does not classify all minimizers. -/
theorem balanced_relaxed_minimum_attained {m T q r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr0 : 0 < r) (hrm : r < m) :
    ∃ (D : DegreeTable m T) (B : RealTensor m T),
      B ∈ relaxedDomain m T q r ∧ HasMargins D B ∧
        norm B = relaxedMinimum m T q r ∧ BalancedDegrees D ∧
        (∀ t i, D (t, i) = q + degreeHigh q D t i) ∧
        (∀ t, (∑ i, degreeHigh q D t i) = r) := by
  obtain ⟨A, hA, _, he⟩ := relaxed_minimum_attained hm hT
  obtain ⟨D, B, hB, hD, hN, hb, hl, hc⟩ :=
    exists_two_level_tensor hm hT hr0 hrm hA
  have hmin : norm B = relaxedMinimum m T q r := by
    apply le_antisymm
    · rw [he]
      exact hN
    · exact relaxed_minimum_le hm hT hB
  exact ⟨D, B, hB, hD, hmin, hb, hl, hc⟩

end DegreeSix.GeneralTensor
