"""Integer denominator clearing for exact affine substitution and Bernstein.

All scales returned here are strictly positive. No float is used.
"""
from fractions import Fraction as F
from math import comb,factorial,lcm


def affine_integer(poly,vertices,degree,coefficient_scale=None):
    vertex_scale=lcm(*(v.denominator for row in vertices for v in row))
    if coefficient_scale is None:coefficient_scale=lcm(*(F(v).denominator for v in poly.values()))
    forms=[]
    for axis in range(4):
        base=int(vertices[0][axis]*vertex_scale)
        forms.append([base]+[int((vertices[j+1][axis]-vertices[0][axis])*vertex_scale) for j in range(4)])
    powers=[vertex_scale**i for i in range(degree+1)]
    assert all((F(v)*coefficient_scale).denominator==1 for v in poly.values())
    source={k:int(F(v)*coefficient_scale)*powers[degree-sum(k[:4])] for k,v in poly.items()}
    def add(left,right):
        for k,v in right.items():left[k]=left.get(k,0)+v
        return {k:v for k,v in left.items() if v}
    def linear_times(p,row):
        out={}
        for k,v in p.items():
            if row[0]:out[k]=out.get(k,0)+v*row[0]
            for j in range(4):
                if row[j+1]:
                    key=k[:j]+(k[j]+1,)+k[j+1:];out[key]=out.get(key,0)+v*row[j+1]
        return {k:v for k,v in out.items() if v}
    def horner(p,axis):
        if not p:return {}
        if axis==4:return {(0,0,0,0,k[4]):v for k,v in p.items()}
        groups={}
        for k,v in p.items():groups.setdefault(k[axis],{})[k]=v
        out={}
        for power in range(max(groups),-1,-1):
            out=linear_times(out,forms[axis])
            if power in groups:out=add(out,horner(groups[power],axis+1))
        return out
    return horner(source,0),coefficient_scale*vertex_scale**degree


def axis_transform(p,axis,degree,inverse=False):
    groups={}
    for k,v in p.items():groups.setdefault(k[:axis]+k[axis+1:],{})[k[axis]]=v
    out={}
    for other,values in groups.items():
        for i in range(degree-sum(other[:3])+1):
            value=sum(v*comb(i,j)*((-1)**(i-j) if inverse else 1) for j,v in values.items() if j<=i)
            if value:out[other[:axis]+(i,)+other[axis:]]=value
    return out


def integer_to_bernstein(poly,degree,lambda_degree=6):
    lambda_scale=lcm(*(comb(lambda_degree,j) for j in range(lambda_degree+1)));out={}
    for k,v in poly.items():
        j=k[4];factor=factorial(degree-sum(k[:4]))
        for power in k[:4]:factor*=factorial(power)
        for i in range(j,lambda_degree+1):
            key=k[:4]+(i,);out[key]=out.get(key,0)+v*factor*comb(i,j)*(lambda_scale//comb(lambda_degree,j))
    out={k:v for k,v in out.items() if v}
    for axis in range(4):out=axis_transform(out,axis,degree)
    return out,factorial(degree)*lambda_scale


def integer_from_bernstein(poly,degree,lambda_degree=6):
    lambda_scale=lcm(*(comb(lambda_degree,j) for j in range(lambda_degree+1)));out=dict(poly)
    for axis in range(4):out=axis_transform(out,axis,degree,inverse=True)
    groups={}
    for k,v in out.items():groups.setdefault(k[:4],{})[k[4]]=v
    result={}
    for k,values in groups.items():
        divisor=lambda_scale*factorial(degree-sum(k))
        for power in k:divisor*=factorial(power)
        for j in range(lambda_degree+1):
            value=comb(lambda_degree,j)*sum(v*comb(j,i)*(-1)**(j-i) for i,v in values.items() if i<=j)
            if value:
                quotient,remainder=divmod(value,divisor);assert not remainder
                result[k+(j,)]=quotient
    return result
