"""Exact witnesses for the fixed-profile two-mode classification VP."""
from fractions import Fraction as F
from math import lcm
from pathlib import Path
import json,signal,sys


def build():
    cases=[]
    for a in range(-4,5):
        for b in range(-4,5):
            s,t=sorted((abs(a),abs(b)));sign=(a*b>0)-(a*b<0)
            rho=-sign*min(F(s,t),F(1,2)) if t else F(0)
            face=-F(sign,2) if sign else rho
            def matrix(v):return [[F(1,4)+v/2,F(1,4)-v/2,F(1,2)],
                                  [F(1,4)-v/2,F(1,4)+v/2,F(1,2)],
                                  [F(1,2),F(1,2),F(0)]]
            B=matrix(rho);BF=matrix(face);den=1-rho*rho
            hA=(a+rho*b)/den;hB=(b+rho*a)/den
            h=[hA,-hA,F(0),hB,-hB,F(0)]
            value=2*(a*hA+b*hB);facevalue=2*(a*a+b*b+2*face*a*b)/(1-face*face)
            q=max(13,2*t+1);d=(q-1)//2
            rows=[d+a,d-a];cols=[d+b,d-b];x=max(0,rows[0]-cols[1])
            seed=[[x,rows[0]-x,q-rows[0]],
                  [cols[0]-x,rows[1]-cols[0]+x,q-rows[1]],
                  [q-cols[0],q-cols[1],0]]
            period=lcm(2,*(v.denominator for row in B for v in row))
            cases.append(dict(a=a,b=b,rho=str(rho),face_rho=str(face),B=[[str(v) for v in row] for row in B],
                              inverse=list(map(str,h)),energy=str(value),face_energy=str(facevalue),
                              variance=str(2*(a*a+b*b)+4*rho*a*b),face_variance=str(2*(a*a+b*b)+4*face*a*b),
                              q0=q,seed=seed,period=period))
    return dict(schema=1,parameters=dict(m=3,T=2,r=1,q_parity='odd',a=range(-4,5).__repr__(),b='same'),
                cases=cases,scope='fixed profiles; nonminimal escape is not a global integer optimum')


if __name__=='__main__':
    signal.alarm(590)
    with Path(sys.argv[1]).open('x') as f:f.write(json.dumps(build(),sort_keys=True,indent=2)+'\n')
