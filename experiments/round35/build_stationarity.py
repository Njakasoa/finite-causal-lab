"""Small universal coefficient certificate for ST; no parameter scan."""
from pathlib import Path
from itertools import product
import json,signal,sys

def build():
    rows=[]
    for motif in ('1000','1110'):
        for L,e in product(range(2),repeat=2):
            p=[1,0,0,-1] if motif=='1000' else [1,-1,-1,1]
            p[1]+=e;p[2]+=L
            corners=[p[0]+a*p[1]+b*p[2]+a*b*p[3]for a,b in [(0,0),(1,0),(0,1),(1,1)]]
            rows.append(dict(motif=motif,L=L,epsilon=e,coefficients=p,
                bernstein=corners,lower=min(corners),upper=max(corners)))
    return dict(schema='finite-causal-lab/singleton-stationarity/v1',
        scope='universal coefficient controls; no IG instance claimed',
        parameter_forms=dict(c=[2,-1],h=[-1,2]),
        singleton_layers=dict(high=[[2,0],[1,1]],low=[[1,1],[0,2]]),
        bound_numerators=dict(high=[[0,3],[-2,-2],[2,-4]],low=[[3,0],[-4,2],[-2,-2]]),
        bilinear_rows=rows,
        hard_forms={'1000':[[-1,1,0,0],[0,0,0,1]],'1110':[[-1,1,1,1],[0,0,0,-1]]},
        ranks={'1000':[4,3],'1110':[4,3]},
        compatible_difference_relations=[[0,1,-1],[1,-1,-1]],
        single_pair_ranks=[3,3,0],rational_factors=["1/4","3/4"])
if __name__=='__main__':
    signal.alarm(470)
    p=Path(sys.argv[1])if len(sys.argv)>1 else Path(__file__).with_name('stationarity_certificate.json')
    p.write_text(json.dumps(build(),indent=2,sort_keys=True)+'\n')
