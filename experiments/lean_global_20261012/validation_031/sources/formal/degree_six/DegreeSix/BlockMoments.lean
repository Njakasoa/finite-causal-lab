import DegreeSix.D6CanonicalQuotient

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Balancing
open scoped BigOperators

variable {I C S : Type*} [Fintype I]

theorem block_moment_indicator [DecidableEq S] (g : Fin 3 → I → S)
    (D : (Fin 3 × I) → ℝ) (t : Fin 3) (s : S) :
    (∑ r, D r*(if (r.1,g r.1 r.2)=(t,s) then (1 : ℝ) else 0))=
      ∑ i ∈ Partitions.fiber (g t) s, D (t,i) := by
  rw [Fintype.sum_prod_type]
  calc
    _ = ∑ r : Fin 3, if r=t then (∑ i, if g r i=s then D (r,i) else 0) else 0 := by
      apply Finset.sum_congr rfl
      intro r _
      by_cases hr : r=t
      · subst r
        simp [Prod.mk.injEq,mul_ite]
      · simp [Prod.mk.injEq,hr]
    _ = ∑ i, if g t i=s then D (t,i) else 0 := by simp
    _ = _ := by rw [Partitions.fiber,Finset.sum_filter]

omit [Fintype I] in
theorem population_side_moment [Fintype C] [DecidableEq S] (side : C → S)
    (d : C → ℕ) (n : Populations.Population C) (t : Fin 3) (s : S) :
    (∑ r, ∑ c, n r c*(d c : ℝ)*(if (r,side c)=(t,s) then (1 : ℝ) else 0))=
      Populations.moment (fun c => if side c=s then (d c : ℝ) else 0) n t := by
  rw [← Fintype.sum_prod_type (fun r : Fin 3 × C =>
    n r.1 r.2*(d r.2 : ℝ)*(if (r.1,side r.2)=(t,s) then (1 : ℝ) else 0))]
  rw [block_moment_indicator (fun _ c => side c) (fun r => n r.1 r.2*(d r.2 : ℝ)) t s]
  simp only [Partitions.fiber,Finset.sum_filter,Populations.moment,mul_ite,mul_zero]

theorem count_composition [Fintype C] [DecidableEq C] [DecidableEq S]
    (g : I → C) (side : C → S) (s : S) :
    Partitions.count (fun i => side (g i)) s=
      ∑ c, Partitions.count g c*(if side c=s then (1 : ℝ) else 0) := by
  rw [Partitions.sum_counts,Partitions.count_eq_indicator]

theorem cloned_side_count [Fintype C] [DecidableEq C] [DecidableEq S]
    (g : Fin 3 → I → C) (side : C → S) (n : Populations.Population C) (s : ℕ)
    (hg : ∀ t c, Partitions.count (g t) c=(s : ℝ)*n t c) (t : Fin 3) (b : S) :
    Partitions.count (fun i => side (g t i)) b=
      (s : ℝ)*Populations.moment (fun c => if side c=b then (1 : ℝ) else 0) n t := by
  rw [count_composition]
  simp only [hg,Populations.moment,mul_assoc,← Finset.mul_sum]

omit [Fintype I] in
theorem degree_moment_split [Fintype C] (side : C → Fin 2) (d : C → ℕ)
    (n : Populations.Population C) (t : Fin 3) :
    Populations.moment (fun c => (d c : ℝ)) n t=
      Populations.moment (fun c => if side c=0 then (d c : ℝ) else 0) n t+
        Populations.moment (fun c => if side c=1 then (d c : ℝ) else 0) n t := by
  unfold Populations.moment
  rw [← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro c _
  rcases side_cases (side c) with hc | hc <;> simp [hc]

end DegreeSix.Balancing
