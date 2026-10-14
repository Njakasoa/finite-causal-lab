import DegreeSix.BalancedBlockCounts
import Mathlib.Data.Fintype.Fin
import Mathlib.Logic.Equiv.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralPopulation.BlockQuotient
open scoped BigOperators

variable {I : Type*}

theorem remainder_eq_sub (r H : ℕ) : H % r = H - r * (H / r) := by
  have h := Nat.div_add_mod H r
  omega

theorem floor_strict_upper {r : ℕ} (H : ℕ) (hr : 0 < r) :
    H < r * (H / r + 1) := by
  have h := Nat.div_add_mod H r
  have hm := Nat.mod_lt H hr
  nlinarith

/-- Integer means in the undilated block force the clone to use the two
neighbouring integer degrees. The mean may itself be integral. -/
theorem balanced_floor_levels (S : Finset I) (D : I → ℕ) (s r H : ℕ)
    (hs : 0 < s) (hr : 0 < r)
    (hb : ∀ i ∈ S, ∀ j ∈ S, D i ≤ D j + 1)
    (hcard : S.card = s * r) (hsum : (∑ i ∈ S, D i) = s * H) :
    ∀ i ∈ S, H / r ≤ D i ∧ D i ≤ H / r + 1 := by
  intro i hi
  constructor
  · by_contra hn
    have hle : ∀ j ∈ S, D j ≤ H / r := by
      intro j hj
      have h := hb j hj i hi
      omega
    have hlt := Finset.sum_lt_sum hle ⟨i, hi, by omega⟩
    have hbase : (s * r) * (H / r) ≤ s * H := by
      simpa only [Nat.mul_assoc] using Nat.mul_le_mul_left s (Nat.mul_div_le H r)
    have hlt' : (∑ i ∈ S, D i) < (s * r) * (H / r) := by
      simpa only [Finset.sum_const, nsmul_eq_mul, Nat.cast_id, hcard] using hlt
    omega
  · by_contra hn
    have hle : ∀ j ∈ S, H / r + 1 ≤ D j := by
      intro j hj
      have h := hb i hi j hj
      omega
    have hsumle := Finset.sum_le_sum hle
    have hsumle' : (s * r) * (H / r + 1) ≤ s * H := by
      simpa only [Finset.sum_const, nsmul_eq_mul, Nat.cast_id, hcard, hsum] using hsumle
    have hstrict : s * H < (s * r) * (H / r + 1) := by
      simpa only [Nat.mul_assoc] using
        Nat.mul_lt_mul_of_pos_left (floor_strict_upper H hr) hs
    omega

/-- A block of zero undilated cardinality is empty, and its undilated
integer degree total is necessarily zero. -/
theorem empty_block_total (S : Finset I) (D : I → ℕ) (s H : ℕ)
    (hs : 0 < s) (hcard : S.card = s * 0)
    (hsum : (∑ i ∈ S, D i) = s * H) : S = ∅ ∧ H = 0 := by
  have hS : S = ∅ := Finset.card_eq_zero.mp (by simpa using hcard)
  have hzero : s * H = 0 := by simpa only [hS, Finset.sum_empty] using hsum.symm
  exact ⟨hS, (Nat.mul_eq_zero.mp hzero).resolve_left (Nat.ne_of_gt hs)⟩

/-- The exact marked count is s times an integer of the original system.
In particular the formula does not require an integral relaxed high sum. -/
theorem balanced_clone_mark_count (S : Finset I) (D : I → ℕ) (s r H : ℕ)
    (hs : 0 < s) (hb : ∀ i ∈ S, ∀ j ∈ S, D i ≤ D j + 1)
    (hcard : S.card = s * r) (hsum : (∑ i ∈ S, D i) = s * H) :
    (∀ i ∈ S, H / r ≤ D i ∧ D i ≤ H / r + 1) ∧
      (S.filter (fun i => D i = H / r + 1)).card =
        s * (H - r * (H / r)) := by
  classical
  by_cases hr : r = 0
  · subst r
    obtain ⟨hS, hH⟩ := empty_block_total S D s H hs hcard hsum
    simp [hS, hH]
  · have hD := balanced_floor_levels S D s r H hs (Nat.pos_of_ne_zero hr)
      hb hcard hsum
    refine ⟨hD, ?_⟩
    have h := Blocks.two_level_sum S D (H / r) hD
    rw [hcard, hsum] at h
    have hm := Nat.div_add_mod H r
    rw [← remainder_eq_sub]
    nlinarith

/-- Counts at both levels return exactly, including a zero marked category. -/
theorem balanced_clone_level_counts (S : Finset I) (D : I → ℕ) (s r H : ℕ)
    (hs : 0 < s) (hb : ∀ i ∈ S, ∀ j ∈ S, D i ≤ D j + 1)
    (hcard : S.card = s * r) (hsum : (∑ i ∈ S, D i) = s * H) :
    (S.filter (fun i => D i = H / r + 1)).card = s * (H % r) ∧
      (S.filter (fun i => D i = H / r)).card = s * (r - H % r) := by
  classical
  obtain ⟨hD, hupper⟩ := balanced_clone_mark_count S D s r H hs hb hcard hsum
  rw [← remainder_eq_sub] at hupper
  refine ⟨hupper, ?_⟩
  have hnot : S.filter (fun i => ¬ D i = H / r + 1) =
      S.filter (fun i => D i = H / r) := by
    ext i
    simp only [Finset.mem_filter]
    constructor
    · rintro ⟨hi, hn⟩
      have hd := hD i hi
      exact ⟨hi, by omega⟩
    · rintro ⟨hi, he⟩
      exact ⟨hi, by omega⟩
  have hc := Finset.card_filter_add_card_filter_not (s := S) (fun i => D i = H / r + 1)
  rw [hnot, hupper, hcard] at hc
  have hrem : H % r ≤ r := by
    by_cases hr : r = 0
    · subst r
      obtain ⟨_, hH⟩ := empty_block_total S D s H hs hcard hsum
      simp [hH]
    · exact Nat.le_of_lt (Nat.mod_lt H (Nat.pos_of_ne_zero hr))
  have hsplit : s * (H % r) + s * (r - H % r) = s * r := by
    rw [← Nat.mul_add, Nat.add_sub_of_le hrem]
  omega

/-- A concrete quotient profile on the original r vertices. No clone
labels enter this definition. -/
def quotientDegree (r H : ℕ) (i : Fin r) : ℕ :=
  H / r + if i.val < H % r then 1 else 0

theorem quotient_degree_levels (r H : ℕ) (i : Fin r) :
    H / r ≤ quotientDegree r H i ∧ quotientDegree r H i ≤ H / r + 1 := by
  unfold quotientDegree
  split_ifs <;> omega

theorem quotient_degree_balanced (r H : ℕ) (i j : Fin r) :
    quotientDegree r H i ≤ quotientDegree r H j + 1 := by
  have hi := quotient_degree_levels r H i
  have hj := quotient_degree_levels r H j
  omega

theorem quotient_upper_count (r H : ℕ) (hzero : r = 0 → H = 0) :
    ((Finset.univ : Finset (Fin r)).filter
      (fun i => quotientDegree r H i = H / r + 1)).card = H % r := by
  have he : ((Finset.univ : Finset (Fin r)).filter
      (fun i => quotientDegree r H i = H / r + 1)) =
      Finset.univ.filter (fun i : Fin r => i.val < H % r) := by
    ext i
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    change (H / r + (if i.val < H % r then 1 else 0) = H / r + 1) ↔ _
    split_ifs <;> omega
  rw [he, Fin.card_filter_val_lt]
  have hrem : H % r ≤ r := by
    by_cases hr : r = 0
    · simp [hr, hzero hr]
    · exact Nat.le_of_lt (Nat.mod_lt H (Nat.pos_of_ne_zero hr))
  exact Nat.min_eq_right hrem

theorem quotient_degree_sum (r H : ℕ) (hzero : r = 0 → H = 0) :
    (∑ i : Fin r, quotientDegree r H i) = H := by
  have h := Blocks.two_level_sum (Finset.univ : Finset (Fin r))
    (quotientDegree r H) (H / r) (fun i _ => quotient_degree_levels r H i)
  simpa only [Finset.card_univ, Fintype.card_fin, quotient_upper_count r H hzero,
    Nat.div_add_mod] using h

/-- Every balanced clone has exactly the histogram of s copies of the
explicit quotient, at every natural degree, including absent categories. -/
theorem balanced_clone_histogram (S : Finset I) (D : I → ℕ) (s r H : ℕ)
    (hs : 0 < s) (hb : ∀ i ∈ S, ∀ j ∈ S, D i ≤ D j + 1)
    (hcard : S.card = s * r) (hsum : (∑ i ∈ S, D i) = s * H) (d : ℕ) :
    (S.filter (fun i => D i = d)).card =
      s * ((Finset.univ : Finset (Fin r)).filter
        (fun i => quotientDegree r H i = d)).card := by
  classical
  have hz : r = 0 → H = 0 := by
    intro hr
    subst r
    exact (empty_block_total S D s H hs hcard hsum).2
  have hD := (balanced_clone_mark_count S D s r H hs hb hcard hsum).1
  have hc := balanced_clone_level_counts S D s r H hs hb hcard hsum
  have hq := balanced_clone_level_counts (Finset.univ : Finset (Fin r))
    (quotientDegree r H) 1 r H (by omega)
    (fun i _ j _ => quotient_degree_balanced r H i j)
    (by simp) (by simpa using quotient_degree_sum r H hz)
  by_cases hu : d = H / r + 1
  · subst d
    simp only [hc.1, hq.1, one_mul]
  · by_cases hl : d = H / r
    · subst d
      simp only [hc.2, hq.2, one_mul]
    · have hleft : S.filter (fun i => D i = d) = ∅ := by
        apply Finset.eq_empty_iff_forall_notMem.mpr
        intro i hi
        obtain ⟨hi, he⟩ := Finset.mem_filter.mp hi
        have hd := hD i hi
        omega
      have hright : (Finset.univ : Finset (Fin r)).filter
          (fun i => quotientDegree r H i = d) = ∅ := by
        apply Finset.eq_empty_iff_forall_notMem.mpr
        intro i hi
        have he := (Finset.mem_filter.mp hi).2
        have hd := quotient_degree_levels r H i
        omega
      simp [hleft, hright]

/-- A finite block fiber has exactly the filtered cardinality, without
requiring the ambient vertex type to be finite. -/
theorem degree_fiber_card (S : Finset I) (D : I → ℕ) (d : ℕ) :
    Fintype.card {i : S // D i = d} = (S.filter (fun i => D i = d)).card := by
  classical
  let e : {i : S // D i = d} ≃ (S.filter (fun i => D i = d)) :=
    { toFun := fun i => ⟨i.1.1, Finset.mem_filter.mpr ⟨i.1.2, i.2⟩⟩
      invFun := fun i => ⟨⟨i.1, (Finset.mem_filter.mp i.2).1⟩,
        (Finset.mem_filter.mp i.2).2⟩
      left_inv := fun _ => rfl
      right_inv := fun _ => rfl }
  exact (Fintype.card_congr e).trans (Fintype.card_coe _)

theorem replicated_histogram (r H s d : ℕ) :
    ((Finset.univ : Finset (Fin r × Fin s)).filter
      (fun i => quotientDegree r H i.1 = d)).card =
      s * ((Finset.univ : Finset (Fin r)).filter
        (fun i => quotientDegree r H i = d)).card := by
  classical
  rw [Finset.card_filter, Fintype.sum_prod_type]
  change (∑ i : Fin r, ∑ _j : Fin s,
    if quotientDegree r H i = d then 1 else 0) = _
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
    Nat.cast_id]
  rw [← Finset.mul_sum, ← Finset.card_filter]

/-- Exact return is a genuine bijection with a repetition of the concrete
profile on the original r vertices. It preserves every integer degree,
including absent categories and an empty block. -/
theorem balanced_clone_equiv (S : Finset I) (D : I → ℕ) (s r H : ℕ)
    (hs : 0 < s) (hb : ∀ i ∈ S, ∀ j ∈ S, D i ≤ D j + 1)
    (hcard : S.card = s * r) (hsum : (∑ i ∈ S, D i) = s * H) :
    ∃ e : S ≃ (Fin r × Fin s),
      ∀ i : S, quotientDegree r H (e i).1 = D i := by
  classical
  let f : S → ℕ := fun i => D i
  let g : (Fin r × Fin s) → ℕ := fun i => quotientDegree r H i.1
  have hc : ∀ d : ℕ, Fintype.card {i : S // f i = d} =
      Fintype.card {i : Fin r × Fin s // g i = d} := by
    intro d
    change Fintype.card {i : S // D i = d} =
      Fintype.card {i : Fin r × Fin s // quotientDegree r H i.1 = d}
    rw [degree_fiber_card, Fintype.card_subtype]
    rw [replicated_histogram]
    exact balanced_clone_histogram S D s r H hs hb hcard hsum d
  let e : ∀ d, {i : S // f i = d} ≃ {i : Fin r × Fin s // g i = d} :=
    fun d => Fintype.equivOfCardEq (hc d)
  exact ⟨Equiv.ofFiberEquiv e, fun i => Equiv.ofFiberEquiv_map e i⟩

/-- Persistent integer degree bounds survive exact return to the original
block. This uses the constructed bijection, not a new realizability claim. -/
theorem quotient_degree_bounds (S : Finset I) (D : I → ℕ) (s r H L U : ℕ)
    (hs : 0 < s) (hb : ∀ i ∈ S, ∀ j ∈ S, D i ≤ D j + 1)
    (hcard : S.card = s * r) (hsum : (∑ i ∈ S, D i) = s * H)
    (hbounds : ∀ i ∈ S, L ≤ D i ∧ D i ≤ U) :
    ∀ j : Fin r, L ≤ quotientDegree r H j ∧ quotientDegree r H j ≤ U := by
  obtain ⟨e, he⟩ := balanced_clone_equiv S D s r H hs hb hcard hsum
  intro j
  let z : Fin r × Fin s := (j, ⟨0, hs⟩)
  have hz := he (e.symm z)
  rw [e.apply_symm_apply] at hz
  change quotientDegree r H j = D (e.symm z) at hz
  rw [hz]
  exact hbounds (e.symm z) (e.symm z).2

end DegreeSix.GeneralPopulation.BlockQuotient
