"""Use the exact ST lower bound nu>(p+q)/(p+4q) on the two low-plus charts."""
from reverse_projection import *

def restrict_nu(raw):
    p,q,t=variable(2),variable(3),variable(4);den=plus(p,scaled(q,4));num=plus(p,q,scaled(times(q,t),3));m=max(k[4] for k in raw)
    powers_n=[constant(1)];powers_d=[constant(1)]
    for _ in range(m):powers_n.append(times(powers_n[-1],num));powers_d.append(times(powers_d[-1],den))
    out={}
    for key,value in raw.items():out=plus(out,times({key[:4]+(0,):value},powers_n[key[4]],powers_d[m-key[4]]))
    return out,m

def main():
    signal.alarm(550);start=time.monotonic();d=next(d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['s']==1 and d['triangle']=='low' and d['event']=='p10' and d['ordering']=='A<B');model=full_model(1,'low','A<B','p10');o=reverse(model);R=o['R'];den=times(model['hardfactor'],o['NX']);al,r,p,q,n=[variable(i) for i in range(5)];als=plus(al,scaled(p,-1));rhs=plus(r,q);v0=plus(scaled(al,6),scaled(r,3),scaled(p,-2),q,constant(-3));th=R[1];eta=scaled(plus(R[1],R[4]),-1)
    polys=forms(model,1)
    polys.update(cube100_obstruction=scaled(plus(times(plus(constant(2),scaled(r,-2),scaled(als,-2)),den),th),-1),cube010_obstruction=plus(th,scaled(times(scaled(r,2),den),-1)),cube011_obstruction=scaled(th,-1),line10_obstruction=plus(eta,scaled(times(plus(constant(1),scaled(rhs,-1)),den),-1)),line01_obstruction=scaled(plus(times(plus(rhs,scaled(v0,-1)),den),th,eta),-1))
    records=[]
    for name,raw in polys.items():
        changed,m=restrict_nu(raw);minimum=tuple(min(k[i] for k in changed) if i<4 else 0 for i in range(5));poly={tuple(k[i]-minimum[i] for i in range(5)):v for k,v in changed.items()};poly,factors=strip_positive_size(poly);charts=[]
        for i,ids in enumerate(d['simplices']):
            vs=[tuple(map(F,d['vertices'][j])) for j in ids];charts.append(dict(simplex=i,**chart_certificate(poly,vs,F(0),F(1),False)))
        records.append(dict(form=name,denominator_power=m,positive_monomial=minimum,positive_size_factors=factors,charts=charts))
        print(json.dumps(dict(form=name,degree=[max(sum(k[:4]) for k in poly),max(k[4] for k in poly)],strict=[c['simplex'] for c in charts if c['strict_for_positive_sizes_and_strict_ratio']],negative=[c['basis_count']-c['positive_count']-c['zero_count'] for c in charts])),flush=True)
        Path(__file__).with_suffix('.json').write_text(json.dumps(dict(scope='Exploration only; strengthened necessary nu domain with positive denominator p+4q; both low-plus simplexes; all hard mass numerators.',records=records,elapsed_seconds=time.monotonic()-start),indent=2,sort_keys=True)+'\n')
if __name__=='__main__':main()
