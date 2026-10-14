import DegreeSix.FiniteFirstLayerProfiles
import Mathlib.Order.Filter.AtTopBot.Basic

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open DegreeSix.Coupling Filter

/-- A finite eventual profile family yields an actual strictly increasing
    subsequence with one exactly fixed profile, not just a limit profile. -/
theorem finite_profile_constant_subsequence {α : Type*} (F : Set α) (hF : F.Finite)
    (f : ℕ → α) (hf : ∀ᶠ n in atTop, f n ∈ F) :
    ∃ δ ∈ F, ∃ φ : ℕ → ℕ, StrictMono φ ∧ ∀ n, f (φ n)=δ := by
  have hh : ∃ᶠ n in atTop, ∃ δ ∈ F, f n=δ := by
    apply hf.frequently.mono
    intro n hn
    exact ⟨f n,hn,rfl⟩
  obtain ⟨δ,hδ,hhδ⟩ := hF.frequently_exists.mp hh
  obtain ⟨φ,hφ,he⟩ := extraction_of_frequently_atTop hhδ
  exact ⟨δ,hδ,φ,hφ,he⟩

end DegreeSix.Tensor
