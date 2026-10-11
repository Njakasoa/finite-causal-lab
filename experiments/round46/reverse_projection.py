"""Use nu as the parameter and solve for (X,Z), preserving the physical branch."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
from polynomial_exact import plus,times,scaled,variable,constant
from certificate_tools import strip_positive_size,chart_certificate,digest

def reverse(model):
    M,b=model['M'],model['b'];n=variable(4);one=constant(1)
    a=[one,one,{},n,one];z=[{},scaled(n,-1),one,{},{}]
    def dot(x,y):return plus(*(times(i,j) for i,j in zip(x,y)))
    Ma=[dot(row,a) for row in M];Mz=[dot(row,z) for row in M]
    K00=dot(a,Ma);K01=dot(a,Mz);K11=dot(z,Mz);d0=dot(a,b);d1=dot(z,b)
    NX=plus(times(K11,d0),scaled(times(K01,d1),-1));NZ=plus(times(K00,d1),scaled(times(K01,d0),-1));D=plus(times(K00,K11),scaled(times(K01,K01),-1))
    v=[plus(times(row,NX),times(other,NZ)) for row,other in zip(a,z)]
    R=[plus(dot(row,v),scaled(times(bi,D),-1)) for row,bi in zip(M,b)]
    assert not dot(a,R) and not dot(z,R)
    return dict(NX=NX,NZ=NZ,D=D,R=R,K=[K00,K01,K11],d=[d0,d1])

def forms(model,s):
    o=reverse(model);NX,NZ,R=o['NX'],o['NZ'],o['R'];den=times(model['hardfactor'],NX)
    al,r,p,q,n=[variable(i) for i in range(5)];als=plus(al,scaled(p,-s));rhs=plus(r,scaled(q,s));v0=plus(scaled(al,6),scaled(r,3),scaled(p,-2*s),scaled(q,s),constant(-3))
    th=R[1];eta=scaled(plus(R[1],R[4]),-1)
    return dict(NZ=NZ,eta_obstruction=scaled(eta,-1),theta_alphaS_obstruction=plus(th,scaled(times(scaled(als,2),den),-1)),order_obstruction=plus(NZ,scaled(times(n,NX),-1)),line11_obstruction=plus(th,eta,scaled(times(v0,den),-1)))

def main():
    signal.alarm(550);start=time.monotonic();records=[]
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B' and (d['s'],d['triangle'])!=(-1,'high')]
    for d in domains:
        results=[]
        for name,raw in forms(full_model(d['s'],d['triangle'],'A<B','p10'),d['s']).items():
            minima=tuple(min(k[i] for k in raw) if i<4 else 0 for i in range(5));poly={tuple(k[i]-minima[i] for i in range(5)):v for k,v in raw.items()};poly,factors=strip_positive_size(poly);charts=[]
            for index,ids in enumerate(d['simplices']):
                vs=[tuple(map(F,d['vertices'][j])) for j in ids];c=chart_certificate(poly,vs,F(1,3),F(1),False);charts.append(dict(simplex=index,vertex_indices=ids,**c))
            passed=[c['simplex'] for c in charts if c['strict_for_positive_sizes_and_strict_ratio']]
            results.append(dict(form=name,positive_monomial=minima,positive_size_factors=factors,charts=charts,strict_simplexes=passed))
            print(json.dumps(dict(s=d['s'],triangle=d['triangle'],form=name,degree=[max(sum(k[:4]) for k in poly),max(k[4] for k in poly)],strict=passed,total=len(charts))),flush=True)
            Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exploration only. Reverse projected Pnu=(X,X-nu Z,Z,nu X,X). At full physical stationarity NZ>0 implies NX>0 and D>0; mass numerator signs require independent verification.',records=records+[dict(s=d['s'],triangle=d['triangle'],results=results)],elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
        records.append(dict(s=d['s'],triangle=d['triangle'],results=results))
if __name__=='__main__':main()
