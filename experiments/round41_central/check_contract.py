"""Exact support/margin/complement contract; no stationary scan."""
from pathlib import Path
import argparse, json, signal, sys, time
from order_certificate import ROOT, cells
sys.path.insert(0,str(ROOT/'experiments/round39_central'))
from phase_tables import supports, RHS


def require(condition,message):
    if not condition: raise ValueError(message)


def column(kind,indices):
    if kind=='cube':
        I,J,K=indices;return (1,0,J,K,0,I)
    n,L=indices;return (0,1,0,0,L,n)


def rank(matrix):
    from fractions import Fraction as F
    work=[list(map(F,row)) for row in matrix];pivot=0
    for j in range(len(work[0])):
        i=next((i for i in range(pivot,len(work)) if work[i][j]),None)
        if i is None: continue
        work[i],work[pivot]=work[pivot],work[i];scale=work[pivot][j]
        work[pivot]=[v/scale for v in work[pivot]]
        for i in range(pivot+1,len(work)):
            scale=work[i][j];work[i]=[v-scale*w for v,w in zip(work[i],work[pivot])]
        pivot+=1
        if pivot==len(work): break
    return pivot


def check():
    rows=[]
    for triangle in ('low','high'):
        target=[(c['kind'],tuple(c['indices'])) for c in cells(triangle)]
        events,actual=supports('1000','A>B',triangle,6)
        require(events[3]=='p01' and actual==target,'exact p01 support contract')
        weights=([(2,-2,0,0,-2),(0,2,0,0,0),(0,0,0,0,2)] if triangle=='low' else
                 [(2,0,0,0,-2),(2,-2,0,0,0),(-2,2,0,0,2)])
        weights += [(1,0,0,-1,0)]
        weights += [(3,0,-4,0,0),(-3,0,4,1,0)] if triangle=='low' else [(5,-2,-4,0,-2),(-5,2,4,1,2)]
        matrix=[[column(*cell)[i] for cell in target] for i in range(6)]
        require(rank(matrix)==6,'unique six-marginal solution')
        for i in range(6):
            got=[sum(matrix[i][j]*weights[j][k] for j in range(6)) for k in range(5)]
            require(got==RHS[i],'manual affine masses solve complete marginal identities')
        included=[]
        for phase in range(-1,14):
            _,source=supports('1000','A>B',triangle,phase)
            if set(source)<=set(target): included.append(phase)
        require(included==[5,6,7],'exact adjacent-phase inclusion')
        _,lambda_cells=supports('1000','A>B',triangle,4)
        _,p10_cells=supports('1000','A>B',triangle,8)
        require(set(target[:4]+target[4:5])<=set(lambda_cells),'omega0 boundary contained in TP39')
        require(set(target[:4]+target[5:])<=set(p10_cells),'line01 zero boundary contained in CL40')
        complement=[(kind,tuple(1-v for v in indices)) if kind=='cube' else
                    (kind,(2-indices[0],1-indices[1])) for kind,indices in target]
        other='high' if triangle=='low' else 'low'
        _,expected=supports('1110','A>B',other,6)
        require(set(complement)==set(expected),'complementary1110 p10 closed support')
        rows.append({'triangle':triangle,'rank':6,'margin_identities':6,'included_phases':included,
                     'boundary_inclusions':2,'complement_identity':True})
    return {'status':'PASS','scope':'manual six-column affine masses, unique margins, adjacent supports and exact mark complement',
            'rows':rows,'margin_identities':12,'included_phases':6,'boundary_inclusions':4,'complement_identities':2}


def main():
    signal.alarm(530);p=argparse.ArgumentParser();p.add_argument('--report',type=Path);args=p.parse_args();start=time.monotonic()
    result=check();result['elapsed_seconds']=time.monotonic()-start
    out=args.report or Path(__file__).with_name('contract_verification.json')
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n');print(json.dumps(result,sort_keys=True))


if __name__=='__main__':main()
