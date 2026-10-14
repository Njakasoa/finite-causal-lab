import DegreeSix.TensorProbabilityCalculus

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxSynthPendingDepth 7
set_option maxRecDepth 10000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling DegreeSix.ProbabilityCalculus

def probabilityDomain : Set Potential :=
  {p | (∀ r i, 0≤p r i) ∧ ∀ r, (∑ i, p r i)=1}

def cubeCoordinates (x : Potential) : Potential := fun r i => (x r i)^3

def probabilityAmplitudes (p : Potential) : Potential := fun r i => (p r i)^(1/3 : ℝ)

theorem cube_root_cube {x : ℝ} (hx : 0≤x) : (x^3 : ℝ)^(1/3 : ℝ)=x := by
  rw [← Real.rpow_natCast x 3,← Real.rpow_mul hx]
  norm_num

theorem cube_of_cube_root {x : ℝ} (hx : 0≤x) : ((x^(1/3 : ℝ))^3)=x := by
  rw [← Real.rpow_natCast _ 3,← Real.rpow_mul hx]
  norm_num

theorem cube_coordinates_mem {x : Potential} (hx : x∈unitDomain) :
    cubeCoordinates x∈probabilityDomain := by
  constructor
  · intro r i
    exact pow_nonneg (hx.1 r i) 3
  · exact hx.2

theorem probability_amplitudes_mem {p : Potential} (hp : p∈probabilityDomain) :
    probabilityAmplitudes p∈unitDomain := by
  constructor
  · intro r i
    exact Real.rpow_nonneg (hp.1 r i) _
  · intro r
    simpa only [probabilityAmplitudes,cube_of_cube_root (hp.1 _ _)] using hp.2 r

theorem probability_amplitudes_cube {x : Potential} (hx : ∀ r i, 0≤x r i) :
    probabilityAmplitudes (cubeCoordinates x)=x := by
  funext r i
  exact cube_root_cube (hx r i)

theorem cube_coordinates_amplitudes {p : Potential} (hp : ∀ r i, 0≤p r i) :
    cubeCoordinates (probabilityAmplitudes p)=p := by
  funext r i
  exact cube_of_cube_root (hp r i)

theorem probability_objective_eq_evaluate (A : RealTensor) (p : Potential) :
    probabilityObjective A p=evaluate A (probabilityAmplitudes p) := by
  unfold probabilityObjective evaluate
  apply Finset.sum_congr rfl
  intro e _
  simp [cubeMonomial,powerProduct,cubeExponent,Fin.prod_univ_three,
    cell_projection_apply,coordinate,probabilityAmplitudes]

theorem probability_objective_on_cubes (A : RealTensor) {x : Potential} (hx : ∀ r i, 0≤x r i) :
    probabilityObjective A (cubeCoordinates x)=evaluate A x := by
  rw [probability_objective_eq_evaluate,probability_amplitudes_cube hx]

theorem probability_objective_le_norm (A : RealTensor) {p : Potential} (hp : p∈probabilityDomain) :
    probabilityObjective A p≤norm A := by
  rw [probability_objective_eq_evaluate]
  exact evaluate_le_norm A (probability_amplitudes_mem hp)

theorem probability_norm_attained (A : RealTensor) :
    ∃ p, p∈probabilityDomain ∧ probabilityObjective A p=norm A ∧
      ∀ z, z∈probabilityDomain → probabilityObjective A z≤probabilityObjective A p := by
  obtain ⟨x,hx,_,he⟩ := norm_maximizer A
  refine ⟨cubeCoordinates x,cube_coordinates_mem hx,?_,?_⟩
  · rw [probability_objective_on_cubes A hx.1,he]
  · intro z hz
    rw [probability_objective_on_cubes A hx.1,← he]
    exact probability_objective_le_norm A hz

end DegreeSix.Tensor
