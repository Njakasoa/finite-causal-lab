"""Universal margin projections and exposed hard transport supports, no IG scan."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import json
import signal
import sys
import time

FIBRES=((0,0),(1,0),(0,1),(1,1))
FACETS={
 '1000':[(0,1,0,0),(0,-1,0,1),(0,0,1,0),(0,0,-1,1),
         (1,0,0,0),(1,1,1,-1),(-1,-1,0,2),(-1,0,-1,2)],
 '1110':[(0,1,0,0),(0,-1,0,1),(0,0,1,0),(0,0,-1,1),
         (-1,0,0,2),(-1,-1,-1,3),(1,1,0,-1),(1,0,1,-1)]}
CORE={'1000':[(1,1,1,-1),(-1,-1,0,2),(-1,0,-1,2)],
      '1110':[(1,1,0,-1),(1,0,1,-1),(-1,-1,-1,3)]}
PATTERNS=[
 ('E1',((0,1),(0,)),F(1,2),(0,0),(1,-1),
    {(0,0):(1,-1,-1),(1,0):(0,1,0),(0,1):(0,0,1)}),
 ('E2',((1,),(0,1)),F(1,2),(1,-1),(1,0),
    {(1,0):(1,0,-1),(0,1):(1,-1,0),(1,1):(-1,1,1)}),
 ('E3',((1,2),(1,)),F(1,2),(1,0),(2,-1),
    {(1,0):(2,-1,-1),(2,0):(-1,1,0),(1,1):(0,0,1)}),
 ('E4',((2,),(1,2)),F(1,2),(2,-1),(2,0),
    {(2,0):(1,0,-1),(1,1):(2,-1,0),(2,1):(-2,1,1)}),
 ('E5',((1,2),(0,)),F(2),(1,-1),(2,-2),None),
 ('E6',((2,),(0,1)),F(2),(2,-2),(2,-1),None),
 ('P00',((0,1),(0,1)),F(0),(0,0),(1,0),None),
 ('P11',((1,2),(1,2)),F(0),(1,0),(2,0),None),
 ('P10',((1,2),(0,1)),F(1),(1,-1),(2,-1),None)]


def build():
    result=dict(schema='finite-causal-lab/hard-face-margins/v1',projections=[],line_patterns=[],exposures=[])
    substitution=((2,0,F(2,3),0,0),(0,1,0,F(-1,3),0),(1,0,F(-2,3),0,0),(0,0,0,0,1))
    for motif in ('1000','1110'):
        bits=list(map(int,motif))
        vertices=sorted((I+n//2,J,K) for I,(J,K) in zip(bits,FIBRES) for n in (0,2))
        lower=[(0,0,0,0),(0,2,2,-2)]
        upper=[(0,2,0,0),(0,0,2,0)]
        lower.append((2,2,2,-4) if motif=='1000' else (-2,0,0,2))
        upper.append((2,2,2,-2) if motif=='1000' else (-2,0,0,4))
        canonical=[[sum(F(a)*row[i] for a,row in zip(f,substitution)) for i in range(5)] for f in CORE[motif]]
        result['projections'].append(dict(motif=motif,vertices=vertices,facets=FACETS[motif],
            theta_lower=lower,theta_upper=upper,core_facets=CORE[motif],canonical_core=canonical))
    for name,states,ratio,lo,hi,masses in PATTERNS:
        result['line_patterns'].append(dict(name=name,states=states,w_over_x=ratio,mean_lower=lo,mean_upper=hi,
            masses=[] if masses is None else [dict(column=k,coefficients=v) for k,v in sorted(masses.items())]))
    for motif in ('1000','1110'):
        x=F(1,4); z=u=F(1,8); a=x*z; b=x*u; c=z*u
        cl,pi,kappa,rho=(-c,c,c,c) if motif=='1000' else (-a-b+c,a+b-c,a,b)
        for name,states,ratio,lo,hi,masses in PATTERNS:
            w=x*ratio
            L=next(i for i,state in enumerate(states) if len(state)==2); epsilon=states[L][0]
            y=w*L+epsilon*x-pi/x
            intercepts=[min(x*x*int(n==2)-x*y*n+x*w*n*L-pi*n for n in range(3)) for L in range(2)]
            dual=[cl,intercepts[0],pi,kappa,rho,intercepts[1]-intercepts[0]]
            active=['C'+str(I)+str(J)+str(K) for I,(J,K) in zip(map(int,motif),FIBRES)]
            active+=['L'+str(n)+str(L) for L,state in enumerate(states) for n in state]
            result['exposures'].append(dict(motif=motif,pattern=name,potential=[x,y,z,u,w],dual=dual,active=sorted(active)))
    return result


if __name__=='__main__':
    signal.alarm(580); start=time.monotonic()
    Path(sys.argv[1]).write_text(json.dumps(build(),default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='constructed',seconds=time.monotonic()-start)))
