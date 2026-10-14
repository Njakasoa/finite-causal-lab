import DegreeSix.ArithmeticLinearDescent
import DegreeSix.PhysicalGlobalPB
import DegreeSix.ArithmeticFiniteEnergy
import DegreeSix.ArithmeticCPCharges
import DegreeSix.GeneralPBGeneral
import Mathlib.Analysis.InnerProductSpace.Projection.FiniteDimensional

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Arithmetic
open DegreeSix.Coupling

private theorem total_laplace_zero (B : Weights) (p : Potential) :
    total (fun l i j k => B l i j k * (2*p 0 i-p 1 j-p 2 k)) =
      2*(∑ l, ∑ i, margin B l 0 i*p 0 i) -
      (∑ l, ∑ j, margin B l 1 j*p 1 j) -
      (∑ l, ∑ k, margin B l 2 k*p 2 k) := by
  calc
    _ = 2*total (fun l i j k => B l i j k*p 0 i) -
        total (fun l i j k => B l i j k*p 1 j) -
        total (fun l i j k => B l i j k*p 2 k) := by
      rw [← total_smul, ← total_sub, ← total_sub]
      congr 1
      funext l i j k
      ring
    _ = _ := by rw [first_moment, second_moment, third_moment]

private theorem total_laplace_zero_of_feasible (B : Weights) (hB : Feasible B)
    (p : Potential) (hp : centered p) :
    total (fun l i j k => B l i j k * (2*p 0 i-p 1 j-p 2 k)) = 0 := by
  rw [total_laplace_zero]
  have hm (t : Fin 3) :
      (∑ l, ∑ i, margin B l t i*p t i) = 0 := by
    rw [Fin.sum_univ_two]
    simp only [← Finset.sum_add_distrib]
    simp [← add_mul, total_margins hB, hp t]
  rw [hm 0, hm 1, hm 2]
  ring

private theorem total_laplace_one_of_feasible (B : Weights) (hB : Feasible B)
    (p : Potential) (hp : centered p) :
    total (fun l i j k => B l i j k * (2*p 1 j-p 0 i-p 2 k)) = 0 := by
  have hdecomp :
      total (fun l i j k => B l i j k * (2*p 1 j-p 0 i-p 2 k)) =
        2*total (fun l i j k => B l i j k*p 1 j) -
        total (fun l i j k => B l i j k*p 0 i) -
        total (fun l i j k => B l i j k*p 2 k) := by
    rw [← total_smul, ← total_sub, ← total_sub]
    congr 1
    funext l i j k
    ring
  rw [hdecomp,first_moment,second_moment,third_moment]
  have hm (t : Fin 3) :
      (∑ l, ∑ i, margin B l t i*p t i) = 0 := by
    rw [Fin.sum_univ_two]
    simp only [← Finset.sum_add_distrib]
    simp [← add_mul, total_margins hB, hp t]
  rw [hm 0, hm 1, hm 2]
  ring

private theorem total_laplace_two_of_feasible (B : Weights) (hB : Feasible B)
    (p : Potential) (hp : centered p) :
    total (fun l i j k => B l i j k * (2*p 2 k-p 0 i-p 1 j)) = 0 := by
  have hdecomp :
      total (fun l i j k => B l i j k * (2*p 2 k-p 0 i-p 1 j)) =
        2*total (fun l i j k => B l i j k*p 2 k) -
        total (fun l i j k => B l i j k*p 0 i) -
        total (fun l i j k => B l i j k*p 1 j) := by
    rw [← total_smul, ← total_sub, ← total_sub]
    congr 1
    funext l i j k
    ring
  rw [hdecomp,first_moment,second_moment,third_moment]
  have hm (t : Fin 3) :
      (∑ l, ∑ i, margin B l t i*p t i) = 0 := by
    rw [Fin.sum_univ_two]
    simp only [← Finset.sum_add_distrib]
    simp [← add_mul, total_margins hB, hp t]
  rw [hm 0, hm 1, hm 2]
  ring

private theorem laplace_centered_of_feasible (B : Weights) (hB : Feasible B)
    (p : Potential) (hp : centered p) : centered (laplace B p) := by
  intro t
  fin_cases t
  · change (∑ i, ∑ l, ∑ j, ∑ k,
        B l i j k * (2*p 0 i-p 1 j-p 2 k)) = 0
    rw [Finset.sum_comm]
    exact total_laplace_zero_of_feasible B hB p hp
  · change (∑ i, ∑ l, ∑ j, ∑ k,
        B l j i k * (2*p 1 i-p 0 j-p 2 k)) = 0
    rw [Finset.sum_comm]
    have hswap :
        (∑ l, ∑ i, ∑ j, ∑ k,
          B l j i k * (2*p 1 i-p 0 j-p 2 k)) =
        (∑ l, ∑ j, ∑ i, ∑ k,
          B l j i k * (2*p 1 i-p 0 j-p 2 k)) := by
      apply Finset.sum_congr rfl
      intro l _
      exact Finset.sum_comm
    rw [hswap]
    simpa only [total] using total_laplace_one_of_feasible B hB p hp
  · change (∑ i, ∑ l, ∑ j, ∑ k,
        B l j k i * (2*p 2 i-p 0 j-p 1 k)) = 0
    rw [Finset.sum_comm]
    have hswap :
        (∑ l, ∑ i, ∑ j, ∑ k,
          B l j k i * (2*p 2 i-p 0 j-p 1 k)) =
        (∑ l, ∑ j, ∑ k, ∑ i,
          B l j k i * (2*p 2 i-p 0 j-p 1 k)) := by
      apply Finset.sum_congr rfl
      intro l _
      calc
        _ = ∑ j, ∑ i, ∑ k,
            B l j k i * (2*p 2 i-p 0 j-p 1 k) := Finset.sum_comm
        _ = _ := by
          apply Finset.sum_congr rfl
          intro j _
          exact Finset.sum_comm
    rw [hswap]
    simpa only [total] using total_laplace_two_of_feasible B hB p hp

private abbrev Vertex := Fin 3 × Labels
private abbrev PotentialE := EuclideanSpace ℝ Vertex

private def fromEuclidean (x : PotentialE) : Potential := fun t i => x (t,i)

private def centeredSubspace : Submodule ℝ PotentialE where
  carrier := {x | centered (fromEuclidean x)}
  zero_mem' := by simp [centered,fromEuclidean]
  add_mem' := by
    intro x y hx hy t
    simp only [centered,fromEuclidean] at hx hy ⊢
    simp only [PiLp.add_apply, Finset.sum_add_distrib, hx t, hy t, add_zero]
  smul_mem' := by
    intro a x hx t
    simp only [centered,fromEuclidean] at hx ⊢
    simp [PiLp.smul_apply, ← Finset.mul_sum, hx t]

private def toEuclidean (p : Potential) : PotentialE :=
  WithLp.toLp 2 (fun e => p e.1 e.2)

private theorem from_toEuclidean (p : Potential) :
    fromEuclidean (toEuclidean p) = p := by
  funext t i
  rfl

private theorem to_fromEuclidean (x : PotentialE) :
    toEuclidean (fromEuclidean x) = x := by
  ext e
  rfl

private theorem toEuclidean_mem_centered (p : Potential) (hp : centered p) :
    toEuclidean p ∈ centeredSubspace := by
  change centered (fromEuclidean (toEuclidean p))
  rwa [from_toEuclidean]

private def laplaceLinear (B : Weights) : Potential →ₗ[ℝ] Potential where
  toFun := laplace B
  map_add' := by
    intro p q
    funext t i
    fin_cases t
    · change (∑ l, ∑ j, ∑ k,
          B l i j k * (2*(p 0 i+q 0 i)-(p 1 j+q 1 j)-(p 2 k+q 2 k))) =
          (∑ l, ∑ j, ∑ k, B l i j k*(2*p 0 i-p 1 j-p 2 k)) +
          (∑ l, ∑ j, ∑ k, B l i j k*(2*q 0 i-q 1 j-q 2 k))
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro l _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro j _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro k _
      ring
    · change (∑ l, ∑ j, ∑ k,
          B l j i k * (2*(p 1 i+q 1 i)-(p 0 j+q 0 j)-(p 2 k+q 2 k))) =
          (∑ l, ∑ j, ∑ k, B l j i k*(2*p 1 i-p 0 j-p 2 k)) +
          (∑ l, ∑ j, ∑ k, B l j i k*(2*q 1 i-q 0 j-q 2 k))
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro l _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro j _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro k _
      ring
    · change (∑ l, ∑ j, ∑ k,
          B l j k i * (2*(p 2 i+q 2 i)-(p 0 j+q 0 j)-(p 1 k+q 1 k))) =
          (∑ l, ∑ j, ∑ k, B l j k i*(2*p 2 i-p 0 j-p 1 k)) +
          (∑ l, ∑ j, ∑ k, B l j k i*(2*q 2 i-q 0 j-q 1 k))
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro l _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro j _
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl; intro k _
      ring
  map_smul' := by
    intro a p
    funext t i
    fin_cases t
    · change (∑ l, ∑ j, ∑ k,
          B l i j k*(2*(a*p 0 i)-a*p 1 j-a*p 2 k)) =
          a*(∑ l, ∑ j, ∑ k, B l i j k*(2*p 0 i-p 1 j-p 2 k))
      simp only [Finset.mul_sum]
      apply Finset.sum_congr rfl; intro l _
      apply Finset.sum_congr rfl; intro j _
      apply Finset.sum_congr rfl; intro k _
      ring
    · change (∑ l, ∑ j, ∑ k,
          B l j i k*(2*(a*p 1 i)-a*p 0 j-a*p 2 k)) =
          a*(∑ l, ∑ j, ∑ k, B l j i k*(2*p 1 i-p 0 j-p 2 k))
      simp only [Finset.mul_sum]
      apply Finset.sum_congr rfl; intro l _
      apply Finset.sum_congr rfl; intro j _
      apply Finset.sum_congr rfl; intro k _
      ring
    · change (∑ l, ∑ j, ∑ k,
          B l j k i*(2*(a*p 2 i)-a*p 0 j-a*p 1 k)) =
          a*(∑ l, ∑ j, ∑ k, B l j k i*(2*p 2 i-p 0 j-p 1 k))
      simp only [Finset.mul_sum]
      apply Finset.sum_congr rfl; intro l _
      apply Finset.sum_congr rfl; intro j _
      apply Finset.sum_congr rfl; intro k _
      ring

private def fromEuclideanLinear : PotentialE →ₗ[ℝ] Potential where
  toFun := fromEuclidean
  map_add' := by intro x y; rfl
  map_smul' := by intro a x; rfl

private def toEuclideanLinear : Potential →ₗ[ℝ] PotentialE where
  toFun := toEuclidean
  map_add' := by intro p q; ext e; rfl
  map_smul' := by intro a p; ext e; rfl

private def laplaceEuclidean (B : Weights) : PotentialE →ₗ[ℝ] PotentialE :=
  toEuclideanLinear.comp ((laplaceLinear B).comp fromEuclideanLinear)

private theorem laplaceEuclidean_apply (B : Weights) (x : PotentialE) :
    laplaceEuclidean B x = toEuclidean (laplace B (fromEuclidean x)) := rfl

private def laplaceCentered (B : Weights) (hB : Feasible B) :
    centeredSubspace →ₗ[ℝ] centeredSubspace :=
  (laplaceEuclidean B |>.comp centeredSubspace.subtype).codRestrict centeredSubspace (by
    intro x
    change toEuclidean (laplace B (fromEuclidean x.val)) ∈ centeredSubspace
    exact toEuclidean_mem_centered _
      (laplace_centered_of_feasible B hB _ x.property))

private theorem euclidean_inner_eq_dot (x y : PotentialE) :
    inner ℝ x y = dot (fromEuclidean x) (fromEuclidean y) := by
  change (∑ e : Vertex, y e*x e) =
    ∑ t : Fin 3, ∑ i : Labels, x (t,i)*y (t,i)
  rw [← Finset.univ_product_univ, Finset.sum_product]
  simp [mul_comm]

private theorem bilinear_symmetric (B : Weights) (p q : Potential) :
    bilinear B p q = bilinear B q p := by
  unfold bilinear total
  apply Finset.sum_congr rfl
  intro l _
  apply Finset.sum_congr rfl
  intro i _
  apply Finset.sum_congr rfl
  intro j _
  apply Finset.sum_congr rfl
  intro k _
  ring

private theorem laplaceCentered_symmetric (B : Weights) (hB : Feasible B) :
    (laplaceCentered B hB).IsSymmetric := by
  intro x y
  have hx : fromEuclidean (laplaceCentered B hB x).val =
      laplace B (fromEuclidean x.val) := by
    exact from_toEuclidean _
  have hy : fromEuclidean (laplaceCentered B hB y).val =
      laplace B (fromEuclidean y.val) := by
    exact from_toEuclidean _
  change inner ℝ (laplaceCentered B hB x).val y.val =
    inner ℝ x.val (laplaceCentered B hB y).val
  rw [euclidean_inner_eq_dot,euclidean_inner_eq_dot,hx,hy]
  rw [← bilinear_laplace]
  rw [bilinear_symmetric]
  rw [bilinear_laplace]
  simp [dot, mul_comm]

private theorem dual_eq_objective (B : Weights) (hB : Feasible B)
    (δ : Potential) (hδ : centered δ) (x : centeredSubspace) :
    quadraticDual (laplaceCentered B hB)
      (⟨toEuclidean δ, toEuclidean_mem_centered δ hδ⟩ : centeredSubspace) x =
      objective B δ (fromEuclidean x.val) := by
  unfold quadraticDual objective
  change 2*inner ℝ (toEuclidean δ) x.val -
      inner ℝ (laplaceCentered B hB x).val x.val = _
  rw [euclidean_inner_eq_dot, euclidean_inner_eq_dot, from_toEuclidean]
  have hx : fromEuclidean (laplaceCentered B hB x).val =
      laplace B (fromEuclidean x.val) := from_toEuclidean _
  rw [hx, quadratic, bilinear_laplace]

theorem finite_energy_has_stationary_potential (B : Weights) (δ : Potential)
    (hB : Feasible B) (hδ : centered δ)
    (hfinite : Coupling.energy B δ ≠ ⊤) :
    ∃ p : Potential, centered p ∧ laplace B p = δ := by
  let L := laplaceCentered B hB
  let b : centeredSubspace :=
    ⟨toEuclidean δ, toEuclidean_mem_centered δ hδ⟩
  have hbot : Coupling.energy B δ ≠ ⊥ := by
    exact ne_of_gt (lt_of_lt_of_le (EReal.bot_lt_coe 0) (energy_nonneg B δ))
  have he := EReal.coe_toReal hfinite hbot
  have hbound : EnergyBound B δ (Coupling.energy B δ).toReal :=
    (bound_iff_energy_le B δ _).mpr (le_of_eq he.symm)
  have hdual : ∀ x : centeredSubspace,
      quadraticDual L b x ≤ (Coupling.energy B δ).toReal := by
    intro x
    rw [dual_eq_objective B hB δ hδ x]
    exact hbound (fromEuclidean x.val) x.property
  obtain ⟨x,hx⟩ := bounded_quadratic_compatible L b
    (Coupling.energy B δ).toReal (laplaceCentered_symmetric B hB) hdual
  refine ⟨fromEuclidean x.val,x.property,?_⟩
  have hval := congrArg Subtype.val hx
  have hcoord := congrArg fromEuclidean hval
  change fromEuclidean (toEuclidean (laplace B (fromEuclidean x.val))) = δ at hcoord
  simpa only [from_toEuclidean] using hcoord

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
    have hsum {α : Type} [Fintype α] (f : α → ℝ) :
        ((π (∑ a, f a) : K) : ℝ) = ∑ a, ((π (f a) : K) : ℝ) := by
      simp
    have hstation := congrArg π (congrFun (congrFun hs t) i)
    have hstation' := congrArg (fun z : K => (z : ℝ)) hstation
    have hright : ((π (δ t i) : K) : ℝ) = δ t i := hfix _ (hδ t i)
    rw [hright] at hstation'
    fin_cases t <;>
      simpa [laplace, hsum, hmul, hB, hdouble, hsub, q] using hstation'

/-- The value of a finite stationary energy lies in the field generated by
    the cell coefficients and the charge. No positive-rank assumption occurs. -/
theorem stationary_energy_mem_field (K : IntermediateField ℚ ℝ)
    (B : Weights) (δ p : Potential)
    (hBnonneg : ∀ l i j k, 0 ≤ B l i j k)
    (hB : ∀ l i j k, B l i j k ∈ K)
    (hδ : ∀ t i, δ t i ∈ K)
    (hp : centered p) (hs : laplace B p = δ) :
    dot δ p ∈ K := by
  obtain ⟨q, hqcenter, hqstation⟩ :=
    stationary_potential_descends K B δ p hB hδ hp hs
  have he : (dot δ p : EReal) =
      (dot δ (fun t i => (q t i : ℝ)) : EReal) := by
    exact (stationary_energy hBnonneg hs hp).symm.trans
      (stationary_energy hBnonneg hqstation hqcenter)
  have he' : dot δ p = dot δ (fun t i => (q t i : ℝ)) :=
    EReal.coe_injective he
  rw [he']
  unfold dot
  apply K.sum_mem
  intro t _
  apply K.sum_mem
  intro i _
  exact K.mul_mem (hδ t i) (q t i).property

/-- Exact optimal-energy equality yields the needed field membership from
    a real stationary potential, without assuming it as a premise. -/
theorem pencil_energy_mem_field_of_stationary (K : IntermediateField ℚ ℝ)
    (B : Weights) (δ p : Potential) (θ : ℝ)
    (hBnonneg : ∀ l i j k, 0 ≤ B l i j k)
    (hB : ∀ l i j k, B l i j k ∈ K)
    (hδ : ∀ t i, δ t i ∈ K)
    (hp : centered p) (hs : laplace B p = δ)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    pencilEnergy θ ∈ K := by
  have hv : pencilEnergy θ = dot δ p :=
    EReal.coe_injective (hoptimal.symm.trans (stationary_energy hBnonneg hs hp))
  rw [hv]
  exact stationary_energy_mem_field K B δ p hBnonneg hB hδ hp hs

/-- Once the optimum is known to have degree six, its cell field has degree
    divisible by six. The real stationarity premise will be discharged by
    the finite-energy compatibility bridge. -/
theorem degree_six_dvd_optimal_field_of_stationary
    (K : IntermediateField ℚ ℝ) [FiniteDimensional ℚ K]
    (B : Weights) (δ p : Potential) (θ : ℝ)
    (hθ : thetaPoly.aeval θ = 0)
    (hBnonneg : ∀ l i j k, 0 ≤ B l i j k)
    (hB : ∀ l i j k, B l i j k ∈ K)
    (hδ : ∀ t i, δ t i ∈ K)
    (hp : centered p) (hs : laplace B p = δ)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    6 ∣ Module.finrank ℚ K := by
  exact pencil_energy_containing_field_degree K hθ
    (pencil_energy_mem_field_of_stationary K B δ p θ hBnonneg hB hδ hp hs hoptimal)

/-- A finite optimal physical coupling forces its optimal value into any
    intermediate field containing its cells. Rationality of the charge is
    explicit and implies field membership without a separate hypothesis. -/
theorem pencil_energy_mem_field_of_finite_optimal
    (K : IntermediateField ℚ ℝ) (B : Weights) (δ : Potential) (θ : ℝ)
    (hB : Feasible B)
    (hBfield : ∀ l i j k, B l i j k ∈ K)
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    pencilEnergy θ ∈ K := by
  have hfinite : Coupling.energy B δ ≠ ⊤ := by
    rw [hoptimal]
    exact EReal.coe_ne_top _
  obtain ⟨p,hp,hs⟩ := finite_energy_has_stationary_potential B δ hB hδcenter hfinite
  have hδfield : ∀ t i, δ t i ∈ K := by
    intro t i
    obtain ⟨a,ha⟩ := hδrat t i
    rw [← ha]
    exact K.algebraMap_mem a
  exact pencil_energy_mem_field_of_stationary K B δ p θ hB.1 hBfield hδfield
    hp hs hoptimal

theorem degree_six_dvd_optimal_coupling_field
    (K : IntermediateField ℚ ℝ) [FiniteDimensional ℚ K]
    (B : Weights) (δ : Potential) (θ : ℝ)
    (hθ : thetaPoly.aeval θ = 0)
    (hB : Feasible B)
    (hBfield : ∀ l i j k, B l i j k ∈ K)
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    6 ∣ Module.finrank ℚ K := by
  exact pencil_energy_containing_field_degree K hθ
    (pencil_energy_mem_field_of_finite_optimal K B δ θ hB hBfield hδcenter
      hδrat hoptimal)

/-- A coupling attaining the D6 degree-six optimum cannot have all cells
    rational. The profile charge may be any rational centered charge. -/
theorem optimal_coupling_has_irrational_cell
    (B : Weights) (δ : Potential) (θ : ℝ)
    (hθ : thetaPoly.aeval θ = 0)
    (hB : Feasible B)
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    ∃ l i j k, ¬∃ a : ℚ, (a : ℝ) = B l i j k := by
  by_contra hn
  push Not at hn
  have hBfield : ∀ l i j k, B l i j k ∈ (⊥ : IntermediateField ℚ ℝ) := by
    intro l i j k
    obtain ⟨a,ha⟩ := hn l i j k
    rw [←ha]
    exact IntermediateField.algebraMap_mem _ a
  have hmem := pencil_energy_mem_field_of_finite_optimal
    (⊥ : IntermediateField ℚ ℝ) B δ θ hB hBfield hδcenter hδrat hoptimal
  obtain ⟨a,ha⟩ := IntermediateField.mem_bot.mp hmem
  exact (pencil_energy_irrational hθ).ne_rat a ha.symm

/-- A genuine CP tensor seed gives the rational centered charges used above.
    The row type counts and finite-q threshold are explicit. -/
theorem pencil_energy_mem_field_of_cp_seed
    (K : IntermediateField ℚ ℝ) (B : Weights) (δ : Potential) (θ : ℝ)
    (q : ℕ) (side : Fin 3 → Labels → Fin 2)
    (hside : ∀ t, (∑ i, (side t i).val) = 10)
    (hq : 96 ≤ q)
    (hseed : DegreeSix.GeneralCP.IGProfileFeasible 16 3 10 q side δ)
    (hB : Feasible B)
    (hBfield : ∀ l i j k, B l i j k ∈ K)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    pencilEnergy θ ∈ K := by
  have hδcenter : centered δ := by
    have h := (DegreeSix.GeneralCP.ig_profile_feasible_iff_of_large
      (by decide : 2 ≤ 16) (by decide : 2 ≤ 3) (by decide : 0 < 10)
      (by decide : 10 < 16) hq side hside δ).mp hseed
    exact h.2.1
  exact pencil_energy_mem_field_of_finite_optimal K B δ θ hB hBfield hδcenter
    (cp_seed_charge_rational hseed) hoptimal

private abbrev CellIndex := Fin 2 × Labels × Labels × Labels

/-- The field of all labeled, layer-resolved coupling cells. -/
def couplingCellField (B : Weights) : IntermediateField ℚ ℝ :=
  IntermediateField.adjoin ℚ
    (Set.range (fun e : CellIndex => B e.1 e.2.1 e.2.2.1 e.2.2.2))

theorem coupling_cell_mem_field (B : Weights) (l : Fin 2) (i j k : Labels) :
    B l i j k ∈ couplingCellField B := by
  unfold couplingCellField
  exact IntermediateField.subset_adjoin ℚ _ ⟨(l,i,j,k),rfl⟩

theorem coupling_cell_field_finite (B : Weights)
    (halg : ∀ l i j k, IsAlgebraic ℚ (B l i j k)) :
    FiniteDimensional ℚ (couplingCellField B) := by
  unfold couplingCellField
  let S : Set ℝ :=
    Set.range (fun e : CellIndex => B e.1 e.2.1 e.2.2.1 e.2.2.2)
  have hS : S.Finite := Set.finite_range _
  have : Finite S := hS.to_subtype
  apply IntermediateField.finiteDimensional_adjoin
  intro x hx
  obtain ⟨e,rfl⟩ := hx
  exact isAlgebraic_iff_isIntegral.mp (halg e.1 e.2.1 e.2.2.1 e.2.2.2)

/-- NP53.1 in the explicit layer-resolved D6 model. A possibly singular
    globally optimal coupling with algebraic cells generates an extension
    whose degree is divisible by six. -/
theorem degree_six_dvd_optimal_coupling_cell_field
    (B : Weights) (δ : Potential) (θ : ℝ)
    (hθ : thetaPoly.aeval θ = 0)
    (hB : Feasible B)
    (halg : ∀ l i j k, IsAlgebraic ℚ (B l i j k))
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    6 ∣ Module.finrank ℚ (couplingCellField B) := by
  have : FiniteDimensional ℚ (couplingCellField B) :=
    coupling_cell_field_finite B halg
  exact degree_six_dvd_optimal_coupling_field (couplingCellField B)
    B δ θ hθ hB (coupling_cell_mem_field B) hδcenter hδrat hoptimal

theorem degree_six_dvd_optimal_cp_coupling_cell_field
    (B : Weights) (δ : Potential) (θ : ℝ)
    (q : ℕ) (side : Fin 3 → Labels → Fin 2)
    (hθ : thetaPoly.aeval θ = 0)
    (hside : ∀ t, (∑ i, (side t i).val) = 10)
    (hq : 96 ≤ q)
    (hseed : DegreeSix.GeneralCP.IGProfileFeasible 16 3 10 q side δ)
    (hB : Feasible B)
    (halg : ∀ l i j k, IsAlgebraic ℚ (B l i j k))
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    6 ∣ Module.finrank ℚ (couplingCellField B) := by
  have hδcenter : centered δ := by
    have h := (DegreeSix.GeneralCP.ig_profile_feasible_iff_of_large
      (by decide : 2 ≤ 16) (by decide : 2 ≤ 3) (by decide : 0 < 10)
      (by decide : 10 < 16) hq side hside δ).mp hseed
    exact h.2.1
  exact degree_six_dvd_optimal_coupling_cell_field B δ θ hθ hB halg hδcenter
    (cp_seed_charge_rational hseed) hoptimal

private abbrev SpatialIndex := Labels × Labels × Labels

/-- The spatial cell forgets the layer; central support makes this lossless. -/
def spatialCell (B : Weights) (i j k : Labels) : ℝ :=
  B 0 i j k + B 1 i j k

def spatialCellField (B : Weights) : IntermediateField ℚ ℝ :=
  IntermediateField.adjoin ℚ
    (Set.range (fun e : SpatialIndex => spatialCell B e.1 e.2.1 e.2.2))

theorem spatial_cell_mem_field (B : Weights) (i j k : Labels) :
    spatialCell B i j k ∈ spatialCellField B := by
  unfold spatialCellField
  exact IntermediateField.subset_adjoin ℚ _ ⟨(i,j,k),rfl⟩

private theorem not_allowed_both (i j k : Labels) :
    ¬(allowed 0 i j k ∧ allowed 1 i j k) := by
  rintro ⟨h0,h1⟩
  unfold allowed categoryAllowed at h0 h1
  omega

/-- Every layer cell can be recovered from its spatial total on the two
    disjoint central supports, including zero cells. -/
theorem coupling_cell_mem_spatial_field (B : Weights) (hB : Feasible B)
    (l : Fin 2) (i j k : Labels) : B l i j k ∈ spatialCellField B := by
  fin_cases l
  · change B 0 i j k ∈ spatialCellField B
    by_cases ha : allowed 0 i j k
    · have hb : B 1 i j k = 0 :=
        hB.2.1 1 i j k (fun h1 => not_allowed_both i j k ⟨ha,h1⟩)
      have he : B 0 i j k = spatialCell B i j k := by
        simp [spatialCell,hb]
      rw [he]
      exact spatial_cell_mem_field B i j k
    · rw [hB.2.1 0 i j k ha]
      exact (spatialCellField B).zero_mem
  · change B 1 i j k ∈ spatialCellField B
    by_cases ha : allowed 1 i j k
    · have hb : B 0 i j k = 0 :=
        hB.2.1 0 i j k (fun h0 => not_allowed_both i j k ⟨h0,ha⟩)
      have he : B 1 i j k = spatialCell B i j k := by
        simp [spatialCell,hb]
      rw [he]
      exact spatial_cell_mem_field B i j k
    · rw [hB.2.1 1 i j k ha]
      exact (spatialCellField B).zero_mem

/-- On feasible couplings the two fields coincide: each spatial cell is the
    sum of its layer cells, and each layer cell is either zero or the sum. -/
theorem coupling_cell_field_eq_spatial_cell_field (B : Weights)
    (hB : Feasible B) : couplingCellField B = spatialCellField B := by
  apply le_antisymm
  · apply IntermediateField.adjoin_le_iff.mpr
    rintro x ⟨⟨l,i,j,k⟩,rfl⟩
    exact coupling_cell_mem_spatial_field B hB l i j k
  · apply IntermediateField.adjoin_le_iff.mpr
    rintro x ⟨⟨i,j,k⟩,rfl⟩
    exact (couplingCellField B).add_mem
      (coupling_cell_mem_field B 0 i j k)
      (coupling_cell_mem_field B 1 i j k)

/-- On the disjoint feasible supports, each layer cell is its spatial sum
    or zero. Algebraicity of the 4096 spatial cells therefore suffices. -/
theorem layer_cell_algebraic_of_spatial (B : Weights) (hB : Feasible B)
    (halg : ∀ i j k, IsAlgebraic ℚ (spatialCell B i j k)) :
    ∀ l i j k, IsAlgebraic ℚ (B l i j k) := by
  intro l i j k
  fin_cases l
  · change IsAlgebraic ℚ (B 0 i j k)
    by_cases ha : allowed 0 i j k
    · have hb : B 1 i j k = 0 :=
        hB.2.1 1 i j k (fun h1 => not_allowed_both i j k ⟨ha,h1⟩)
      have he : B 0 i j k = spatialCell B i j k := by
        simp [spatialCell,hb]
      rw [he]
      exact halg i j k
    · rw [hB.2.1 0 i j k ha]
      exact isAlgebraic_zero
  · change IsAlgebraic ℚ (B 1 i j k)
    by_cases ha : allowed 1 i j k
    · have hb : B 0 i j k = 0 :=
        hB.2.1 0 i j k (fun h0 => not_allowed_both i j k ⟨h0,ha⟩)
      have he : B 1 i j k = spatialCell B i j k := by
        simp [spatialCell,hb]
      rw [he]
      exact halg i j k
    · rw [hB.2.1 1 i j k ha]
      exact isAlgebraic_zero

/-- The generated value field is contained in the cell field of every
    feasible coupling attaining that value, without algebraicity assumptions. -/
theorem pencil_energy_field_le_optimal_spatial_cell_field
    (B : Weights) (δ : Potential) (θ : ℝ)
    (hB : Feasible B)
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    IntermediateField.adjoin ℚ {pencilEnergy θ} ≤ spatialCellField B := by
  apply IntermediateField.adjoin_le_iff.mpr
  intro x hx
  have hx' : x = pencilEnergy θ := Set.mem_singleton_iff.mp hx
  subst x
  exact pencil_energy_mem_field_of_finite_optimal
    (spatialCellField B) B δ θ hB
    (coupling_cell_mem_spatial_field B hB) hδcenter hδrat hoptimal

/-- NP53.1 for the field generated by the 4096 unlabeled-layer spatial
    cells, matching the field used in the analytic manuscript. -/
theorem degree_six_dvd_optimal_spatial_cell_field
    (B : Weights) (δ : Potential) (θ : ℝ)
    (hθ : thetaPoly.aeval θ = 0)
    (hB : Feasible B)
    (halg : ∀ l i j k, IsAlgebraic ℚ (B l i j k))
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    6 ∣ Module.finrank ℚ (spatialCellField B) := by
  rw [← coupling_cell_field_eq_spatial_cell_field B hB]
  exact degree_six_dvd_optimal_coupling_cell_field B δ θ hθ hB halg
    hδcenter hδrat hoptimal

theorem degree_six_dvd_optimal_cp_spatial_cell_field
    (B : Weights) (δ : Potential) (θ : ℝ)
    (q : ℕ) (side : Fin 3 → Labels → Fin 2)
    (hθ : thetaPoly.aeval θ = 0)
    (hside : ∀ t, (∑ i, (side t i).val) = 10)
    (hq : 96 ≤ q)
    (hseed : DegreeSix.GeneralCP.IGProfileFeasible 16 3 10 q side δ)
    (hB : Feasible B)
    (halg : ∀ l i j k, IsAlgebraic ℚ (B l i j k))
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    6 ∣ Module.finrank ℚ (spatialCellField B) := by
  rw [← coupling_cell_field_eq_spatial_cell_field B hB]
  exact degree_six_dvd_optimal_cp_coupling_cell_field B δ θ q side hθ
    hside hq hseed hB halg hoptimal

/-- In particular the spatial cells of an optimal D6 coupling cannot all be
    rational, even when its Laplacian is singular. -/
theorem optimal_coupling_has_irrational_spatial_cell
    (B : Weights) (δ : Potential) (θ : ℝ)
    (hθ : thetaPoly.aeval θ = 0)
    (hB : Feasible B)
    (hδcenter : centered δ)
    (hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    ∃ i j k, ¬∃ a : ℚ, (a : ℝ) = spatialCell B i j k := by
  by_contra hn
  push Not at hn
  have hle : spatialCellField B ≤ (⊥ : IntermediateField ℚ ℝ) := by
    apply IntermediateField.adjoin_le_iff.mpr
    rintro x ⟨⟨i,j,k⟩,rfl⟩
    obtain ⟨a,ha⟩ := hn i j k
    change spatialCell B i j k ∈ (⊥ : IntermediateField ℚ ℝ)
    rw [←ha]
    exact IntermediateField.algebraMap_mem _ a
  have hvalue : pencilEnergy θ ∈ (⊥ : IntermediateField ℚ ℝ) :=
    hle ((pencil_energy_field_le_optimal_spatial_cell_field B δ θ hB
      hδcenter hδrat hoptimal) (IntermediateField.subset_adjoin ℚ _
        (Set.mem_singleton _)))
  obtain ⟨a,ha⟩ := IntermediateField.mem_bot.mp hvalue
  exact (pencil_energy_irrational hθ).ne_rat a ha.symm

/-- An eventually CP feasible D6 profile supplies a genuine sufficiently
    large seed, so the spatial-field conclusions need no seed hypothesis.
    The nonempty residue class and exact optimum equality are explicit. -/
theorem eventual_cp_optimal_spatial_field
    (P s : ℕ) (side : Fin 3 → Labels → Fin 2)
    (δ : Potential) (B : Weights) (θ : ℝ)
    (hP : 0 < P) (hs : s < P)
    (hside : ∀ t, (∑ i, (side t i).val) = 10)
    (hCP : DegreeSix.GeneralPopulation.PBGeneral.EventuallyCP
      16 3 10 P s side δ)
    (hθ : thetaPoly.aeval θ = 0)
    (hB : Feasible B)
    (hoptimal : Coupling.energy B δ = (pencilEnergy θ : EReal)) :
    IntermediateField.adjoin ℚ {pencilEnergy θ} ≤ spatialCellField B ∧
    (∃ i j k, ¬∃ a : ℚ, (a : ℝ) = spatialCell B i j k) ∧
    ((∀ i j k, IsAlgebraic ℚ (spatialCell B i j k)) →
      6 ∣ Module.finrank ℚ (spatialCellField B)) := by
  obtain ⟨Q, hQ⟩ := hCP
  obtain ⟨q, hlarge, hres⟩ :=
    DegreeSix.GeneralPopulation.PBGeneral.exists_large_residue
      (M := max Q 96) hP hs
  have hq : 96 ≤ q := (Nat.le_max_right _ _).trans hlarge
  have hseed : DegreeSix.GeneralCP.IGProfileFeasible 16 3 10 q side δ :=
    hQ q ((Nat.le_max_left _ _).trans hlarge) hres
  have hδcenter : centered δ := by
    have h := (DegreeSix.GeneralCP.ig_profile_feasible_iff_of_large
      (by decide : 2 ≤ 16) (by decide : 2 ≤ 3) (by decide : 0 < 10)
      (by decide : 10 < 16) hq side hside δ).mp hseed
    exact h.2.1
  have hδrat : ∀ t i, ∃ a : ℚ, (a : ℝ) = δ t i :=
    cp_seed_charge_rational hseed
  exact ⟨pencil_energy_field_le_optimal_spatial_cell_field B δ θ hB
    hδcenter hδrat hoptimal,
    optimal_coupling_has_irrational_spatial_cell B δ θ hθ hB
      hδcenter hδrat hoptimal,
    fun halg => degree_six_dvd_optimal_spatial_cell_field B δ θ hθ hB
      (layer_cell_algebraic_of_spatial B hB halg) hδcenter hδrat hoptimal⟩

end DegreeSix.Arithmetic
