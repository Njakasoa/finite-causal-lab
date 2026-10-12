"""Exact audit of a PUBLIC classical Bernstein obstruction (Sloth2017).

No finite degree bound is assumed; a symbolic support calculation proves
one negative coefficient for every admissible elevated degree. Finite
rational cases are regression checks, not the universal proof.
"""
from fractions import Fraction as F
from itertools import product
from math import comb,factorial
from pathlib import Path
import argparse,json,signal,time

P={(4,0):21,(3,1):24,(3,0):-36,(2,2):18,(2,1):-24,
   (2,0):18,(1,3):12,(1,2):-12,(0,4):30}
M=((18,-18,-12,-6),(-18,21,12,0),(-12,12,18,6),(-6,0,6,30))
V=((1,0),(2,0),(1,1),(0,2))

def expand_gram(matrix):
    result={}
    for i,j in product(range(4),repeat=2):
        key=tuple(x+y for x,y in zip(V[i],V[j]))
        result[key]=result.get(key,0)+matrix[i][j]
    return {k:v for k,v in result.items() if v}

def ldl(matrix):
    n=len(matrix);L=[[F(i==j) for j in range(n)] for i in range(n)];D=[]
    for j in range(n):
        D.append(F(matrix[j][j])-sum(L[j][k]**2*D[k] for k in range(j)))
        assert D[j]>0
        for i in range(j+1,n):
            L[i][j]=(F(matrix[i][j])-sum(L[i][k]*L[j][k]*D[k] for k in range(j)))/D[j]
    assert [[sum(L[i][k]*D[k]*L[j][k] for k in range(n)) for j in range(n)] for i in range(n)]==[list(map(F,r)) for r in matrix]
    return L,D

def falling(n,k):
    result=1
    for i in range(k):result*=n-i
    return result

def elevated_coefficient(poly,n,first,second):
    return sum((F(c*falling(first,i)*falling(second,j),falling(n,i+j))
                for (i,j),c in poly.items() if i<=first and j<=second),F(0))

def transformed_symbolic():
    # Monomials in (u,v,h,s,t), x=u*s, y=v*s+h*t.
    out={}
    for (i,j),c in P.items():
        for k in range(j+1):
            key=(i,k,j-k,i+k,j-k)
            out[key]=out.get(key,0)+c*comb(j,k)
    return {k:v for k,v in out.items() if v}

def evaluate_transform(poly,u,v,h):
    out={}
    for (i,j,k,s,t),c in poly.items():
        key=(s,t);out[key]=out.get(key,F(0))+c*u**i*v**j*h**k
    return {k:v for k,v in out.items() if v}

def multinomial(degree,index):
    assert sum(index)==degree
    out=factorial(degree)
    for k in index:out//=factorial(k)
    return out

def indices(degree,length):
    if length==1:return [(degree,)]
    return [(i,)+r for i in range(degree+1) for r in indices(degree-i,length-1)]

def check_factor_shift():
    count=0
    for degree in range(5):
        for beta in indices(degree,3):
            for gamma in indices(3,3):
                shifted=tuple(a+b for a,b in zip(beta,gamma));total=degree+sum(gamma)
                scale=F(multinomial(degree,beta),multinomial(total,shifted))
                assert scale>0 and scale*multinomial(total,shifted)==multinomial(degree,beta)
                count+=1
    angular=0
    for degree in range(5):
        for j in range(degree+1):
            for a,b in product(range(3),repeat=2):
                scale=F(comb(degree,j),comb(degree+a+b,j+a))
                assert scale>0 and scale*comb(degree+a+b,j+a)==comb(degree,j)
                angular+=1
    return count,angular

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=Path(__file__).with_name('bernstein_boundary_verification.json'));args=ap.parse_args()
    signal.alarm(540);started=time.monotonic()
    assert expand_gram(M)==P;L,D=ldl(M);symbolic=transformed_symbolic()
    eligible={k:v for k,v in symbolic.items() if k[3]<=1 and k[4]<=2}
    assert eligible=={(1,0,2,1,2):-12}
    # Hence b_(n-3,1,2) = -12*u*h^2*(1)_1*(2)_2/(n)_3
    # for every integer n>=4. No other term can contribute.
    samples=0
    for u,v,h in ((F(1),F(0),F(1)),(F(1,3),F(1,5),F(1,2)),
                  (F(1,100),F(1,2),F(1,1000)),(F(1,7),F(6,7),F(1,11))):
        assert u>0 and h>0 and v>=0 and u+v<=1 and h<=1
        transformed=evaluate_transform(symbolic,u,v,h)
        for n in range(4,41):
            actual=elevated_coefficient(transformed,n,1,2)
            assert actual==F(-24)*u*h*h/F(n*(n-1)*(n-2))<0
            samples+=1
    simplex,angular=check_factor_shift()
    out={'status':'PASS_EXACT_PUBLIC_BERNSTEIN_BOUNDARY_OBSTRUCTION',
         'primary_url':'https://arxiv.org/html/1710.05735','gram_expansion_exact':True,
         'LDL_L':[[str(v) for v in row] for row in L],'LDL_D':list(map(str,D)),
         'all_degrees_negative_coefficient':'-24*u*h^2/(n*(n-1)*(n-2)), n>=4,u>0,h>0',
         'symbolic_eligible_terms':[[list(k),str(v)] for k,v in eligible.items()],
         'universal_degree_claim_uses_symbolic_support_not_samples':True,
         'finite_degree_point_regressions':samples,'simplex_shift_checks':simplex,'interval_shift_checks':angular,
         'no_new_lab_card_exclusion':True,'novelty_established':False,'compiled_formalization':False,
         'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,sort_keys=True))
if __name__=='__main__':main()
