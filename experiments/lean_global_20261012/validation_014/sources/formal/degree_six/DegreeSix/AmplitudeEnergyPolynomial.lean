import DegreeSix.TensorAmplitudePolynomial
import DegreeSix.AsymptoticBridge

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Tensor
open scoped BigOperators
open DegreeSix.Coupling

theorem tensor_graph_quadratic_merged (B : Weights) (x : Potential) :
    tensorGraphQuadratic (mergedTensor B) x=quadratic B x := by
  unfold tensorGraphQuadratic mergedTensor
  simp only [Finset.sum_mul]
  rw [Finset.sum_comm]
  simp only [Fintype.sum_prod_type,quadratic,bilinear,total,pow_two]

theorem amplitude_energy_quadratic (B : Weights)
    (hm : ∀ r i, Coupling.margin B 0 r i+Coupling.margin B 1 r i=1) (x : Potential) :
    amplitudePair (fun e => mergedTensor B e/16) x-
      (∑ r, weightedSquare (fun _ => (1/16 : ℝ)) (x r))=-(quadratic B x)/32 := by
  have hg := tensor_graph_quadratic_identity (mergedTensor B) x
  rw [tensor_graph_quadratic_merged] at hg
  have hmargin : (∑ r, ∑ i, margin (mergedTensor B) r i*(x r i)^2)=dot x x := by
    simp only [merged_tensor_margin,hm,one_mul,dot,pow_two]
  rw [hmargin] at hg
  have hp : amplitudePair (fun e => mergedTensor B e/16) x=amplitudePair (mergedTensor B) x/16 := by
    simp only [amplitudePair,div_mul_eq_mul_div,Finset.sum_div]
  have hs : (∑ r, weightedSquare (fun _ => (1/16 : ℝ)) (x r))=dot x x/16 := by
    simp only [weightedSquare,← Finset.mul_sum,dot,pow_two]
    ring
  rw [hp,hs]
  linarith

/-- Rescaling from amplitude coordinates gives exactly the manuscript's
    gamma and the existing variation over every centered potential. -/
theorem amplitude_energy_rescaling (B : Weights) (δ p : Potential) :
    -(scalarSlope/16)*dot δ (-scalarSlope • p)-quadratic B (-scalarSlope • p)/32=
      gamma*objective B δ p := by
  rw [dot_smul_right,quadratic_smul]
  unfold gamma scalarSlope objective
  ring

end DegreeSix.Tensor
