import DegreeSix.LayerLimitFeasibility
import DegreeSix.FiniteProfileSubsequence
import Mathlib.Topology.Sequences

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Topology Classical
open DegreeSix.Coupling Filter

def scaledCentralLayers (q : ℕ) (A : IntegerTensor) : Weights :=
  fun a i j k => splitCentralTensor (castTensor A) a i j k/(q : ℝ)

def scaledIntegerGap (q : ℕ) : ℝ := (q : ℝ)^3*(integerMinimum q-relaxedMinimum q)

theorem scaled_central_cell_bounds (q : ℕ) (hq : 1 ≤ q) (A : IntegerTensor)
    (hA : A ∈ integerDomain q) (a : Fin 2) (i j k : Labels) :
    0 ≤ scaledCentralLayers q A a i j k ∧ scaledCentralLayers q A a i j k ≤ 26 := by
  have hq0 : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have hn : 0 ≤ splitCentralTensor (castTensor A) a i j k :=
    split_central_nonnegative _ (fun _ => Nat.cast_nonneg _) a i j k
  refine ⟨div_nonneg hn hq0.le,?_⟩
  have hcell : (A (i,j,k) : ℝ) ≤ 16*(q : ℝ)+10 := by
    have h : A (i,j,k) ≤ ∑ e, A e :=
      Finset.single_le_sum (fun _ _ => Nat.zero_le _) (Finset.mem_univ (i,j,k))
    change (∑ e, A e)=16*q+10 at hA
    rw [hA] at h
    exact_mod_cast h
  apply (div_le_iff₀ hq0).mpr
  unfold splitCentralTensor castTensor
  split
  · have hq1 : (1 : ℝ) ≤ q := by exact_mod_cast hq
    linarith
  · positivity

theorem scaled_integer_gap_bounds (q : ℕ) (hq : 7200 ≤ q) :
    0 ≤ scaledIntegerGap q ∧ scaledIntegerGap q ≤ integerGapConstant := by
  have hq0 : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have h := integer_norm_gap_upper q hq
  refine ⟨mul_nonneg (pow_nonneg hq0.le 3) h.1,?_⟩
  have hm := mul_le_mul_of_nonneg_left h.2 (pow_nonneg hq0.le 3)
  have he : (q : ℝ)^3*(integerGapConstant/(q : ℝ)^3)=integerGapConstant := by field_simp
  rwa [he] at hm

/-- The actual normalized integer layers and actual minimum gap have a
    simultaneous cluster. Only eventual integer-domain membership is needed;
    centrality and balance will be supplied by structural stability. -/
theorem integer_layers_gap_compact_subsequence (q : ℕ → ℕ) (hq : Tendsto q atTop atTop)
    (A : ℕ → IntegerTensor) (hA : ∀ᶠ n in atTop, A n ∈ integerDomain (q n)) :
    ∃ C : Weights, ∃ L ∈ Set.Icc (0 : ℝ) integerGapConstant,
      ∃ φ : ℕ → ℕ, StrictMono φ ∧
        (∀ a i j k, Tendsto (fun n => scaledCentralLayers (q (φ n)) (A (φ n)) a i j k)
          atTop (𝓝 (C a i j k))) ∧
        Tendsto (fun n => scaledIntegerGap (q (φ n))) atTop (𝓝 L) := by
  let S : Set Weights := Set.Icc 0 (fun _ _ _ _ => 26)
  let T : Set ℝ := Set.Icc 0 integerGapConstant
  let f : ℕ → Weights × ℝ := fun n => (scaledCentralLayers (q n) (A n),scaledIntegerGap (q n))
  have hc : IsCompact (S ×ˢ T) := (isCompact_Icc : IsCompact S).prod isCompact_Icc
  have hf : ∀ᶠ n in atTop, f n ∈ S ×ˢ T := by
    filter_upwards [hA,hq.eventually (eventually_ge_atTop (7200 : ℕ))] with n hAn hqn
    refine ⟨⟨?_,?_⟩,scaled_integer_gap_bounds (q n) hqn⟩
    · intro a i j k
      exact (scaled_central_cell_bounds (q n) (by omega) (A n) hAn a i j k).1
    · intro a i j k
      exact (scaled_central_cell_bounds (q n) (by omega) (A n) hAn a i j k).2
  obtain ⟨z,hz,φ,hφ,hlim⟩ := hc.tendsto_subseq' hf.frequently
  refine ⟨z.1,z.2,hz.2,φ,hφ,?_,?_⟩
  · intro a i j k
    have he : Continuous (fun w : Weights × ℝ => w.1 a i j k) := by fun_prop
    simpa only [Function.comp_def,f] using he.continuousAt.tendsto.comp hlim
  · simpa only [Function.comp_def,f] using continuous_snd.continuousAt.tendsto.comp hlim

end DegreeSix.Tensor
