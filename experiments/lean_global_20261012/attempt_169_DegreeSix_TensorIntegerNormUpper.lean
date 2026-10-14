import DegreeSix.TensorCentralResidual
import DegreeSix.QuadraticEnvelope
import DegreeSix.UniformRoundedTensor

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators Classical
open DegreeSix.Coupling

def normGapConstant (R : ℝ) : ℝ := 64*1800*16^2*48^2*47*R^2

def integerGapConstant : ℝ := normGapConstant 2880

theorem merged_central_lower (B : Weights) (hn : ∀ l i j k, 0 ≤ B l i j k)
    {a : ℝ} (hl : ∀ l i j k, allowed l i j k → a ≤ B l i j k)
    (e : Cell) (hc : centralCell e) : a ≤ mergedTensor B e := by
  have he (l : Fin 2) : B l e.1 e.2.1 e.2.2 ≤ mergedTensor B e :=
    Finset.single_le_sum (fun k _ => hn k _ _ _) (Finset.mem_univ l)
  rcases (central_cell_iff e).mp hc with h0 | h1
  · exact (hl 0 _ _ _ h0).trans (he 0)
  · exact (hl 1 _ _ _ h1).trans (he 1)

/-- Uniform upper norm estimate for any central balanced tensor with the
    explicit positivity and bounded-degree-error hypotheses. -/
theorem central_norm_gap_upper (q : ℕ) (hq : 6 ≤ q) (B : Weights)
    (hn : ∀ l i j k, 0 ≤ B l i j k)
    (hs : ∀ l i j k, ¬allowed l i j k → B l i j k=0)
    (htotal : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=(q : ℝ)+highIndicator r i)
    (hl : ∀ l i j k, allowed l i j k → (q : ℝ)/7200 ≤ B l i j k)
    {R : ℝ} (hR : 0 ≤ R)
    (hd : ∀ r i, |Coupling.margin B 0 r i-relaxedDegree q r i| ≤ R) :
    norm (mergedTensor B) ≤ relaxedMinimum q+normGapConstant R/(q : ℝ)^3 := by
  have hqp : 0 < (q : ℝ) := by exact_mod_cast (show 0<q by omega)
  have ht := scalar_parameter_small_bounds q hq
  have hspec := scalar_parameter_spec q hq
  have hg : ∀ r i, |centralResidual q (scalarParameter q) B r i| ≤ 2*R/(3*(q : ℝ)) :=
    central_residual_bound hqp ht.1 (by linarith [ht.2])
      (by linarith [hspec.2.1]) hR B hd
  have hnorm := norm_le_curved_tangent (A := mergedTensor B)
    (normalizedReference (scalarParameter q)) (centralResidual q (scalarParameter q) B)
    (scalarQuotient q (scalarParameter q)) (2*R/(3*(q : ℝ)))
    (((q : ℝ)/7200)/83165184) (by positivity) hg
    (by
      intro p hp
      have h := global_curvature_manuscript_constant (merged_nonnegative hn)
        (show 0 ≤ (q : ℝ)/7200 by positivity) ht.1 ht.2 (merged_central_lower B hn hl) hp
      rw [central_tangent_exact q B hs htotal ht.1 hspec.2.2 hp] at h
      exact h)
  have hc : 48*(2*R/(3*(q : ℝ)))^2/(4*(((q : ℝ)/7200)/83165184))=
      normGapConstant R/(q : ℝ)^3 := by
    unfold normGapConstant
    field_simp
    <;> ring
  rw [hc] at hnorm
  change norm (mergedTensor B) ≤ scalarReference q+normGapConstant R/(q : ℝ)^3 at hnorm
  rw [← relaxed_minimum_eq_scalar q hq] at hnorm
  exact hnorm

theorem integer_gap_constant_value : integerGapConstant=26488523603312640000 := by
  norm_num [integerGapConstant,normGapConstant]

/-- Actual universal q^-3 gap bound, for every natural q≥7200. The integer
    competitor, its mass, margins, central positivity and degree errors are
    constructed by the rounding theorem, not assumed as an existence axiom. -/
theorem integer_norm_gap_upper (q : ℕ) (hq : 7200 ≤ q) :
    0 ≤ integerMinimum q-relaxedMinimum q ∧
      integerMinimum q-relaxedMinimum q ≤ integerGapConstant/(q : ℝ)^3 := by
  obtain ⟨A,hA,B,he,_,hn,hs,htotal,hl,_,hd⟩ := exists_uniform_rounded_tensor q hq
  have hnorm := central_norm_gap_upper q (by omega) B hn hs htotal hl
    (show (0 : ℝ) ≤ 2880 by norm_num) (fun r i => (hd r i).le)
  have hmin := integer_minimum_le q hA
  rw [he] at hmin
  exact ⟨sub_nonneg.mpr (relaxed_le_integer q),by
    change integerMinimum q-relaxedMinimum q ≤ normGapConstant 2880/(q : ℝ)^3
    linarith⟩

end DegreeSix.Tensor
