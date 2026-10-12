"""Exact univariate reconstruction of the remaining hard transport parameter."""
from fractions import Fraction as F

from .linear import determinant, dot, solve
from .model import at_parameter
from . import polynomial as P


def reconstruct(data):
    """Cramer's rule polynomials, determinant degree<=4, derivative degree<=6."""
    nodes=list(map(F,range(6)))
    determinants=[];numerators=[[] for _ in range(5)]
    for theta in nodes:
        matrix=at_parameter(data,theta)
        determinants.append(determinant(matrix))
        for j in range(5):
            modified=[[data['rhs'][i] if k==j else matrix[i][k] for k in range(5)] for i in range(5)]
            numerators[j].append(determinant(modified))
    D=P.interpolate(nodes,determinants)
    nums=[P.interpolate(nodes,row) for row in numerators]
    assert len(D)<=5 and all(len(row)<=5 for row in nums)
    N=(F(0),)
    for coefficient,row in zip(data['rhs'],nums):N=P.add(N,P.scale(row,coefficient))
    derivative=P.sub(P.mul(P.derivative(N),D),P.mul(N,P.derivative(D)))
    assert len(derivative)<=7
    # Verify the adjugate identity as a polynomial, not just at the nodes.
    for i in range(5):
        left=(F(0),)
        for j in range(5):
            left=P.add(left,P.mul((data['M'][i][j],data['D'][i][j]),nums[j]))
        assert left==P.scale(D,data['rhs'][i])
    # Same derivative obtained independently from -v^T DeltaM v.
    direct=(F(0),)
    for i in range(5):
        for j in range(5):
            direct=P.add(direct,P.scale(P.mul(nums[i],nums[j]),-data['D'][i][j]))
    assert derivative==direct
    return dict(determinant=D,potential_numerators=nums,energy_numerator=N,critical_polynomial=derivative)


def line_numerator(row,certificate):
    result=(F(0),)
    for value,num in zip(row,certificate['potential_numerators']):
        result=P.add(result,P.scale(num,value))
    return result


def refine_root(poly,lo,hi,steps=32):
    assert P.evaluate(poly,lo)*P.evaluate(poly,hi)<0
    for _ in range(steps):
        mid=(lo+hi)/2
        value=P.evaluate(poly,mid)
        if not value:return mid,mid
        if P.evaluate(poly,lo)*value<0:hi=mid
        else:lo=mid
    return lo,hi
