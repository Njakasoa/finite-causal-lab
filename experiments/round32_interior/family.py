"""An explicit nonnegative recession coupling, not another instance search.

The derivative populations are identical in the three modes.  A defect is
a marked low state or an unmarked high state.  The three defect patterns in
each layer give the derivative of a scalar stationary coupling.
"""
from fractions import Fraction as F
from math import comb, factorial


def recession_weights(orbits):
    f=F(1,9); g=F(1,15)
    laws={1:{(0,0):1-2*f,(1,0):2*f-g,(1,1):g},
          2:{(0,0):1-2*g,(0,1):2*g-f,(1,1):f}}
    result=[]
    for orbit in orbits:
        counts=orbit['counts']; layer=orbit['layer']
        X=counts[1]+counts[5]; Y=counts[2]+counts[6]
        probability=laws[layer].get((X,Y),F(0))
        multiplicity=F(factorial(2))
        for count in counts[:4]: multiplicity/=factorial(count)
        mass=F(1 if layer==1 else 7)*multiplicity*probability/3
        mass/=comb(3-layer,X)*comb(layer,Y)
        result.append(mass)
    return result
