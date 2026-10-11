"""Explore exact radial residual after y,z elimination on the relaxed order triangle."""
from pathlib import Path
from fractions import Fraction as F
from math import comb
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round45_planar'))
from planar_model import build,plus,times,scaled,variable,constant
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from certificate_tools import chart_certificate,digest

def residual(model):
    nu=variable(5)
    q=plus(times(model['beta'],plus(model['psi'][1],times(nu,model['psi'][3]))),scaled(times(plus(model['b4'][1],times(nu,model['b4'][3])),model['gamma']),-1),model['Theta'])
    assert max(k[4] for k in q)==1
    return q

def coefficients(poly):
    degree=max(k[4] for k in poly);result=[]
    for j in range(degree+1):
        row={}
        for key,value in poly.items():
            i=key[4]
            if i>j:continue
            k=key[:4]+(key[5]+i,)
            row[k]=row.get(k,F(0))+value*F(comb(j,i),comb(degree,i))
        row={k:v for k,v in row.items() if v}
        minimum=tuple(min(k[i] for k in row) if i<4 else 0 for i in range(5))
        row={tuple(k[i]-minimum[i] for i in range(5)):v for k,v in row.items()}
        result.append((minimum,row))
    return result

def main():
    signal.alarm(550);start=time.monotonic();records=[]
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B']
    for d in domains:
        rows=[]
        for index,(minimum,poly) in enumerate(coefficients(residual(build(d['s'],d['triangle'])))):
            charts=[]
            for ids in d['simplices']:
                vs=[tuple(map(F,d['vertices'][j])) for j in ids]
                result=chart_certificate(poly,vs,F(1,3),F(1),False)
                charts.append(dict(vertex_indices=ids,**result))
            rows.append(dict(lambda_bernstein_index=index,positive_monomial=minimum,charts=charts))
            print(json.dumps(dict(s=d['s'],triangle=d['triangle'],lambda_index=index,nonnegative=sum(not c['negative_examples'] for c in charts),nonpositive=sum(c['positive_count']==0 for c in charts),total=len(charts))),flush=True)
        records.append(dict(s=d['s'],triangle=d['triangle'],rows=rows))
        Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exploration only: radial residual Q=beta(psi_X+nu psi_u)-(b_X+nu b_u)V+Theta must vanish; tensor Bernstein in lambda/nu and nu in [1/3,1]. Mixed coefficients do not establish a physical root.',records=records,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
