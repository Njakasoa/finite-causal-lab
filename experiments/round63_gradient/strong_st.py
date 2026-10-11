"""Independent stronger ST substitution; b >= (p+q)/(3q).

CO.1 gives 2u=1+f*(R1-R0), f=2(2l-r)/(3l).
The hard companion sums have range X, and the soft difference is zero.
Thus u>=1/2-(2l-r)X/(3l). Since X<=1/2, b=u/X >=(p+q)/(3q).
"""
from fractions import Fraction as F
from experiments.round62_pure_cube.universal_polynomial import moments,variable,Poly


def polynomial(index,sign,label,use_st=True):
    doc=moments(index,sign);b=variable(5)
    selected={'Ga':doc['Ga'],'Ga_half_bGb':doc['Ga']-F(1,2)*b*doc['Gb'],'Ga_three_fifths_bGb':doc['Ga']-F(3,5)*b*doc['Gb'],'G':doc['G'],'Ga_b2Gb':doc['Ga']-b*b*doc['Gb']}[label]
    if not use_st:return selected
    p,q,t=variable(2),variable(3),variable(5)
    numerator=p+q+(2*q-p)*t
    degree=max(key[5] for key in selected.terms)
    answer=Poly(0)
    for key,value in selected.terms.items():
        base=Poly({key[:5]+(0,):value})
        answer+=base*numerator**key[5]*(3*q)**(degree-key[5])
    return answer
