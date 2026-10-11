"""Review the rational point suggested by a negative profile coefficient."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal
from experiments.round68_review.full_stationarity import mass_polynomials
from experiments.round69_construct.check import fixed,resultant,primitive,affine,inverse_tensor_bernstein


def main():
    signal.alarm(540)
    point=(F(1,12),F(97,120),F(1,12),F(11,120))
    data=mass_polynomials(114,-1,1,0,1)
    E=resultant(fixed(data['angular'],point),fixed(data['radial'],point),1)
    C=data['c_scale'].evaluate(point+(F(0),F(0)));factor=36*C*(point[2]+point[3]);assert factor>0
    Q={key:value/factor for key,value in E.items()}
    power=affine(Q,((F(1,2),F(1)),));degree=max(key[0] for key in Q)
    B={(i,):sum((power.get((j,),F(0))*F(comb(i,j),comb(degree,j)) for j in range(i+1)),F(0)) for i in range(degree+1)}
    assert inverse_tensor_bernstein(B,(degree,))==power and all(value>0 for value in B.values())
    out={'status':'PASS_RELAXED_RATIONAL_POINT_POSITIVE_RESULTANT','index':114,'sign':-1,'context':[1,0,1],'simplex':[0,1,2,3,18],'barycentric_weights':['2/5','2/5','0','1/5','0'],'point':list(map(str,point)),'l_r_a0_b0':['12','120/11','1','97/11'],'integer_CP_profile':False,'Q_polynomial':[str(Q.get((i,),F(0))) for i in range(degree+1)],'Q_at_a_1':str(sum(Q.values())),'univariate_bernstein':[str(B[(i,)]) for i in range(degree+1)],'minimum_bernstein':str(min(B.values())),'scope':'The rational barycentric point associated with a negative profile Bernstein coefficient is not a counterexample to Q positivity. This fact does not certify the complete profile cell.'}
    (Path(__file__).resolve().parent/'point_review.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))


if __name__=='__main__':main()
