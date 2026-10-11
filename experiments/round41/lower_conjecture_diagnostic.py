"""Exact finite diagnostics: a negative critical polynomial is not a saddle."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model

def evaluate(poly,point):
    powers=[{i:x**i for i in {k[j] for k in poly}} for j,x in enumerate(point)]
    value=F(0)
    for key,c in poly.items():
        for j,k in enumerate(key):c*=powers[j][k]
        value+=c
    return value

def main():
    signal.alarm(550);start=time.monotonic();rows=[]
    domains=json.loads((ROOT/'experiments/round41/lower_domains.json').read_text())['domains']
    for dom in domains:
        model=full_model(dom['s'],'low','A<B',dom['event'])
        vertices=[tuple(map(F,v)) for v in dom['vertices']]
        center=tuple(sum(v[j] for v in vertices)/len(vertices) for j in range(4))
        points=[center]+[tuple((x+y)/2 for x,y in zip(v,center)) for v in vertices]
        finite=set()
        for al,ro,p,q in points:
            for scale in (1,2,4,10):
                l=round(scale/p);r=round(scale/q);a=round(al*l);b=round(ro*r)
                if min(l,r)<=0:continue
                point=(F(a,l),F(b,r),F(1,l),F(1,r))
                if 2*l<=r or 2*r<=l:continue
                if not all(F(row[0])+sum(F(x)*y for x,y in zip(row[1:],point))>=0 for _,row in dom['inequalities']):continue
                finite.add((l,r,a,b))
        negatives=[];tested=0
        for l,r,a,b in sorted(finite):
            for lam in (F(1,100),F(1,4),F(1,2),F(3,4),F(99,100)):
                point=(F(a,l),F(b,r),F(1,l),F(1,r),lam);value=evaluate(model['critical'],point);tested+=1
                if value<0:
                    vals={name:evaluate(model[name],point) for name in ('D','NX','NU')}
                    negatives.append(dict(l=l,r=r,a=a,b=b,s=dom['s'],lambda_value=str(lam),critical=str(value),**{k:str(v) for k,v in vals.items()}))
                    break
            if negatives:break
        row=dict(event=dom['event'],s=dom['s'],tested=tested,finite_profiles=len(finite),negative_examples=negatives)
        rows.append(row);print(dom['event'],dom['s'],tested,len(negatives),flush=True)
    result=dict(scope='Finite integer profiles of necessary relaxation only; no IG congruence, stationary or CP witness inferred',records=rows,elapsed_seconds=time.monotonic()-start)
    Path(__file__).with_suffix('.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
