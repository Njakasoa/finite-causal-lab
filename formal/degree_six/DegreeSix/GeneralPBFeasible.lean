import DegreeSix.GeneralCPProfiles
import DegreeSix.GeneralPopulationLabeled
import DegreeSix.GeneralPopulationExchange

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.PBFeasible
open scoped BigOperators
open DegreeSix.GeneralPopulation.IG
open DegreeSix.GeneralPopulation.Labeled
open DegreeSix.GeneralCP

/-- The actual two central layers: the lower layer has k high labels and
the upper layer has k+1 high labels. -/
def igAllowed (m T r : ℕ) (z : Fin 2 × (Fin T → Fin 2)) : Prop :=
  (∑ t, (z.2 t).val) = layerIndex m T r + z.1.val

theorem ig_allowed_mode_permutation {m T r : ℕ}
    (π : Equiv.Perm (Fin T)) (z : Fin 2 × (Fin T → Fin 2)) :
    igAllowed m T r (cellPermutation π z) ↔ igAllowed m T r z := by
  have hs : (∑ t, ((z.2 (π t)).val)) = ∑ t, (z.2 t).val :=
    Equiv.sum_comp π (fun t => (z.2 t).val)
  simpa only [igAllowed, cellPermutation, Equiv.coe_fn_mk] using
    (show (∑ t, ((z.2 (π t)).val)) = layerIndex m T r + z.1.val ↔
      (∑ t, (z.2 t).val) = layerIndex m T r + z.1.val by rw [hs])

/-- A sufficient common denominator for the lower slopes on both sides. -/
theorem side_slope0_integer_period {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m) (c : Fin 2) :
    CP.IntegerValued ((T * lowSize m r * T * r : ℕ) * sideSlope m T r 0 c) := by
  obtain ⟨_, hl, hh⟩ := sufficient_degree_period hT hr hrm
  fin_cases c
  · simpa [sideSlope, mul_comm] using hl
  · simpa [sideSlope, mul_comm] using hh

theorem side_slope_integer_period {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (b c : Fin 2) :
    CP.IntegerValued ((T * lowSize m r * T * r : ℕ) * sideSlope m T r b c) := by
  fin_cases b
  · exact side_slope0_integer_period hT hr hrm c
  · obtain ⟨z, hz⟩ := side_slope0_integer_period hT hr hrm c
    refine ⟨(T * lowSize m r * T * r : ℤ) - z, ?_⟩
    have hs := side_slopes_sum hT hr hrm c
    have he : ((T * lowSize m r * T * r : ℕ) : ℝ) * sideSlope m T r 1 c =
        ((T * lowSize m r * T * r : ℕ) : ℝ) -
          ((T * lowSize m r * T * r : ℕ) : ℝ) * sideSlope m T r 0 c := by
      nlinarith [hs]
    push_cast
    rw [hz]
    simpa using he.symm

/-- Typed margins can be summed without replacing the actual side table. -/
theorem side_slope_row_sum {m T r : ℕ} (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (b : Fin 2) (t : Fin T) :
    (∑ i, sideSlope m T r b (side t i)) =
      (lowSize m r : ℝ) * sideSlope m T r b 0 +
      (r : ℝ) * sideSlope m T r b 1 := by
  calc
    _ = ∑ i, if side t i = 1 then sideSlope m T r b 1
        else sideSlope m T r b 0 := by
      apply Finset.sum_congr rfl
      intro i _
      generalize side t i = c
      fin_cases c <;> simp
    _ = (m : ℝ) * sideSlope m T r b 0 +
        (r : ℝ) * (sideSlope m T r b 1 - sideSlope m T r b 0) :=
      typed_constant_sum (side t) (hside t) _ _
    _ = _ := by rw [low_size_real hrm]; ring

/-- The exact number of high incidences supplies the high moment of either slope. -/
theorem side_slope_high_sum {m T r : ℕ}
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) (b : Fin 2) :
    (∑ t, ∑ i, if side t i = 1 then sideSlope m T r b (side t i) else 0) =
      (T : ℝ) * (r : ℝ) * sideSlope m T r b 1 := by
  have ht (t : Fin T) :
      (∑ i, if side t i = 1 then sideSlope m T r b (side t i) else 0) =
        (r : ℝ) * sideSlope m T r b 1 := by
    calc
      _ = ∑ i, if side t i = 1 then sideSlope m T r b 1 else 0 := by
        apply Finset.sum_congr rfl
        intro i _
        generalize side t i = c
        fin_cases c <;> simp
      _ = _ := by
        simpa using (typed_constant_sum (side t) (hside t) 0
          (sideSlope m T r b 1))
  simp_rw [ht]
  simp [mul_assoc]

theorem lower_high_slope_mass {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) :
    (T : ℝ) * (r : ℝ) * sideSlope m T r 0 1 =
      (layerIndex m T r : ℝ) *
        ((m : ℝ) - (layerRemainder m T r : ℝ)) := by
  have hne : (T : ℝ) * (r : ℝ) ≠ 0 := by positivity
  change (T : ℝ) * (r : ℝ) * highSlope0 m T r = _
  unfold highSlope0
  field_simp [hne]

theorem upper_high_slope_mass {m T r : ℕ} (hT : 0 < T) (hr : 0 < r) :
    (T : ℝ) * (r : ℝ) * sideSlope m T r 1 1 =
      ((layerIndex m T r : ℝ) + 1) * (layerRemainder m T r : ℝ) := by
  have hne : (T : ℝ) * (r : ℝ) ≠ 0 := by positivity
  change (T : ℝ) * (r : ℝ) * highSlope1 m T r = _
  unfold highSlope1
  field_simp [hne]

/-- The lower and upper slope tables have exactly the two required masses. -/
theorem side_slope_row_mass {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (b : Fin 2) (t : Fin T) :
    (∑ i, sideSlope m T r b (side t i)) =
      if b = 0 then (m : ℝ) - (layerRemainder m T r : ℝ)
      else (layerRemainder m T r : ℝ) := by
  rw [side_slope_row_sum hrm side hside]
  fin_cases b
  · simpa [sideSlope] using lower_layer_mass hT hr hrm
  · simpa [sideSlope] using upper_layer_mass hT hr hrm

/-- The high incidence moment of each slope table matches its layer mass. -/
theorem side_slope_high_mass {m T r : ℕ}
    (hT : 0 < T) (hr : 0 < r)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r)
    (b : Fin 2) :
    (∑ t, ∑ i, if side t i = 1 then sideSlope m T r b (side t i) else 0) =
      if b = 0 then
        (layerIndex m T r : ℝ) * ((m : ℝ) - (layerRemainder m T r : ℝ))
      else ((layerIndex m T r : ℝ) + 1) * (layerRemainder m T r : ℝ) := by
  rw [side_slope_high_sum side hside]
  fin_cases b
  · simpa using lower_high_slope_mass (m := m) hT hr
  · simpa using upper_high_slope_mass (m := m) hT hr

/-- Scaling by a concrete common denominator turns the true four slope
values into natural margins with the exact CP mass and moment constraints. -/
theorem exists_scaled_ig_margins {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) :
    let P := T * lowSize m r * T * r
    ∃ d : Fin 2 → Fin T → Fin m → ℕ,
      (∀ b t i, (d b t i : ℝ) = (P : ℝ) * sideSlope m T r b (side t i)) ∧
      (∀ t, (∑ i, d 0 t i) = P * (m - layerRemainder m T r)) ∧
      (∀ t, (∑ i, d 1 t i) = P * layerRemainder m T r) ∧
      highMoment side (d 0) = layerIndex m T r *
        (P * (m - layerRemainder m T r)) ∧
      highMoment side (d 1) = (layerIndex m T r + 1) *
        (P * layerRemainder m T r) := by
  dsimp only
  have hrem : layerRemainder m T r ≤ m := (layer_remainder_lt hm).le
  have hn (b : Fin 2) (t : Fin T) (i : Fin m) :
      ∃ n : ℕ, (n : ℝ) = ((T * lowSize m r * T * r : ℕ) : ℝ) *
        sideSlope m T r b (side t i) := by
    have hu := side_slope_unit_interval hm hT hr hrm b (side t i)
    exact nonnegative_integer_has_natural
      (side_slope_integer_period hT hr hrm b (side t i))
      (mul_nonneg (Nat.cast_nonneg _) hu.1)
  choose d hd using hn
  have hrowR (b : Fin 2) (t : Fin T) :
      ((∑ i, d b t i : ℕ) : ℝ) =
        ((T * lowSize m r * T * r : ℕ) : ℝ) *
          (if b = 0 then (m : ℝ) - (layerRemainder m T r : ℝ)
           else (layerRemainder m T r : ℝ)) := by
    calc
      _ = ∑ i, (d b t i : ℝ) := by norm_cast
      _ = ∑ i, ((T * lowSize m r * T * r : ℕ) : ℝ) *
          sideSlope m T r b (side t i) := by simp_rw [hd]
      _ = ((T * lowSize m r * T * r : ℕ) : ℝ) *
          (∑ i, sideSlope m T r b (side t i)) := by rw [Finset.mul_sum]
      _ = _ := by rw [side_slope_row_mass hT hr hrm side hside b t]
  have hhighR (b : Fin 2) :
      (highMoment side (d b) : ℝ) =
        ((T * lowSize m r * T * r : ℕ) : ℝ) *
          (if b = 0 then
            (layerIndex m T r : ℝ) * ((m : ℝ) - (layerRemainder m T r : ℝ))
           else ((layerIndex m T r : ℝ) + 1) * (layerRemainder m T r : ℝ)) := by
    calc
      _ = ∑ t, ∑ i, if side t i = 1 then (d b t i : ℝ) else 0 :=
        cast_high_moment side (d b)
      _ = ((T * lowSize m r * T * r : ℕ) : ℝ) *
          (∑ t, ∑ i, if side t i = 1 then
            sideSlope m T r b (side t i) else 0) := by
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro t _
          rw [Finset.mul_sum]
          apply Finset.sum_congr rfl
          intro i _
          by_cases hi : side t i = 1 <;> simp [hi, hd]
      _ = _ := by rw [side_slope_high_mass hT hr side hside b]
  have hrow0 (t : Fin T) : (∑ i, d 0 t i) =
      (T * lowSize m r * T * r) * (m - layerRemainder m T r) := by
    have he := hrowR 0 t
    have he' : ((∑ i, d 0 t i : ℕ) : ℝ) =
        (((T * lowSize m r * T * r) * (m - layerRemainder m T r) : ℕ) : ℝ) := by
      simpa [Nat.cast_mul, Nat.cast_sub hrem] using he
    exact_mod_cast he'
  have hrow1 (t : Fin T) : (∑ i, d 1 t i) =
      (T * lowSize m r * T * r) * layerRemainder m T r := by
    have he := hrowR 1 t
    have he' : ((∑ i, d 1 t i : ℕ) : ℝ) =
        (((T * lowSize m r * T * r) * layerRemainder m T r : ℕ) : ℝ) := by
      simpa [Nat.cast_mul] using he
    exact_mod_cast he'
  have hhigh0 : highMoment side (d 0) = layerIndex m T r *
      ((T * lowSize m r * T * r) * (m - layerRemainder m T r)) := by
    have he := hhighR 0
    have he' : (highMoment side (d 0) : ℝ) =
        ((layerIndex m T r *
          ((T * lowSize m r * T * r) * (m - layerRemainder m T r)) : ℕ) : ℝ) := by
      simpa [Nat.cast_mul, Nat.cast_sub hrem, mul_assoc, mul_left_comm, mul_comm] using he
    exact_mod_cast he'
  have hhigh1 : highMoment side (d 1) = (layerIndex m T r + 1) *
      ((T * lowSize m r * T * r) * layerRemainder m T r) := by
    have he := hhighR 1
    have he' : (highMoment side (d 1) : ℝ) =
        (((layerIndex m T r + 1) *
          ((T * lowSize m r * T * r) * layerRemainder m T r) : ℕ) : ℝ) := by
      simpa [Nat.cast_mul, Nat.cast_add, mul_assoc, mul_left_comm, mul_comm] using he
    exact_mod_cast he'
  exact ⟨d, hd, hrow0, hrow1, hhigh0, hhigh1⟩

/-- CP realizes both scaled slope tables as actual natural tensors on the
two exact central supports. -/
theorem exists_scaled_ig_layers {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) :
    let P := T * lowSize m r * T * r
    ∃ A0 A1 : NaturalTensor (Fin T) (Fin m),
      tensorMass A0 = P * (m - layerRemainder m T r) ∧
      tensorMass A1 = P * layerRemainder m T r ∧
      layerSupported side (layerIndex m T r) A0 ∧
      layerSupported side (layerIndex m T r + 1) A1 ∧
      (∀ t i, (tensorMargin A0 t i : ℝ) =
        (P : ℝ) * sideSlope m T r 0 (side t i)) ∧
      (∀ t i, (tensorMargin A1 t i : ℝ) =
        (P : ℝ) * sideSlope m T r 1 (side t i)) := by
  dsimp only
  obtain ⟨d, hd, hrow0, hrow1, hhigh0, hhigh1⟩ :=
    exists_scaled_ig_margins hm hT hr hrm side hside
  obtain ⟨A0, A1, hm0, hm1, hs0, hs1, hd0, hd1⟩ :=
    exists_two_layers
      ((T * lowSize m r * T * r) * (m - layerRemainder m T r))
      ((T * lowSize m r * T * r) * layerRemainder m T r)
      (layerIndex m T r) side (d 0) (d 1)
      hrow0 hrow1 hhigh0 hhigh1
  refine ⟨A0, A1, hm0, hm1, hs0, hs1, ?_, ?_⟩
  · intro t i
    rw [congrFun (congrFun hd0 t) i]
    exact hd 0 t i
  · intro t i
    rw [congrFun (congrFun hd1 t) i]
    exact hd 1 t i

/-- Normalize the two natural CP tensors by their common integer scale. -/
def normalizedIGCoupling {T m : ℕ} (P : ℕ)
    (A0 A1 : NaturalTensor (Fin T) (Fin m)) :
    Fin 2 × (Fin T → Fin m) → ℝ :=
  fun z => (if z.1 = 0 then (A0 z.2 : ℝ) else (A1 z.2 : ℝ)) / (P : ℝ)

theorem normalized_ig_margin {T m P : ℕ}
    (A0 A1 : NaturalTensor (Fin T) (Fin m))
    (b : Fin 2) (t : Fin T) (i : Fin m) :
    labeledMargin (normalizedIGCoupling P A0 A1) b t i =
      (if b = 0 then (tensorMargin A0 t i : ℝ)
       else (tensorMargin A1 t i : ℝ)) / (P : ℝ) := by
  classical
  fin_cases b <;>
    simp [labeledMargin, margin, normalizedIGCoupling, tensorMargin,
      Fintype.sum_prod_type, Fin.sum_univ_two, Finset.sum_div] <;>
    (apply Finset.sum_congr rfl; intro x _;
      by_cases hx : x t = i <;> simp [hx])

/-- The genuine limiting IG coupling exists for every typed side table.
No finite-q CP seed, relaxed coupling, or feasibility assumption is used. -/
theorem ig_labeled_feasible {m T r : ℕ}
    (hm : 0 < m) (hT : 0 < T) (hr : 0 < r) (hrm : r < m)
    (side : Fin T → Fin m → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = r) :
    ∃ B : Fin 2 × (Fin T → Fin m) → ℝ,
      LabeledFeasible (sideSlope m T r) (igAllowed m T r) side B := by
  obtain ⟨A0, A1, _, _, hs0, hs1, hd0, hd1⟩ :=
    exists_scaled_ig_layers hm hT hr hrm side hside
  let P := T * lowSize m r * T * r
  have hP : 0 < P := by
    dsimp [P]
    have hl : 0 < lowSize m r := low_size_pos hrm
    positivity
  have hPne : (P : ℝ) ≠ 0 := by exact_mod_cast Nat.ne_of_gt hP
  have hProd : (T : ℝ) * (lowSize m r : ℝ) * (T : ℝ) * (r : ℝ) ≠ 0 := by
    simpa [P] using hPne
  have hlne : (lowSize m r : ℝ) ≠ 0 := by
    exact_mod_cast Nat.ne_of_gt (low_size_pos hrm)
  let B := normalizedIGCoupling P A0 A1
  refine ⟨B, ?_, ?_, ?_⟩
  · intro z
    dsimp [B, normalizedIGCoupling]
    split_ifs <;> positivity
  · rintro ⟨b, e⟩ hno
    fin_cases b
    · have hw : highWeight side e ≠ layerIndex m T r := by
        intro he
        apply hno
        simpa [igAllowed, categoryMap, highWeight, he]
      have hz := hs0 e hw
      simp [B, normalizedIGCoupling, hz]
    · have hw : highWeight side e ≠ layerIndex m T r + 1 := by
        intro he
        apply hno
        simpa [igAllowed, categoryMap, highWeight, he]
      have hz := hs1 e hw
      simp [B, normalizedIGCoupling, hz]
  · intro b t i
    dsimp [B]
    rw [normalized_ig_margin]
    fin_cases b
    · simp [P, hd0 t i]
      field_simp [hProd, hlne]
    · simp [P, hd1 t i]
      field_simp [hProd, hlne]

end DegreeSix.GeneralPopulation.PBFeasible
