import DegreeSix.CouplingLift
import Mathlib.Tactic.LinearCombination

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 4096

namespace DegreeSix.Coupling
open Matrix Set

theorem category_stationarity (t s : ℝ) (v : Fin 4 → ℝ)
    (hP : pencil t *ᵥ v=chargeVector)
    (hT : (14/3)*v 1*s=(-371/180-2*t/3)*v 0+(239/180)*v 1+(71/54)*v 2-(71/90)*v 3+2/3)
    (mode : Fin 3) (c : Fin 4) :
    categoryLaplace (density t s) (categoryPotential v) mode c=categoryCharge c := by
  have h0 := congrFun hP 0
  have h1 := congrFun hP 1
  have h2 := congrFun hP 2
  have h3 := congrFun hP 3
  norm_num [pencil,chargeVector,Matrix.mulVec,dotProduct,Fin.sum_univ_succ] at h0 h1 h2 h3
  fin_cases mode <;> fin_cases c
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (-1/6)*h0 + (1/6)*hT
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (1/6)*h0
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (-1/18)*h1 + (-1/18)*hT
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (1/2)*h1
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (-1/6)*h0 + (1/6)*hT
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (1/6)*h0
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (-1/18)*h1 + (-1/18)*hT
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (1/2)*h1
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (-1/4)*h2 + (-1/4)*hT
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (1/2)*h2
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (-1/8)*h3 + (1/8)*hT
  · norm_num [categoryLaplace,density,orbitIndex,orbitMass,normalizer,population,categoryPotential,categoryCharge,Fin.sum_univ_succ]
    linear_combination (1/2)*h3

theorem candidate_stationary {t : ℝ} (ht : t ∈ Ioo lower upper) :
    laplace (candidate t) (candidatePotential t)=charge := by
  ext mode i
  change laplace (liftWeights (density t (tau t)))
    (liftPotential (categoryPotential (amplitude t))) mode i = _
  rw [lift_laplace]
  exact category_stationarity t (tau t) (amplitude t)
    (pencil_solution t (ne_of_gt (den_positive ht))) (tau_equation ht) mode (category mode i)

end DegreeSix.Coupling
