import DegreeSix.CouplingSigns

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open scoped BigOperators
open Matrix Polynomial Set

abbrev CategoryWeights := Fin 2 → Fin 4 → Fin 4 → Fin 4 → ℝ
abbrev CategoryPotential := Fin 3 → Fin 4 → ℝ

def liftWeights (d : CategoryWeights) : Weights := fun l i j k =>
  d l (category 0 i) (category 1 j) (category 2 k)

def liftPotential (p : CategoryPotential) : Potential := fun t i => p t (category t i)

theorem sum_category (t : Fin 3) (g : Fin 4 → ℝ) :
    (∑ i : Labels, g (category t i))=∑ c, (population t c : ℝ)*g c := by
  fin_cases t <;> norm_num [category,population,Fin.sum_univ_succ] <;> ring

theorem sum_category_pair (s t : Fin 3) (g : Fin 4 → Fin 4 → ℝ) :
    (∑ i : Labels, ∑ j : Labels, g (category s i) (category t j)) =
      ∑ c, (population s c : ℝ)*(∑ d, (population t d : ℝ)*g c d) := by
  rw [sum_category s (fun c => ∑ j : Labels, g c (category t j))]
  apply Finset.sum_congr rfl
  intro c _
  rw [sum_category t (g c)]

def categoryMargin (d : CategoryWeights) (l : Fin 2) (t : Fin 3) (c : Fin 4) : ℝ :=
  ![∑ j, (population 1 j : ℝ)*(∑ k, (population 2 k : ℝ)*d l c j k),
    ∑ j, (population 0 j : ℝ)*(∑ k, (population 2 k : ℝ)*d l j c k),
    ∑ j, (population 0 j : ℝ)*(∑ k, (population 1 k : ℝ)*d l j k c)] t

def categoryLaplace (d : CategoryWeights) (p : CategoryPotential) (t : Fin 3) (c : Fin 4) : ℝ :=
  ∑ l, ![∑ j, (population 1 j : ℝ)*(∑ k, (population 2 k : ℝ)*(d l c j k*(2*p 0 c-p 1 j-p 2 k))),
    ∑ j, (population 0 j : ℝ)*(∑ k, (population 2 k : ℝ)*(d l j c k*(2*p 1 c-p 0 j-p 2 k))),
    ∑ j, (population 0 j : ℝ)*(∑ k, (population 1 k : ℝ)*(d l j k c*(2*p 2 c-p 0 j-p 1 k)))] t

theorem lift_margin (d : CategoryWeights) (l : Fin 2) (t : Fin 3) (i : Labels) :
    margin (liftWeights d) l t i=categoryMargin d l t (category t i) := by
  fin_cases t
  · change (∑ j : Labels, ∑ k : Labels, d l (category 0 i) (category 1 j) (category 2 k)) = _
    exact sum_category_pair 1 2 (fun j k => d l (category 0 i) j k)
  · change (∑ j : Labels, ∑ k : Labels, d l (category 0 j) (category 1 i) (category 2 k)) = _
    exact sum_category_pair 0 2 (fun j k => d l j (category 1 i) k)
  · change (∑ j : Labels, ∑ k : Labels, d l (category 0 j) (category 1 k) (category 2 i)) = _
    exact sum_category_pair 0 1 (fun j k => d l j k (category 2 i))

theorem lift_laplace (d : CategoryWeights) (p : CategoryPotential) (t : Fin 3) (i : Labels) :
    laplace (liftWeights d) (liftPotential p) t i=categoryLaplace d p t (category t i) := by
  unfold laplace categoryLaplace
  apply Finset.sum_congr rfl
  intro l _
  fin_cases t
  · change (∑ j : Labels, ∑ k : Labels, d l (category 0 i) (category 1 j) (category 2 k)*
      (2*p 0 (category 0 i)-p 1 (category 1 j)-p 2 (category 2 k))) = _
    exact sum_category_pair 1 2 (fun j k => d l (category 0 i) j k*(2*p 0 (category 0 i)-p 1 j-p 2 k))
  · change (∑ j : Labels, ∑ k : Labels, d l (category 0 j) (category 1 i) (category 2 k)*
      (2*p 1 (category 1 i)-p 0 (category 0 j)-p 2 (category 2 k))) = _
    exact sum_category_pair 0 2 (fun j k => d l j (category 1 i) k*(2*p 1 (category 1 i)-p 0 j-p 2 k))
  · change (∑ j : Labels, ∑ k : Labels, d l (category 0 j) (category 1 k) (category 2 i)*
      (2*p 2 (category 2 i)-p 0 (category 0 j)-p 1 (category 1 k))) = _
    exact sum_category_pair 0 1 (fun j k => d l j k (category 2 i)*(2*p 2 (category 2 i)-p 0 j-p 1 k))

theorem normalizer_positive (o : Fin 14) : 0<normalizer o := by
  fin_cases o <;> norm_num [normalizer]

theorem density_nonneg {t : ℝ} (ht : t ∈ Ioo lower upper) (l : Fin 2) (i j k : Fin 4) :
    0≤density t (tau t) l i j k := by
  unfold density
  split
  · exact le_rfl
  · exact le_of_lt (div_pos (orbit_masses_positive ht _) (normalizer_positive _))

theorem density_supported (t s : ℝ) (l : Fin 2) (i j k : Fin 4)
    (h : ¬categoryAllowed l i j k) : density t s l i j k=0 := by
  fin_cases l <;> fin_cases i <;> fin_cases j <;> fin_cases k <;>
    norm_num [categoryAllowed] at h <;> norm_num [density,orbitIndex]

theorem density_margins (t s : ℝ) (l : Fin 2) (mode : Fin 3) (c : Fin 4) :
    categoryMargin (density t s) l mode c=categoryTarget l c := by
  fin_cases l <;> fin_cases mode <;> fin_cases c <;>
    norm_num [categoryMargin,density,orbitIndex,orbitMass,normalizer,population,
      categoryTarget,Fin.sum_univ_succ] <;> ring

theorem candidate_feasible {t : ℝ} (ht : t ∈ Ioo lower upper) : Feasible (candidate t) := by
  refine ⟨?_,?_,?_⟩
  · intro l i j k
    exact density_nonneg ht l _ _ _
  · intro l i j k h
    exact density_supported t (tau t) l _ _ _ h
  · intro l mode i
    change margin (liftWeights (density t (tau t))) l mode i = _
    rw [lift_margin,density_margins]
    rfl

theorem total_margins {B : Weights} (hB : Feasible B) (t : Fin 3) (i : Labels) :
    margin B 0 t i+margin B 1 t i=1 := by
  rw [hB.2.2,hB.2.2]
  unfold target categoryTarget
  norm_num

theorem physical_centered (v : Fin 4 → ℝ) : centered (liftPotential (categoryPotential v)) := by
  intro t
  change (∑ i : Labels, categoryPotential v t (category t i))=0
  rw [sum_category]
  fin_cases t <;> norm_num [population,categoryPotential,Fin.sum_univ_succ] <;> ring

theorem charge_centered : centered charge := by
  intro t
  change (∑ i : Labels, categoryCharge (category t i))=0
  rw [sum_category]
  fin_cases t <;> norm_num [population,categoryCharge,Fin.sum_univ_succ]

theorem physical_linear_value (v : Fin 4 → ℝ) :
    dot charge (liftPotential (categoryPotential v))=dotProduct chargeVector v := by
  simp only [dot,Fin.sum_univ_three,charge,liftPotential]
  rw [sum_category 0 (fun c => categoryCharge c*categoryPotential v 0 c),
    sum_category 1 (fun c => categoryCharge c*categoryPotential v 1 c),
    sum_category 2 (fun c => categoryCharge c*categoryPotential v 2 c)]
  norm_num [categoryCharge,categoryPotential,population,chargeVector,dotProduct,Fin.sum_univ_succ]
  ring

theorem candidate_value (t : ℝ) : dot charge (candidatePotential t)=numPoly.aeval t/denPoly.aeval t := by
  change dot charge (liftPotential (categoryPotential (amplitude t))) = _
  rw [physical_linear_value]
  simp only [amplitude,dotProduct_smul,numerator_energy_equation]
  simp [smul_eq_mul,div_eq_mul_inv,mul_comm]

end DegreeSix.Coupling
