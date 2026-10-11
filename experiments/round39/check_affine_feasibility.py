"""Independent exact checker for affine phase feasibility certificates.

Consumes already independently verified phase_tables.json. Imports neither
Fourier-Motzkin producer nor phase constructor nor stationarity code.
"""
from fractions import Fraction as F
from pathlib import Path
import json,sys,signal

def constraints(row,table):
    s=row['s'];zero=[F(0)]*6
    def v(*args):return list(map(F,args))
    def plus(*rows):return [sum(x) for x in zip(*rows)]
    def mul(k,row):return [k*x for x in row]
    C=v(1,0,0,0,0,0);a=v(0,1,0,0,0,0);r=v(0,0,1,0,0,0);p=v(0,0,0,1,0,0);q=v(0,0,0,0,1,0)
    als=plus(a,mul(-s,p));rhs=plus(r,mul(s,q))
    cs=[(p,True),(q,True),(plus(mul(2,p),mul(-1,q)),True),(plus(mul(2,q),mul(-1,p)),True)]
    cs.extend((x,False) for x in [plus(a,mul(-max(1,1+s),p)),plus(C,mul(-1,a),mul(-max(1,1-s),p)),plus(r,mul(-max(1,1-s),q)),plus(C,mul(-1,r),mul(-max(1,1+s),q))])
    aa,rr,ss,hh=a,r,als,rhs
    mu=plus(mul(2,a),r,mul(F(-2*s,3),p),mul(F(s,3),q))
    if row['motif']=='1110':aa,rr,ss,hh=[plus(C,mul(-1,x)) for x in (aa,rr,ss,hh)];mu=plus(mul(3,C),mul(-1,mu))
    lo=[zero,plus(mul(2,rr),mul(2,ss),mul(-2,C)),plus(mul(3,mu),mul(-4,C))]
    hi=[mul(2,rr),mul(2,ss),plus(mul(3,mu),mul(-3,C))]
    cs.extend((plus(y,mul(-1,x)),False) for x in lo for y in hi)
    tri=plus(C,mul(-1,a),mul(-1,rhs))
    cs.append((tri if row['triangle']=='low' else mul(-1,tri),False))
    point=[C,a,r,als,rhs]
    for i,coeff in enumerate(table['particular']):
        poly=plus(*[mul(F(c),x) for c,x in zip(coeff,point)])
        if table['kernel']:poly[5]=F(table['kernel'][0][i])
        cs.append((poly,False))
    for coeff in table['consistency']:
        poly=plus(*[mul(F(c),x) for c,x in zip(coeff,point)]);cs.extend([(poly,False),(mul(-1,poly),False)])
    return cs

def audit(doc,tables):
    fields=('motif','ordering','triangle','phase');mapping={tuple(x[k] for k in fields):x for x in tables['phases']};seen=set();excluded=feasible=0
    assert len(doc['records'])==240
    for row in doc['records']:
        key=tuple(row[k] for k in fields);assert key in mapping and row['s'] in (-1,1) and key+(row['s'],) not in seen;seen.add(key+(row['s'],))
        initial=constraints(row,mapping[key]);assert len(initial)==len(row['inequality_names'])
        if row['status']=='INFEASIBLE_EXACT':
            weights={int(i):F(c) for i,c in row['farkas'].items()};assert weights and all(0<=i<len(initial) and c>=0 for i,c in weights.items())
            total=[sum(c*initial[i][0][j] for i,c in weights.items()) for j in range(6)]
            assert not any(total[1:]) and total[0]==F(row['constant'])
            assert total[0]<0 or total[0]==0 and any(c>0 and initial[i][1] for i,c in weights.items())
            excluded+=1
        else:
            assert row['status']=='RELAXATION_FEASIBLE_ONLY';point=[F(1)]+list(map(F,row['point']));assert len(point)==6
            for poly,strict in initial:
                value=sum(x*y for x,y in zip(poly,point));assert value>0 if strict else value>=0
            feasible+=1
    assert excluded==doc['summary']['excluded'] and feasible==doc['summary']['relaxation_feasible']
    return {'status':'PASS','excluded_phases_with_exact_farkas':excluded,'relaxation_points_checked':feasible,'scope':'all affine size and margin constraints; feasible points are not integer/CP realizations or energetic saddles'}

if __name__=='__main__':
    signal.alarm(470);doc=json.loads(Path(sys.argv[1]).read_text());tables=json.loads(Path(sys.argv[2]).read_text());result=audit(doc,tables);Path(sys.argv[3]).write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2))
