"""Exact finite counterexamples protecting the quantifiers of imported arguments.

Dyadic probability entropies are computed in bits as Fractions, with no
floating logarithms. These examples check narrow finite statements; they
are not a proof of any Gaussian regression theorem.
"""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
from hashlib import sha256
import argparse,json,signal
HERE=Path(__file__).resolve().parent

def log2_power(n):
    assert n>0 and n&(n-1)==0
    return n.bit_length()-1

def entropy(law,axes):
    marginal=defaultdict(F)
    for point,mass in law.items():marginal[tuple(point[i] for i in axes)]+=mass
    return -sum((mass*(log2_power(mass.numerator)-log2_power(mass.denominator))
                 for mass in marginal.values() if mass),F(0))

def mutual(law,a,b):return entropy(law,a)+entropy(law,b)-entropy(law,tuple(sorted(set(a+b))))

def review(law):
    assert sum(law.values())==1 and all(v>0 for v in law.values())
    K=entropy(law,(0,))+entropy(law,(1,))-entropy(law,(0,1))
    H=entropy(law,(2,));I=mutual(law,(0,),(2,))
    pairs=[]
    for axis in (0,1):
        pair=defaultdict(F)
        for point,mass in law.items():pair[(point[axis],point[2])]+=mass
        pairs.append(dict(pair))
    return {'K_bits':str(K),'H_W_bits':str(H),'I_S1_W_bits':str(I),
            'matching_pair_laws':pairs[0]==pairs[1],
            'matching_signal_marginals':all(sum(m for p,m in law.items() if p[0]==s)==
                                         sum(m for p,m in law.items() if p[1]==s) for s in (0,1)),
            'constant_projection_gap_RHS_minus_LHS_bits':str(H+K-2*I)}

def main():
    signal.alarm(540)
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'transfer_guards.json');args=ap.parse_args()
    # S1=W is uniform and S2 is a fresh independent fair bit.
    unequal_pairs={(s,t,s):F(1,4) for s in (0,1) for t in (0,1)}
    bad=review(unequal_pairs)
    assert bad['matching_signal_marginals'] and not bad['matching_pair_laws']
    assert bad['constant_projection_gap_RHS_minus_LHS_bits']=='-1'
    # Valid pair-law experiment: all three coordinates are the same fair bit.
    equal_pairs={(s,s,s):F(1,2) for s in (0,1)}
    good=review(equal_pairs)
    assert good['matching_pair_laws'] and good['constant_projection_gap_RHS_minus_LHS_bits']=='0'
    # Three signals and independent uniform seeds. Each deterministic seed fails one signal.
    success=[[int(signal!=seed) for seed in range(3)] for signal in range(3)]
    per_signal=[sum(F(value,3) for value in row) for row in success]
    per_seed=[sum(F(success[signal][seed],3) for signal in range(3)) for seed in range(3)]
    assert per_signal==per_seed==[F(2,3)]*3
    assert all(min(success[signal][seed] for signal in range(3))==0 for seed in range(3))
    # A deterministic image of one source atom cannot split it between two targets.
    source_atom=F(1);target=[F(1,2),F(1,2)]
    stochastic_kernel=[F(1,2),F(1,2)]
    deterministic_images=[[F(1),F(0)],[F(0),F(1)]]
    assert sum(stochastic_kernel)==1 and [source_atom*x for x in stochastic_kernel]==target
    assert all(image!=target for image in deterministic_images)
    out={'status':'PASS_EXACT_FINITE_TRANSFER_GUARDS' ,'public_lemma_full_proof_checked_by_this_script':False,
         'source':'Public Posterior replicas manuscript, replica information lemma and fixed-seed padding argument',
         'common_marginals_do_not_replace_matching_pair_laws':bad,
         'valid_equal_pair_saturation_example':good,
         'fixed_seed_does_not_preserve_uniform_success':{'success_matrix_signal_by_seed':success,
             'randomized_success_for_every_signal':[str(x) for x in per_signal],
             'average_prior_success_for_every_fixed_seed':[str(x) for x in per_seed],
             'every_seed_fails_some_signal':True},
         'deterministic_nonattainment_does_not_exclude_randomized_kernel':{'source_mass':'1','target_masses':['1/2','1/2'],'stochastic_kernel_exactly_feasible':True,'all_two_deterministic_maps_infeasible':True},
         'interpretation':'B and projection constant in the dyadic examples. These exact counterexamples restrict transposition, not the valid public lemmas or any lab theorem.',
         'sha256':{'check_transfer_guards.py':sha256(Path(__file__).read_bytes()).hexdigest()}}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(out,indent=2,ensure_ascii=False))
if __name__=='__main__':main()
