import Mathlib.Topology.Sequences
import Mathlib.Topology.Instances.Real.Lemmas
import Mathlib.Topology.Order.Compact
import Mathlib.Data.EReal.Basic
import Mathlib.Tactic.Linarith

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.GeneralTensor
open scoped Topology Classical
open Filter

/-- If every finite cluster of a sequence in an eventual compact interval
lies strictly above a threshold, then the whole sequence is eventually
above that threshold. A hypothetical unbounded set of bad indices produces
a strictly increasing bad subsequence and then a compact cluster. -/
theorem bounded_cluster_eventual_ge_of_lt
    (f : ℕ → ℝ) (C a : ℝ)
    (hbound : ∀ᶠ n in atTop, f n ∈ Set.Icc (0 : ℝ) C)
    (hcluster : ∀ (L : ℝ) (φ : ℕ → ℕ), StrictMono φ →
      Tendsto (fun n => f (φ n)) atTop (𝓝 L) → a < L) :
    ∀ᶠ n in atTop, a ≤ f n := by
  by_contra h
  have hbad : ∃ᶠ n in atTop, f n < a := by
    change ¬∀ᶠ n in atTop, ¬f n < a
    simpa only [not_lt] using h
  obtain ⟨φ, hφ, hφbad⟩ := extraction_of_frequently_atTop hbad
  have hboundφ : ∀ᶠ n in atTop, f (φ n) ∈ Set.Icc (0 : ℝ) C :=
    hφ.tendsto_atTop.eventually hbound
  obtain ⟨L, _hL, ψ, hψ, hlim⟩ :=
    (isCompact_Icc : IsCompact (Set.Icc (0 : ℝ) C)).tendsto_subseq'
      hboundφ.frequently
  let χ : ℕ → ℕ := φ ∘ ψ
  have hχ : StrictMono χ := hφ.comp hψ
  have hlimχ : Tendsto (fun n => f (χ n)) atTop (𝓝 L) := by
    simpa only [Function.comp_def, χ] using hlim
  have hle : L ≤ a :=
    le_of_tendsto hlimχ
      (Filter.Eventually.of_forall (fun n => le_of_lt (hφbad (ψ n))))
  exact (not_lt_of_ge hle) (hcluster L χ hχ hlimχ)

/-- A uniform lower bound on every finite cluster gives the expected
epsilon form of the global eventual lower bound. The cluster is constructed
inside the proof; it is not a premise of the conclusion. -/
theorem bounded_cluster_eventual_lower
    (f : ℕ → ℝ) (C R : ℝ)
    (hbound : ∀ᶠ n in atTop, f n ∈ Set.Icc (0 : ℝ) C)
    (hcluster : ∀ (L : ℝ) (φ : ℕ → ℕ), StrictMono φ →
      Tendsto (fun n => f (φ n)) atTop (𝓝 L) → R ≤ L)
    (ε : ℝ) (hε : 0 < ε) :
    ∀ᶠ n in atTop, R - ε ≤ f n := by
  apply bounded_cluster_eventual_ge_of_lt f C (R - ε) hbound
  intro L φ hφ hlim
  have hR := hcluster L φ hφ hlim
  linarith

/-- Extended-energy threshold form. It remains valid when `E = ⊤`:
every finite threshold below the energy is eventually below the bounded
sequence, so such an energy is incompatible with a finite compact cluster. -/
theorem bounded_cluster_ereal_eventual_lower
    (f : ℕ → ℝ) (C : ℝ) (E : EReal)
    (hbound : ∀ᶠ n in atTop, f n ∈ Set.Icc (0 : ℝ) C)
    (hcluster : ∀ (L : ℝ) (φ : ℕ → ℕ), StrictMono φ →
      Tendsto (fun n => f (φ n)) atTop (𝓝 L) → E ≤ (L : EReal))
    (b : ℝ) (hb : (b : EReal) < E) :
    ∀ᶠ n in atTop, b ≤ f n := by
  apply bounded_cluster_eventual_ge_of_lt f C b hbound
  intro L φ hφ hlim
  exact EReal.coe_lt_coe_iff.mp (lt_of_lt_of_le hb (hcluster L φ hφ hlim))

end DegreeSix.GeneralTensor
