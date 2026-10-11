"""Independent integer affine substitution and inverse Bernstein verification."""
from functools import lru_cache
from math import comb,factorial,lcm,prod


def direct_affine(poly,vertices,degree):
    denominator=lcm(*(x.denominator for row in vertices for x in row))
    coefficient_denominator=lcm(*(x.denominator for x in poly.values()))
    forms=[]
    for axis in range(4):
        base=vertices[0][axis]
        forms.append([int(base*denominator)]+[int((vertices[j][axis]-base)*denominator) for j in range(1,5)])

    @lru_cache(None)
    def expand(powers):
        if not any(powers):return {(0,0,0,0):1}
        axis=next(i for i,n in enumerate(powers) if n)
        parent=list(powers);parent[axis]-=1;row=forms[axis];out={}
        for key,value in expand(tuple(parent)).items():
            if row[0]:out[key]=out.get(key,0)+value*row[0]
            for j in range(4):
                if row[j+1]:
                    new=key[:j]+(key[j]+1,)+key[j+1:]
                    out[new]=out.get(new,0)+value*row[j+1]
        return {key:value for key,value in out.items() if value}

    answer={}
    for powers,value in poly.items():
        factor=int(value*coefficient_denominator)*denominator**(degree-sum(powers[:4]))
        for key,v in expand(powers[:4]).items():
            new=key+powers[4:];answer[new]=answer.get(new,0)+factor*v
    return {key:value for key,value in answer.items() if value},coefficient_denominator*denominator**degree


def invert_bernstein(coefficients,degree,contrasts):
    values=dict(coefficients)
    # Invert each binomial transform by finite differences. The order differs
    # from the forward implementation and no forward routine is called here.
    for axis in (5,4,3,2,1,0):
        grouped={}
        for key,value in values.items():
            others=key[:axis]+key[axis+1:]
            grouped.setdefault(others,{})[key[axis]]=value
        transformed={}
        for others,row in grouped.items():
            limit=contrasts[axis-4] if axis>=4 else degree-sum(others[:3])
            for i in range(limit+1):
                value=sum(((-1)**(i-j))*comb(i,j)*v for j,v in row.items() if j<=i)
                if axis>=4:value*=comb(limit,i)
                if value:transformed[others[:axis]+(i,)+others[axis:]]=value
        values=transformed
    return {key:value*(factorial(degree)//(factorial(degree-sum(key[:4]))*prod(factorial(i) for i in key[:4])))
            for key,value in values.items() if value}


def strict_faces(coefficients,degree,vertices):
    # t can equal zero; retain only t-index0. The contrast a is strictly in(0,1).
    supports={frozenset(i for i,power in enumerate((degree-sum(key[:4]),)+key[:4]) if power)
              for key,value in coefficients.items() if value>0 and key[5]==0}
    allowed_zeros=[];unresolved=[]
    for mask in range(1,32):
        active=frozenset(i for i in range(5) if mask>>i&1)
        if any(s<=active for s in supports):continue
        equalities=[]
        for name,row in (('p',(0,0,1,0)),('q',(0,0,0,1)),('h',(0,0,2,-1)),('c',(0,0,-1,2))):
            if all(sum(x*y for x,y in zip(row,vertices[i]))==0 for i in active):equalities.append(name)
        record={'face':sorted(active),'identically_zero_physical_coordinates':equalities}
        (allowed_zeros if equalities else unresolved).append(record)
    return allowed_zeros,unresolved
