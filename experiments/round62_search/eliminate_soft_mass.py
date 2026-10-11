"""Exact symbolic elimination of phi; coefficients in (1, alpha,rho,s/l,s/r)."""
from fractions import Fraction as F
from math import gcd,lcm
from pathlib import Path
import argparse,hashlib,json,signal
ROOT=Path(__file__).resolve().parents[2];HERE=Path(__file__).resolve().parent
SOURCE=ROOT/'experiments/round51/soft_orders.json'
EXPECTED={
78:[(-2,1,3,0,1),(0,0,1,0,1),(0,1,0,-1,0),(0,1,0,0,0),(1,-1,-1,0,-1),(1,-1,0,1,0),(1,0,-1,0,0)],
79:[(-1,0,2,0,0),(-1,1,1,0,1),(0,1,0,-1,0),(1,-1,0,0,0),(1,-1,0,1,0),(1,0,-1,0,-1),(3,-1,-3,0,-1)],
218:[(-1,1,3,0,1),(0,0,1,0,1),(0,1,0,-1,0),(0,1,0,0,0),(1,-1,-1,0,-1),(1,-1,0,1,0),(1,0,-2,0,0)],
219:[(-1,1,1,0,1),(0,0,1,0,0),(0,1,0,-1,0),(1,-1,0,0,0),(1,-1,0,1,0),(1,0,-1,0,-1),(2,-1,-3,0,-1)]}


def normalize(v):
    factor=lcm(*(x.denominator for x in v));integers=[int(x*factor) for x in v];divisor=gcd(*integers)
    assert divisor>0
    return tuple(x//divisor for x in integers)


def build():
    data=json.loads(SOURCE.read_text());cases=[]
    for index in (78,79,218,219):
        data_row=data['supports'][index]
        assert len(data_row['kernel'])==1
        rows=[]
        for part,k in zip(data_row['particular'],data_row['kernel'][0]):
            v=list(map(F,part))
            rows.append(([v[0],v[1]+v[3],v[2]+v[4],-v[3],v[4]],F(k)))
        assert any(k>0 for _,k in rows) and any(k<0 for _,k in rows)
        generated=[]
        for i,(a,k) in enumerate(rows):
            if not k:generated.append({'sources':[i],'coefficients':normalize(a)})
            if k>0:
                for j,(b,t) in enumerate(rows):
                    if t<0:generated.append({'sources':[i,j],'coefficients':normalize([u/k-v/t for u,v in zip(a,b)])})
        facets=sorted({tuple(r['coefficients']) for r in generated})
        assert facets==EXPECTED[index]
        cases.append({'index':index,'weight_rows':rows,'generated':generated,'facets':facets})
    return {'status':'PASS_EXACT_SYMBOLIC_PHI_ELIMINATION','source_sha256':hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
            'coordinates':['1','alpha','rho','s/l','s/r'],'relation':'every facet dot coordinates >= 0',
            'scope':'equivalent to existence of nonnegative soft weights on the specified support; not energetic stationarity','cases':cases}

if __name__=='__main__':
    signal.alarm(540);parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'soft_facets.json');args=parser.parse_args();out=build();args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'status':out['status'],'cards':len(out['cases']),'facets':sum(len(c['facets']) for c in out['cases'])}))
