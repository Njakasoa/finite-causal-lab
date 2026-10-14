import DegreeSix.GeneralTensorMinimizerExtractionData
import DegreeSix.GeneralTensorEventualUpper
import Mathlib.Topology.Sequences

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped BigOperators Topology Classical
open Filter
open DegreeSix.GeneralPopulation.IG

/-- Every normalized cell of a natural competitor is bounded independently
of the competitor, with no support or margin-balance assumption. -/
theorem gh_minimizer_cell_ratio_bounds {m T r q : ℕ}
    (hm : 2 ≤ m) (hrm : r < m) (hq : 1 ≤ q)
    (A : IntegerTensor m T) (hA : A ∈ integerDomain m T q r)
    (e : Cell m T) :
    0 ≤ ghNormalizedIntegerTensor q A e ∧
      ghNormalizedIntegerTensor q A e ≤ (2 * m : ℝ) := by
  have hq0 : 0 < (q : ℝ) := by
    exact_mod_cast (show 0 < q by omega)
  have hmle : m ≤ m * q := by
    calc
      m = m * 1 := by omega
      _ ≤ m * q := Nat.mul_le_mul_left m hq
  have hcell : A e ≤ 2 * m * q := by
    have h := integer_entry_le hA e
    calc
      A e ≤ 2 * (m * q) := by omega
      _ = 2 * m * q := by ring
  have hcellReal : (A e : ℝ) ≤ (2 * m : ℝ) * (q : ℝ) := by
    exact_mod_cast hcell
  change 0 ≤ (A e : ℝ) / (q : ℝ) ∧
    (A e : ℝ) / (q : ℝ) ≤ (2 * m : ℝ)
  exact ⟨div_nonneg (Nat.cast_nonneg _) hq0.le,
    (div_le_iff₀ hq0).mpr hcellReal⟩

/-- Multiplying the genuine inverse-cubic integer gap by q³ produces a
uniformly bounded nonnegative real number. -/
theorem gh_minimizer_scaled_gap_bounds {m T r q Q : ℕ} (C : ℝ)
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hQ : 1 ≤ Q) (hq : Q ≤ q)
    (hupper : ∀ p : ℕ, Q ≤ p →
      integerMinimum m T p r - relaxedMinimum m T p r ≤ C / (p : ℝ)^3) :
    0 ≤ ghScaledIntegerGap m T r q ∧
      ghScaledIntegerGap m T r q ≤ C := by
  have hq0 : 0 < (q : ℝ) := by
    exact_mod_cast (show 0 < q by omega)
  have hden : (q : ℝ)^3 ≠ 0 := pow_ne_zero _ hq0.ne'
  have hlo : 0 ≤ integerMinimum m T q r - relaxedMinimum m T q r :=
    integer_gap_nonnegative (by omega : 0 < m) (by omega : 0 < T)
  have hhi := mul_le_mul_of_nonneg_left (hupper q hq) (pow_nonneg hq0.le 3)
  have hcancel : (q : ℝ)^3 * (C / (q : ℝ)^3) = C := by
    field_simp
  constructor
  · exact mul_nonneg (pow_nonneg hq0.le 3) hlo
  · change (q : ℝ)^3 * (integerMinimum m T q r - relaxedMinimum m T q r) ≤ C
    rw [hcancel] at hhi
    exact hhi

/-- Simultaneous compact cluster of all normalized cells and of the true
scaled integer gap, along a strictly increasing subsequence. Actual
minimizer attainment is unnecessary for the compactness step: the gap is
the genuine minimum value and the cell bound uses only domain membership. -/
theorem gh_integer_minimizer_compact_subsequence {m T r : ℕ}
    (hm : 2 ≤ m) (hT : 2 ≤ T) (hr : 0 < r) (hrm : r < m)
    (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor m T)
    (hA : ∀ᶠ n in atTop, A n ∈ integerDomain m T (q n) r) :
    ∃ (C : ℝ) (B : RealTensor m T) (L : ℝ) (φ : ℕ → ℕ),
      0 ≤ C ∧ StrictMono φ ∧
      (∀ e, Tendsto (fun n =>
        ghNormalizedIntegerTensor (q (φ n)) (A (φ n)) e)
        atTop (𝓝 (B e))) ∧
      Tendsto (fun n => ghScaledIntegerGap m T r (q (φ n)))
        atTop (𝓝 L) ∧
      0 ≤ L ∧ L ≤ C := by
  obtain ⟨C, hC, Q, hQ, hupper⟩ :=
    finite_gh_eventual_integer_upper hm hT hr hrm
  let S : Set (RealTensor m T) := Set.Icc 0 (fun _ => (2 * m : ℝ))
  let I : Set ℝ := Set.Icc 0 C
  let f : ℕ → RealTensor m T × ℝ := fun n =>
    (ghNormalizedIntegerTensor (q n) (A n), ghScaledIntegerGap m T r (q n))
  have hc : IsCompact (S ×ˢ I) := (isCompact_Icc : IsCompact S).prod isCompact_Icc
  have hf : ∀ᶠ n in atTop, f n ∈ S ×ˢ I := by
    filter_upwards [hA, hq.eventually (eventually_ge_atTop Q)] with n hAn hqn
    refine ⟨⟨?_, ?_⟩, gh_minimizer_scaled_gap_bounds C hm hT hQ hqn hupper⟩
    · intro e
      exact (gh_minimizer_cell_ratio_bounds hm hrm (hQ.trans hqn)
        (A n) hAn e).1
    · intro e
      exact (gh_minimizer_cell_ratio_bounds hm hrm (hQ.trans hqn)
        (A n) hAn e).2
  obtain ⟨z, hz, φ, hφ, hlim⟩ := hc.tendsto_subseq' hf.frequently
  refine ⟨C, z.1, z.2, φ, hC, hφ, ?_, ?_, hz.2.1, hz.2.2⟩
  · intro e
    have he : Continuous (fun w : RealTensor m T × ℝ => w.1 e) := by fun_prop
    simpa only [Function.comp_def, f] using he.continuousAt.tendsto.comp hlim
  · simpa only [Function.comp_def, f] using continuous_snd.continuousAt.tendsto.comp hlim

end DegreeSix.GeneralTensor
