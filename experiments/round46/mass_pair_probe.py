"""Motivated two-inequality Farkas tests anchored at eta(0)<0.

E=e0+e1 lambda>=0 implies e1>0 and L=-e0/e1<=lambda<=nu.
If A(nu)<0 and R=A0 e1-A1 e0<0, affine A is negative on [L,nu].
Explore the remaining hard masses and ST, never infer sign from mixed coefficients.
"""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round45'))
from eta_window_probe import windows,full_model
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from polynomial_exact import plus,times,scaled,variable,constant
from certificate_tools import chart_certificate,strip_positive_size,digest

def forms(model,s):
    _,w=windows(model);b=model['b'];th=w['theta'];eta=w['eta'];psi=w['psi'];be=w['beta'];V=w['V'];tau=model['hardfactor']
    al,r,p,q,nu=[variable(i) for i in range(5)];one=constant(1);total=plus(p,q)
    als=plus(al,scaled(p,-s));rhs=plus(r,scaled(q,s));v0=plus(scaled(al,6),scaled(r,3),scaled(p,-2*s),scaled(q,s),constant(-3))
    yz=plus(times(psi[1][0],psi[2][1]),scaled(times(psi[1][1],psi[2][0]),-1))
    J=plus(times(b[4],yz),scaled(times(th[0],psi[4][1]),-1),times(th[1],psi[4][0]))
    K=plus(scaled(times(V[0],psi[4][1]),-1),times(V[1],psi[4][0]),yz)
    out={}
    masses=[('cube100',plus(constant(2),scaled(r,-2),scaled(als,-2)),1,0),('cube010',scaled(r,2),-1,0),('cube001',scaled(als,2),-1,0),('cube011',{},1,0),('line10',plus(one,scaled(rhs,-1)),0,-1),('line01',plus(rhs,scaled(v0,-1)),1,1),('line11',v0,-1,-1)]
    for name,c,d,e in masses:
        A=[plus(times(tau,c,be) if i==0 else {},scaled(th[i],d),scaled(eta[i],e)) for i in (0,1)]
        R=plus(times(tau,c,eta[1]),scaled(J,d))
        assert plus(times(A[0],eta[1]),scaled(times(A[1],eta[0]),-1))==times(be,R)
        out[name]=(A,R)
    for name,c0,c1,k in [('X_half',scaled(total,-6),{},F(1)),('ST_u',scaled(times(total,plus(scaled(times(q,nu),3),scaled(q,2),scaled(p,-1))),6),scaled(times(total,total),6),scaled(q,-3)),('ST_w',scaled(times(total,plus(scaled(p,4),q)),6),scaled(times(total,plus(scaled(p,2),scaled(q,-1))),6),scaled(p,-3))]:
        factor=constant(k) if isinstance(k,F) else k
        A=[plus(times(c,be),times(factor,V[i])) for i,c in enumerate((c0,c1))]
        R=plus(times(c0,eta[1]),scaled(times(c1,eta[0]),-1),times(factor,K))
        assert plus(times(A[0],eta[1]),scaled(times(A[1],eta[0]),-1))==times(be,R)
        out[name]=(A,R)
    return out

def reduce(poly):
    minima=tuple(min(k[i] for k in poly) if i<4 else 0 for i in range(5))
    row={tuple(k[i]-minima[i] for i in range(5)):v for k,v in poly.items()};row,factors=strip_positive_size(row)
    return row,minima,factors

def main():
    signal.alarm(550);start=time.monotonic();records=[]
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B' and (d['s'],d['triangle'])!=(-1,'high')]
    for d in domains:
        results=[]
        for name,(A,R) in forms(full_model(d['s'],d['triangle'],'A<B','p10'),d['s']).items():
            raw=scaled(plus(A[0],times(variable(4),A[1])),-1);row,minimum,factors=reduce(raw)
            edges=[];candidates=[]
            for index,ids in enumerate(d['simplices']):
                vs=[tuple(map(F,d['vertices'][j])) for j in ids];c=chart_certificate(row,vs,F(1,3),F(1),False)
                edges.append(dict(simplex=index,vertex_indices=ids,**c))
                if c['strict_for_positive_sizes_and_strict_ratio']:candidates.append(index)
            # Compute the second necessary sign only where endpoint negativity was certified.
            res=[]
            if candidates:
                poly,minimum_r,factors_r=reduce(scaled(R,-1))
                for index in candidates:
                    ids=d['simplices'][index];vs=[tuple(map(F,d['vertices'][j])) for j in ids]
                    res.append(dict(simplex=index,vertex_indices=ids,**chart_certificate(poly,vs,F(1,3),F(1),False)))
            else:minimum_r=factors_r=None
            passed=[c['simplex'] for c in res if c['strict_for_positive_sizes_and_strict_ratio']]
            results.append(dict(constraint=name,endpoint_positive_monomial=minimum,endpoint_size_factors=factors,resultant_positive_monomial=minimum_r,resultant_size_factors=factors_r,endpoint_charts=edges,resultant_charts=res,passed_simplexes=passed))
            print(json.dumps(dict(s=d['s'],triangle=d['triangle'],constraint=name,endpoint_strict=candidates,pair_passed=passed)),flush=True)
            records_current=records+[dict(s=d['s'],triangle=d['triangle'],results=results)]
            Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exploratory pair implications, not an independently verified exclusion; no candidate inferred from mixed coefficients.',records=records_current,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
        records.append(dict(s=d['s'],triangle=d['triangle'],results=results))
if __name__=='__main__':main()
