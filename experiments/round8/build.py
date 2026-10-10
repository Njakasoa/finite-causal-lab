"""Exact four-state certificates with an explicitly verified margin exclusion."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
import argparse
import json
from math import comb, prod
from pathlib import Path
import time

from .discover import gram, tables, vectors

SUBSETS=tuple(s for k in range(1,5) for s in combinations(range(4),k))
PERMUTATIONS=tuple(permutations(range(4)))


def determinant(a):
    if len(a)==1:
        return a[0][0]
    return sum((-1)**j*a[0][j]*determinant([row[:j]+row[j+1:] for row in a[1:]])
               for j in range(len(a)))


def minor(a,s):
    return determinant([[a[i][j] for j in s] for i in s])


def characteristic(g):
    result=[0]*5
    result[4]=1
    for subset in SUBSETS:
        k=len(subset)
        result[4-k]+=(-1)**k*minor(g,subset)
    return result


def status(g,bound):
    p,d=bound.numerator,bound.denominator
    a=[[(p if i==j else 0)-d*g[i][j] for j in range(4)] for i in range(4)]
    return next((str(index) for index,subset in enumerate(SUBSETS) if minor(a,subset)<0),'psd')


def canonical(a):
    return min(tuple(a[4*r[i]+c[j]] if not trans else a[4*c[j]+r[i]]
                     for i in range(4) for j in range(4))
               for r in PERMUTATIONS for c in PERMUTATIONS for trans in (False,True))


def evaluate(poly,x):
    value=F(0)
    for coefficient in reversed(poly):
        value=value*x+coefficient
    return value


def bracket(poly,lower,upper):
    lower,upper=F(lower),F(upper)
    for _ in range(80):
        middle=(lower+upper)/2
        if evaluate(poly,middle)<0:
            lower=middle
        else:
            upper=middle
    return [str(lower),str(upper)]


N11=(0,0,1,1,0,0,1,2,1,1,1,0,1,2,0,0)
SETTINGS={9:(F(27,5),[9,-7,1],(5,6)),
          10:(F(33,5),[16,-9,1],(6,7)),
          11:(F(791,100),characteristic(gram(N11)),(7,8))}


def build():
    deadline=time.monotonic()+590
    cases=[]
    for n,(separator,poly,endpoints) in SETTINGS.items():
        q,r=divmod(n,4)
        margins=(q+1,)*r+(q,)*(4-r)
        all_degrees=list(vectors(n,4))
        wrong=[d for d in all_degrees if sorted(d)!=sorted(margins)]
        variance=min(F(sum(x*x for x in d),4) for d in wrong)
        rejected_rows=sum(prod(comb(x+3,3) for x in d) for d in wrong)
        total=comb(n+15,15)
        multiplier=comb(4,r)**2
        counts=Counter()
        classes=Counter()
        count=0
        for a in tables(margins,margins):
            if time.monotonic()>deadline:
                raise TimeoutError('Exact generation exceeded 590 seconds')
            count+=1
            outcome=status(gram(a),separator)
            counts[outcome]+=1
            if outcome=='psd':
                classes[canonical(a)]+=1
        root=bracket(poly,*endpoints)
        cases.append({'n':n,'m':4,'fixed_margins':list(margins),
                      'all_integer_matrix_count':total,'degree_vector_count':len(all_degrees),
                      'unbalanced_margin_lower_bound':str(variance),
                      'unbalanced_rows_excluded':rejected_rows,
                      'unbalanced_columns_after_balanced_rows_excluded':total-rejected_rows-count*multiplier,
                      'fixed_margin_count':count,'margin_relabeling_multiplier':multiplier,
                      'all_balanced_margin_count':count*multiplier,
                      'separation_threshold':str(separator),'optimal_polynomial_ascending':poly,
                      'optimal_norm_squared_interval':root,
                      'optimal_success_interval':[str(1/F(root[1])),str(1/F(root[0]))],
                      'first_negative_minor_counts':{str(i):counts[str(i)] for i in range(15)}|{'psd':counts['psd']},
                      'minimal_types':[{'matrix':[list(a[i:i+4]) for i in (0,4,8,12)],
                                        'gram_characteristic_ascending':characteristic(gram(a)),
                                        'fixed_margin_multiplicity':c,'multiplicity':c*multiplier}
                                       for a,c in sorted(classes.items())]})
    return {'schema':'four-state-spectrum-v1','cases':cases,
            'empty_rows_and_columns_included':True,
            'equivalence':'row permutations, column permutations, transpose',
            'analytic_dependency':'proofs/robust_two_round_spectrum.md',
            'scope':'Exact matrix optima with complete integer-domain coverage by margin exclusion and finite enumeration.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    with args.output.open('x') as stream:
        stream.write(json.dumps(build(),indent=2,sort_keys=True)+'\n')
