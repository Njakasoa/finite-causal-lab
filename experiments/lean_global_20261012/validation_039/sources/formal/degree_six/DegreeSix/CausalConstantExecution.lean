import DegreeSix.CausalDeterministicReduction

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000

namespace DegreeSix.Causal
open scoped BigOperators Classical
variable {L S A O : Type*} [Fintype S] [Fintype A] [Fintype O]

def constantDeterministicPolicy (a : A) : DeterministicPolicy A O := fun _ _ => a

def threeObservationHistory (a : A) (y0 y1 y2 : O) : History A O 3 :=
  Fin.snoc (Fin.snoc (Fin.snoc emptyHistory (a,y0)) (a,y1)) (a,y2)

def constantTranscript (a : A) (i : O) : History A O 3 :=
  threeObservationHistory a i i i

omit [Fintype A] [Fintype O] in
theorem three_history_eq_constant (a : A) (y0 y1 y2 i : O) :
    threeObservationHistory a y0 y1 y2=constantTranscript a i ↔
      y0=i ∧ y1=i ∧ y2=i := by
  simp [threeObservationHistory,constantTranscript,Fin.snoc_inj,and_assoc]

/-- Exact expansion of the original operational transcript law. -/
theorem constant_transcript_expansion (M : Machine L S A O) (a : A) (i : L) :
    transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i=
      bind (M.encode i) (fun s0 =>
        bind (M.transition 0 s0 a) (fun ys0 =>
          bind (M.transition 1 ys0.2 a) (fun ys1 =>
            map (fun ys2 => threeObservationHistory a ys0.1 ys1.1 ys2.1)
              (M.transition 2 ys1.2 a)))) := by
  simp only [transcriptLaw,thirdLaw,secondLaw,firstLaw,initialLaw,advance,
    deterministicPolicy,constantDeterministicPolicy,pure_bind,bind_assoc,bind_map,map_bind,
    map_pure]
  rfl

/-- Summing all hidden state paths gives the actual constant transcript
    probability; this is not a separately postulated success objective. -/
theorem constant_transcript_probability (M : Machine L S A O) (a : A)
    (i : L) (y : O) :
    transcriptLaw M (deterministicPolicy (constantDeterministicPolicy a)) i
      (constantTranscript a y)=
      ∑ s0, M.encode i s0 * (∑ s1, M.transition 0 s0 a (y,s1) *
        (∑ s2, M.transition 1 s1 a (y,s2) *
          (∑ s3, M.transition 2 s2 a (y,s3)))) := by
  rw [constant_transcript_expansion]
  have hh (y0 y1 y2 : O) : constantTranscript a y=threeObservationHistory a y0 y1 y2 ↔
      y0=y ∧ y1=y ∧ y2=y := by
    rw [eq_comm]
    exact three_history_eq_constant a y0 y1 y2 y
  simp only [bind,map,pure,Fintype.sum_prod_type_right,hh]
  simp [ite_and,Finset.mul_sum,Finset.sum_ite_irrel]

/-- Observation marginal of a fixed-action kernel. -/
def emissionLaw (M : Machine L S A O) (a : A) (t : Fin 3) (s : S) : Distribution O :=
  map Prod.fst (M.transition t s a)

omit [Fintype A] in
theorem emission_law_weight (M : Machine L S A O) (a : A) (t : Fin 3)
    (s : S) (y : O) :
    emissionLaw M a t s y=∑ s', M.transition t s a (y,s') := by
  simp [emissionLaw,map,bind,pure,Fintype.sum_prod_type_right]

end DegreeSix.Causal
