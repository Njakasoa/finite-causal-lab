"""Finite independent reconstruction audit against the frozen round38 matrix.

Signed masses are permitted here: identities, not saddle admissibility,
are checked. This audit does not infer a universal theorem from samples.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import json,sys,signal
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT));sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from experiments.round38_central import model as frozen
import stationarity as new

RAW=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),(0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
def val(poly,x):
    ans=F(0)
    for v in reversed(poly):ans=ans*x+v
    return ans

def check(pars,doc,rec,lam,xi):
    D=val(doc['D'],lam);den=val(rec['mass_denominator'],lam)
    if not D or not den:return False
    M,b,cells=frozen.matrices(*pars)
    for layer,counts,weight,row in cells:
        for i,j in product(range(5),repeat=2):M[i][j]+=weight*row[i]*row[j]
    margins={1:[F(0)]*8,2:[F(0)]*8}
    for cell in rec['masses']:
        layer,kind,ids=cell['layer'],cell['kind'],cell['indices']
        if kind=='cube':
            I,J,K=ids;word=(I,2+J,4+K) if layer==1 else (J,2+I,6+K)
        else:
            n,L=ids;word=tuple([1]*n+[0]*(2-n)+[6+L]) if layer==1 else tuple([3]*n+[2]*(2-n)+[4+L])
        weight=(val(cell['constant'],lam)+xi*val(cell['xi_coefficient'],lam))/den
        for index in word:margins[layer][index]+=weight
        row=[sum(RAW[index][i] for index in word) for i in range(5)]
        for i,j in product(range(5),repeat=2):M[i][j]-=weight*row[i]*row[j]
    expected={1:[F(0)]*8,2:[F(0)]*8}
    for layer,counts,weight,row in cells:
        for index,count in enumerate(counts):expected[layer][index]+=weight*count
    assert margins==expected,'full reconstructed layer margins disagree'
    v=[val(p,lam)/D for p in rec['Vn']]
    residual=[sum(M[i][j]*v[j] for j in range(5))-b[i] for i in range(5)]
    assert residual==[val(p,lam)/(D*den) for p in rec['residual_numerators']],'full projected stationarity identity disagrees'
    assert residual[1]==residual[4]==0
    return True

def main():
    diagnostic=json.loads((ROOT/'experiments/round39_central/analyze_profiles.json').read_text());records=[];checks=0;singular=0
    for profile in diagnostic['profiles']:
        pars=tuple(profile['parameters']);par=new.parameters(*pars)
        for row in profile['rows']:
            doc=new.reduction(par,row['motif'],row['ordering'],row['triangle'],row['phase']);rec=new.reconstruction_polynomials(doc)
            count=0
            for lam in (F(1,4),F(3,8),F(2,3)):
                for xi in (F(0),F(1),F(2,7)):
                    ok=check(pars,doc,rec,lam,xi);count+=ok;singular+=not ok
            checks+=count;records.append({'parameters':pars,'motif':row['motif'],'ordering':row['ordering'],'phase':row['phase'],'rational_identity_checks':count})
    result={'status':'PASS','scope':'finite exact rational identity checks against frozen round38 model; signed masses allowed; no global saddle or universal exclusion','phase_count':len(records),'identity_checks':checks,'singular_samples_skipped':singular,'records':records}
    Path(sys.argv[1]).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='records'},indent=2))
if __name__=='__main__':signal.alarm(470);main()
