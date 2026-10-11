"""Motivated p11 mass obstruction on the full ST trapezoid, both orders."""
from pathlib import Path
from fractions import Fraction as F
import json,signal,sys,time
ROOT=Path(__file__).resolve().parents[2];sys.path.insert(0,str(ROOT/'experiments/round40_central'))
from line_symbolic import full_model
sys.path.insert(0,str(ROOT/'experiments/round45_planar'))
from planar_model import plus,times,scaled,variable,constant
from certificate_tools import chart_certificate,strip_positive_size,polynomial_digest

def sources(s):
    m=full_model(s,'high','A<B','p11');up=lambda p:{k+(0,):v for k,v in p.items()};M=[[up(x) for x in row] for row in m['M']];b=list(map(up,m['b']));tau=up(m['hardfactor'])
    al,r,p,q,la,nu=[variable(i) for i in range(6)];one=constant(1);v=[one,plus(one,scaled(times(la,nu),-1)),la,nu,one]
    psi=[plus(*(times(x,y) for x,y in zip(row,v))) for row in M]
    beta=plus(b[2],scaled(times(nu,b[1]),-1));theta=plus(times(b[2],psi[1]),scaled(times(b[1],psi[2]),-1));als=plus(al,scaled(p,-s))
    Ftheta=plus(theta,scaled(times(scaled(als,2),tau,beta),-1))
    assert max(k[4] for k in Ftheta)<=1 and max(k[5] for k in Ftheta)<=1
    def edge(poly,kind):
        out={}
        for key,value in poly.items():
            term={key[:5]+(0,):value}
            if kind=='nu1':out=plus(out,term)
            elif kind=='nu0':
                if not key[5]:out=plus(out,term)
            else:
                assert key[5]<=1
                factor=times(plus(p,q),plus(one,scaled(la,-1))) if key[5] else scaled(q,3)
                out=plus(out,times(term,factor))
        assert all(k[5]==0 for k in out)
        return {k[:5]:v for k,v in out.items()}
    return {'theta_nu1':edge(Ftheta,'nu1'),'theta_ST':edge(Ftheta,'ST'),'beta_nu0':edge(beta,'nu0'),'beta_nu1':edge(beta,'nu1')}

def main():
    signal.alarm(540);start=time.monotonic();domains=json.loads(Path(__file__).with_name('domains.json').read_text())['domains'];rows=[]
    for d in domains:
        for name,raw in sources(d['s']).items():
            minima=tuple(min(k[i] for k in raw) if i<4 else 0 for i in range(5));poly={tuple(k[i]-minima[i] for i in range(5)):v for k,v in raw.items()};poly,factors=strip_positive_size(poly);charts=[]
            for j,ids in enumerate(d['simplices']):
                vertices=[tuple(map(F,d['vertices'][i])) for i in ids];charts.append(dict(simplex=j,**chart_certificate(poly,vertices,F(0),F(1),False)))
            rows.append(dict(s=d['s'],form=name,source_digest=polynomial_digest(raw),positive_monomial=minima,positive_total_factors=factors,charts=charts))
            print(d['s'],name,'strict',[c['simplex'] for c in charts if c['strict_for_positive_sizes_and_strict_ratio']],'negative',[c['basis_count']-c['positive_count']-c['zero_count'] for c in charts],flush=True)
            Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exploratory mass bound theta<=2alphaS, with beta>0; ST trapezoid covers both contrast orders. No universal conclusion until independent checks.',records=rows,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
