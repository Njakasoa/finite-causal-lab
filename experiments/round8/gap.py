"""Rational rounded matrices for five instances of the spectral gap theorem."""
import argparse
from fractions import Fraction as F
import json
from pathlib import Path

INSTANCES=((5,21,2),(7,28,3),(7,29,5),(10,40,4),(6,24,3))


def build_case(m,q,r):
    if r*(q+1)<=(m-r)*q:
        g,D,l,Fdegree=r,q+1,m-r,q
    else:
        g,D,l,Fdegree=m-r,q,r,q+1
    t=F(g*D,l)
    eta=(g*D)%l
    u=(Fdegree-t)/l
    floor_u=u.numerator//u.denominator
    k,b=divmod(D,l)
    cross=[[k+sum(a%l==j for a in range(i*b,(i+1)*b)) for j in range(l)] for i in range(g)]
    columns=[sum(row[j] for row in cross) for j in range(l)]
    lower=[[floor_u+(Fdegree-columns[i]-l*floor_u if i==j else 0)
            for j in range(l)] for i in range(l)]
    matrix=[[0]*g+row for row in cross]
    matrix += [[cross[i][j] for i in range(g)]+lower[j] for j in range(l)]
    reference=[[F(0) if i<g and j<g else F(D,l) if (i<g)!=(j<g) else u
                for j in range(m)] for i in range(m)]
    perturbation=[[F(matrix[i][j])-reference[i][j] for j in range(m)] for i in range(m)]
    infinity=max(sum(abs(x) for x in row) for row in perturbation)
    lo,hi=F(q),F(q+1)
    for _ in range(80):
        middle=(lo+hi)/2
        if middle*middle-(Fdegree-t)*middle-D*t<0:
            lo=middle
        else:
            hi=middle
    variance=F(eta*(l-eta),l)
    residual_upper=max((D-lo)**2,(D-hi)**2)*variance/(g*D*D+l*lo*lo)
    theorem_gap=F(1,4*q*q*(q-2*m))
    norm_upper=lo+theorem_gap
    ratio_lower=(lo/norm_upper)**2
    return {'m':m,'q':q,'r':r,'n':m*q+r,'g':g,'l':l,'D':D,'F':Fdegree,
            't':str(t),'eta':eta,'u':str(u),'floor_u':floor_u,
            'matrix':matrix,'cross_column_sums':columns,
            'column_deviation_squared_sum':str(variance),
            'perturbation_infinity_norm':str(infinity),
            'lambda_polynomial_ascending':[str(-D*t),str(t-Fdegree),'1'],
            'lambda_interval':[str(lo),str(hi)],
            'perron_group_ratio_interval':[str(F(D)/hi),str(F(D)/lo)],
            'residual_squared_upper':str(residual_upper),
            'universal_residual_squared_upper':str(F(1,4*q*q)),
            'norm_gap_upper':str(theorem_gap),'matrix_norm_upper':str(norm_upper),
            'relative_success_lower':str(ratio_lower),
            'theorem_relative_success_lower':str(1-F(1,2*q**3*(q-2*m))),
            'simplified_relative_success_lower':str(1-F(1,q**4)),
            'absolute_success_loss_upper':str(F(1,q**6)),
            'equitable_exact':eta==0}


def build():
    return {'schema':'rounded-spectral-gap-v1','instances':[build_case(*values) for values in INSTANCES],
            'analytic_dependency':'proofs/integer_gap_asymptotics.md',
            'scope':'Finite rational matrix constructions and exact upper bounds; global comparison to all simulators uses the analytic relaxation theorem.'}


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    with args.output.open('x') as stream:
        stream.write(json.dumps(build(),indent=2,sort_keys=True)+'\n')
