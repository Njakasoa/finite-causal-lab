"""Independent exact rounded-gap checker; imports neither generator nor src.

In addition to the construction identities, it bounds every example's norm
directly by Sylvester's criterion at a rational upper bound. Thus no floating
eigenvalue or numerical perturbation argument enters the finite checks.
"""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

EXPECTED=((5,21,2),(7,28,3),(7,29,5),(10,40,4),(6,24,3))


def require(condition,message):
    if not condition:
        raise ValueError(message)


def rational(value):
    require(isinstance(value,str),'Expected rational string')
    result=F(value)
    require(str(result)==value,'Noncanonical rational')
    return result


def determinant(matrix):
    """Fraction-free Gaussian elimination, including row-pivot sign."""
    a=[list(row) for row in matrix]
    previous=1
    sign=1
    for k in range(len(a)-1):
        if a[k][k]==0:
            swap=next((i for i in range(k+1,len(a)) if a[i][k]),None)
            if swap is None:
                return 0
            a[k],a[swap]=a[swap],a[k]
            sign=-sign
        pivot=a[k][k]
        for i in range(k+1,len(a)):
            for j in range(k+1,len(a)):
                numerator=a[i][j]*pivot-a[i][k]*a[k][j]
                require(numerator%previous==0,'Nonintegral Bareiss step')
                a[i][j]=numerator//previous
            a[i][k]=0
        previous=pivot
    return sign*a[-1][-1]


def check_case(case,expected):
    m,q,r=expected
    require(all(type(case[k]) is int for k in ('m','q','r','n','g','l','D','F','eta','floor_u')),
            'Integral parameters required')
    require((case['m'],case['q'],case['r'])==expected and case['n']==m*q+r,'Unexpected instance')
    require(0<r<m and q>2*m and q>=4*m,'Theorem parameter range fails')
    groups=((r,q+1),(m-r,q))
    if groups[0][0]*groups[0][1]>groups[1][0]*groups[1][1]:
        groups=groups[::-1]
    (g,D),(l,Fdegree)=groups
    require((case['g'],case['D'],case['l'],case['F'])==(g,D,l,Fdegree),'Incorrect group orientation')
    t=F(g*D,l)
    eta=g*D%l
    u=F(Fdegree-t,l)
    floor_u=u.numerator//u.denominator
    require(rational(case['t'])==t and rational(case['u'])==u and case['eta']==eta and case['floor_u']==floor_u,'Wrong rounding parameters')
    a=case['matrix']
    require(isinstance(a,list) and len(a)==m and all(isinstance(row,list) and len(row)==m for row in a),'Wrong matrix size')
    require(all(type(x) is int and x>=0 for row in a for x in row),'Nonnegative integer entries required')
    require(all(a[i][j]==a[j][i] for i in range(m) for j in range(m)),'Matrix is not symmetric')
    margins=[D]*g+[Fdegree]*l
    require([sum(row) for row in a]==margins and sum(map(sum,a))==m*q+r,'Wrong exact margins')
    k,b=divmod(D,l)
    cross=[[k+int((j-i*b)%l<b) for j in range(l)] for i in range(g)]
    require(all(a[i][j]==0 for i in range(g) for j in range(g)),'Top-left block must vanish')
    require([row[g:] for row in a[:g]]==cross,'Cyclic cross-block differs')
    columns=[sum(cross[i][j] for i in range(g)) for j in range(l)]
    require(case['cross_column_sums']==columns,'Column sums differ')
    require(all(a[g+i][g+j]==floor_u+(Fdegree-columns[i]-l*floor_u if i==j else 0)
                for i in range(l) for j in range(l)),'Diagonal correction differs')
    deviations=[F(c)-t for c in columns]
    variance=sum(x*x for x in deviations)
    require(sum(deviations)==0 and variance==F(eta*(l-eta),l)==rational(case['column_deviation_squared_sum']),
            'Exact column variance identity fails')
    reference=[[F(0) if i<g and j<g else F(D,l) if (i<g)!=(j<g) else u
                for j in range(m)] for i in range(m)]
    e=[[F(a[i][j])-reference[i][j] for j in range(m)] for i in range(m)]
    require(all(sum(row)==0 for row in e),'Perturbation margins are not zero')
    require(all(sum(e[i][j] for i in row_group for j in col_group)==0
                for row_group in (range(g),range(g,m)) for col_group in (range(g),range(g,m))),
            'A perturbation block sum is nonzero')
    infinity=max(sum(abs(x) for x in row) for row in e)
    require(infinity==rational(case['perturbation_infinity_norm']) and infinity<=2*m,'Perturbation norm bound fails')
    # Ev identity for an unnormalized group vector (D,lambda): the first
    # group has zero residual, the second has (D-lambda)*(column_sum-t).
    require(all(sum(e[i][j] for j in range(g,m))==0 for i in range(g)), 'High-group residual nonzero')
    require(all(sum(e[g+i][j] for j in range(g))==deviations[i]
                and sum(e[g+i][j] for j in range(g,m))==-deviations[i] for i in range(l)),
            'Low-group residual identity fails')
    poly=list(map(rational,case['lambda_polynomial_ascending']))
    require(poly==[-D*t,t-Fdegree,F(1)],'Wrong relaxation polynomial')
    lo,hi=map(rational,case['lambda_interval'])
    evaluate=lambda x:x*x+(t-Fdegree)*x-D*t
    require(F(m*q+r,m)<=lo<hi<q+1 and hi-lo<=F(1,2**70),'Invalid relaxation interval')
    require(evaluate(lo)<0<evaluate(hi) and 2*lo+t-Fdegree>0,'Positive relaxation root not isolated')
    require(case['perron_group_ratio_interval']==[str(F(D)/hi),str(F(D)/lo)],'Wrong group-vector ratio interval')
    residual=max((D-lo)**2,(D-hi)**2)*variance/(g*D*D+l*lo*lo)
    require(residual==rational(case['residual_squared_upper'])<=F(1,4*q*q)
            ==rational(case['universal_residual_squared_upper']),'Residual upper bound fails')
    gap=F(1,4*q*q*(q-2*m))
    require(rational(case['norm_gap_upper'])==gap,'Wrong universal norm gap')
    upper=rational(case['matrix_norm_upper'])
    require(upper==lo+gap,'Wrong direct norm upper bound')
    numerator,denominator=upper.numerator,upper.denominator
    shifted=[[numerator*(i==j)-denominator*a[i][j] for j in range(m)] for i in range(m)]
    require(all(determinant([row[:k] for row in shifted[:k]])>0 for k in range(1,m+1)),
            'Direct rational positive-definiteness certificate fails')
    ratio=(lo/upper)**2
    theorem_ratio=1-F(1,2*q**3*(q-2*m))
    simplified=1-F(1,q**4)
    require(rational(case['relative_success_lower'])==ratio>=theorem_ratio
            ==rational(case['theorem_relative_success_lower'])>=simplified
            ==rational(case['simplified_relative_success_lower']),'Relative success bound fails')
    require(rational(case['absolute_success_loss_upper'])==F(1,q**6),'Absolute success bound differs')
    require(case['equitable_exact'] is (eta==0),'Incorrect exact-equitable flag')
    if eta==0:
        require(residual==0 and all(c==t for c in columns),'Equitable exactness fails')
    return {'m':m,'q':q,'r':r,'n':m*q+r,'dimension':m,'equitable_exact':eta==0,
            'eta':eta,'column_deviation_squared_sum':str(variance),
            'perturbation_infinity_norm':str(infinity),'norm_gap_upper':str(gap),
            'relative_success_lower':str(theorem_ratio),'positive_leading_minors':m}


def verify(data):
    if isinstance(data,(str,Path)):
        data=json.loads(Path(data).read_text())
    require(data['schema']=='rounded-spectral-gap-v1','Wrong schema')
    require(data['analytic_dependency']=='proofs/integer_gap_asymptotics.md','Wrong analytic dependency')
    require(len(data['instances'])==len(EXPECTED),'Exactly five instances required')
    cases=[check_case(case,expected) for case,expected in zip(data['instances'],EXPECTED)]
    return {'verified_rounded_gap_instances':5,'equitable_exact_instances':1,
            'cases':cases,'scope':'Exact finite constructions, perturbation identities and direct rational norm bounds; universal claims use the cited analytic proof.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('certificate',type=Path)
    args=parser.parse_args()
    print(json.dumps(verify(args.certificate),indent=2,sort_keys=True))
