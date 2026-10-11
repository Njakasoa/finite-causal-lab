"""Direct root reconstruction of categorical Farkas identities, without leaf imports."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse, json, signal
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def counts(layer,kind,cell):
    c=[0]*8
    if kind=='cube':
        i,j,k=cell
        marks=((0,i),(2,j),(4,k)) if layer==1 else ((2,i),(0,j),(6,k))
        for off,mark in marks:c[off+mark]+=1
    else:
        n,mark=cell;off,single=(0,6) if layer==1 else (2,4)
        c[off]=2-n;c[off+1]=n;c[single+mark]=1
    assert sum(c)==3
    return tuple(c)

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(c,a):return tuple(c*x for x in a)

def targets(layer,sign):
    one=(F(1),F(0),F(0),F(0),F(0));alpha=(F(0),F(1),F(0),F(0),F(0));rho=(F(0),F(0),F(1),F(0),F(0))
    alphas=add(alpha,(F(0),F(0),F(0),F(-sign),F(0)))
    rhos=add(rho,(F(0),F(0),F(0),F(0),F(sign)))
    values=(alpha,rho,alphas,rhos);totals=(4,2,2,1) if layer==1 else (2,4,1,2)
    out=[]
    for total,value in zip(totals,values):out.extend((scale(F(total),add(one,scale(F(-1),value))),scale(F(total),value)))
    return out

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'margin_covector_verification.json');args=ap.parse_args()
    p=ROOT/'experiments/round74_analytic/margin_certificate.json';data=json.loads(p.read_text())
    source=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports']
    expected={(49,-1),(51,-1),(109,1),(145,-1),(165,-1),(189,-1),(191,-1),(193,-1),(207,-1),(209,-1)}
    assert {(r['index'],r['sign']) for r in data['certificates']}==expected
    rows=[]
    for row in data['certificates']:
        ix,sign=row['index'],row['sign'];eh,lh,order=row['context']
        other=2*eh if eh==lh else (1 if order<0 else 2*lh)
        hard=[['cube',list(cell)] for cell in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]
        hard += [['line',[eh,lh]],['line',[eh+1,lh]],['line',[other,1-lh]]]
        assert row['cells'][0]==hard and row['cells'][1]==source[ix]['cells']
        weights=[];target=(F(0),)*5
        for layer,(cells,dual) in enumerate(zip(row['cells'],row['duals']),1):
            dual=tuple(map(F,dual));assert len(dual)==8
            for kind,cell in cells:
                weight=sum(x*y for x,y in zip(dual,counts(layer,kind,cell)))
                assert weight>=0;weights.append(weight)
            for coefficient,rhs in zip(dual,targets(layer,sign)):target=add(target,scale(coefficient,rhs))
        assert weights==list(map(F,row['weights'])) and target==tuple(map(F,row['target']))
        assert target[:3]==(F(0),)*3 and target[3]<=0 and target[4]<=0 and target[3]+target[4]<0
        rows.append({'index':ix,'sign':sign,'negative_target_p_q':[str(x) for x in target[3:]],'positive_mass_weights':sum(w>0 for w in weights),'fourteen_weights_verified':True})
    out={'status':'PASS_DIRECT_CATEGORICAL_FARKAS_IDENTITIES','signed_branches':len(rows),'identities':rows,
         'scope':'Seven-cell marginal supports only; any global diagonal completion must be justified separately by the certified dual support and DL65.',
         'probabilities_arithmetic':'Python standard Fraction','energy_stationarity_used':False,
         'sha256':{str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest(),'check_margin_covectors.py':sha256(Path(__file__).read_bytes()).hexdigest()}}
    args.output.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':out['status'],'signed_branches':len(rows)},sort_keys=True))
if __name__=='__main__':main()
