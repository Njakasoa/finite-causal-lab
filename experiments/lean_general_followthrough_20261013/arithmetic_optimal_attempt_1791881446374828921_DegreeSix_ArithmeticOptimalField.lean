import DegreeSix.ArithmeticLinearDescent
import DegreeSix.PhysicalGlobalPB

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Arithmetic
open DegreeSix.Coupling

/-- Descent of a real stationary potential through a finite-cell Laplacian.
    The retraction is linear over the cell field, so singular Laplacians cause
    no difficulty. -/
theorem stationary_potential_descends (K : IntermediateField ℚ ℝ)
    (B : Weights) (δ p : Potential)
    (hB : ∀ l i j k, B l i j k ∈ K)
    (hδ : ∀ t i, δ t i ∈ K)
    (hp : centered p) (hs : laplace B p = δ) :
    ∃ q : Fin 3 → Labels → K,
      centered (fun t i => (q t i : ℝ)) ∧
      laplace B (fun t i => (q t i : ℝ)) = δ := by
  classical
  let ι : K →ₗ[K] ℝ := Algebra.linearMap K ℝ
  have hι : LinearMap.ker ι = ⊥ :=
    LinearMap.ker_eq_bot.mpr (FaithfulSMul.algebraMap_injective K ℝ)
  obtain ⟨π, hπ⟩ := ι.exists_leftInverse_of_injective hι
  let q : Fin 3 → Labels → K := fun t i => π (p t i)
  refine ⟨q, ?_, ?_⟩
  · intro t
    have ht := congrArg π (hp t)
    have hz : π (0 : ℝ) = 0 := map_zero π
    simp only [hz] at ht
    rw [map_sum] at ht
    exact congrArg (fun x : K => (x : ℝ)) ht
  · funext t i
    have hfix (a : ℝ) (ha : a ∈ K) : ((π a : K) : ℝ) = a := by
      let aK : K := ⟨a, ha⟩
      have h := LinearMap.congr_fun hπ aK
      have hh : π a = aK := by simpa [ι, aK] using h
      exact congrArg (fun x : K => (x : ℝ)) hh
    have hmul (a x : ℝ) (ha : a ∈ K) :
        ((π (a*x) : K) : ℝ) = a*((π x : K) : ℝ) := by
      let aK : K := ⟨a, ha⟩
      have h := π.map_smul aK x
      have hh : π (a*x) = aK * π x := by
        simpa [aK, Algebra.smul_def, smul_eq_mul] using h
      exact congrArg (fun z : K => (z : ℝ)) hh
    have hdouble (x : ℝ) : ((π (2*x) : K) : ℝ) = 2*((π x : K) : ℝ) :=
      hmul 2 x (K.natCast_mem 2)
    have hsub (x y : ℝ) : ((π (x-y) : K) : ℝ) = ((π x : K) : ℝ)-((π y : K) : ℝ) := by
      simp
    have hsum {α : Type*} [Fintype α] (f : α → ℝ) :
        ((π (∑ a, f a) : K) : ℝ) = ∑ a, ((π (f a) : K) : ℝ) := by
      simp
    have hstation := congrArg π (congrFun (congrFun hs t) i)
    have hstation' := congrArg (fun z : K => (z : ℝ)) hstation
    have hright : ((π (δ t i) : K) : ℝ) = δ t i := hfix _ (hδ t i)
    rw [hright] at hstation'
    fin_cases t
    all_goals
      simp only [laplace, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
        hsum, hmul, hdouble, hsub, q] at hstation' ⊢
      exact hstation'

end DegreeSix.Arithmetic
