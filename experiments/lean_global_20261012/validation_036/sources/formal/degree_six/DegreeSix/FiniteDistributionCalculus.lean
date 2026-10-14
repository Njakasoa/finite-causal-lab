import DegreeSix.CausalD6Contract

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators
universe u v w z
variable {α : Type u} {β : Type v} {γ : Type w} {δ : Type z}
variable [Fintype α] [Fintype β] [Fintype γ] [Fintype δ]

theorem bind_congr (d : Distribution α) {k h : α → Distribution β}
    (he : ∀ a, k a=h a) : bind d k=bind d h := by
  exact congrArg (bind d) (funext he)

theorem bind_constant (d : Distribution α) (e : Distribution β) :
    bind d (fun _ => e)=e := by
  apply distribution_ext
  intro b
  simp only [bind,← Finset.sum_mul,d.normalized,one_mul]

theorem bind_map (f : α → β) (d : Distribution α) (k : β → Distribution γ) :
    bind (map f d) k=bind d (fun a => k (f a)) := by
  simp only [map,bind_assoc,pure_bind]

theorem map_bind (f : β → γ) (d : Distribution α) (k : α → Distribution β) :
    map f (bind d k)=bind d (fun a => map f (k a)) :=
  bind_assoc d k (fun b => pure (f b))

theorem map_composition (f : α → β) (g : β → γ) (d : Distribution α) :
    map g (map f d)=map (g ∘ f) d := by
  exact bind_map f d (fun b => pure (g b))

theorem map_identity (d : Distribution α) : map id d=d := bind_pure d

/-- Two independent draws can be interchanged, even when the continuation
    uses both values. No conditional independence is assumed implicitly. -/
theorem bind_commute (d : Distribution α) (e : Distribution β)
    (k : α → β → Distribution γ) :
    bind d (fun a => bind e (fun b => k a b))=
      bind e (fun b => bind d (fun a => k a b)) := by
  apply distribution_ext
  intro c
  simp only [bind,Finset.mul_sum]
  rw [Finset.sum_comm]
  apply Finset.sum_congr rfl
  intro b _
  apply Finset.sum_congr rfl
  intro a _
  ring

/-- A marginal identity may be used under any finite continuation. -/
theorem bind_evaluation_of_marginal (d : Distribution α) (f : α → β)
    (e : Distribution β) (he : map f d=e) (k : β → Distribution γ) :
    bind d (fun a => k (f a))=bind e k := by
  rw [← bind_map,he]

end DegreeSix.Causal
