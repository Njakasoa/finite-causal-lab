"""Curate small rational multipliers without replacing discovery archives."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import hashlib,json,signal,time
from .model import reconstruct,projected_rows
from .mass_probe import physical_zero_faces,digest
from experiments.round65_separator.domain import build
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein

HERE=Path(__file__).resolve().parent


def coefficients(poly,vertices,degree,angles):
    affine,scale=affine_integer(poly.terms,vertices,degree)
    values,extra=bernstein(affine,degree,angles)
    return {k:F(v,scale*extra) for k,v in values.items()}


def simplify_multiplier(row,co):
    center=tuple(map(F,row['multipliers']))
    keys=set().union(*co.values());constraints=sorted((co['mass'].get(k,F(0)),co['Ga'].get(k,F(0)),co['Gb'].get(k,F(0))) for k in keys)
    for den in (1,2,4,8,16,32,64,128,256,512,1024):
        near=tuple(round(v*den) for v in center)
        points=sorted(((F(near[0]+i,den),F(near[1]+j,den)) for i in range(-2,3) for j in range(-2,3)),key=lambda z:(abs(z[0])+abs(z[1]),z))
        for point in points:
            if all(A+B*point[0]+C*point[1]>=0 for A,B,C in constraints):return point,den
    assert all(A+B*center[0]+C*center[1]>=0 for A,B,C in constraints)
    return center,None


def run():
    started=time.monotonic();discovery=json.loads((HERE/'separator_probe.json').read_text())
    discovered={tuple(r['simplex']):r for r in discovery['rows'] if r['source']=='2_line_00'}
    cases=[]
    for ix,sign in ((144,-1),(144,1),(145,1)):
        d=reconstruct(ix,sign);domain=build(projected_rows(d))
        mass=-next(m['numerator'] for m in d['masses'] if m['name']=='2_line_00')
        sources={'mass':mass,'Ga':d['Ga'],'Gb':d['Gb']}
        selected=sources if sign<0 else {'mass':mass}
        degree=max(sum(k[:4]) for p in selected.values() for k in p.terms)
        angles=tuple(max(k[i] for p in selected.values() for k in p.terms) for i in (4,5))
        rows=[]
        for number,simplex in enumerate(domain['simplices']):
            vertices=[domain['vertices'][i] for i in simplex];assert len(vertices)==5
            co={name:coefficients(p,vertices,degree,angles) for name,p in selected.items()}
            if sign<0:point,den=simplify_multiplier(discovered[simplex],co)
            else:point,den=(F(0),F(0)),1
            poly=mass+point[0]*d['Ga']+point[1]*d['Gb']
            coeff=coefficients(poly,vertices,degree,angles)
            assert all(v>=0 for v in coeff.values())
            zero,bad=physical_zero_faces(coeff,vertices,degree);assert not bad
            encoded=[[list(k),str(v)] for k,v in sorted(coeff.items())]
            rows.append({'simplex':simplex,'c':str(point[0]),'d':str(point[1]),'simple_denominator_trial':den,
                         'polynomial_sha256':digest(poly),'coefficient_slots':comb(degree+4,4)*(angles[0]+1)*(angles[1]+1),
                         'positive_coefficients':len(encoded),'zero_faces':zero,
                         'coefficient_sha256':hashlib.sha256(json.dumps(encoded,separators=(',',':')).encode()).hexdigest()})
            print(json.dumps({'event':'curated','index':ix,'sign':sign,'cell':number,'c':str(point[0]),'d':str(point[1])}),flush=True)
        cases.append({'index':ix,'sign':sign,'negative_mass_source':'2_line_00','domain':domain,
                      'profile_degree':degree,'angular_degrees':angles,'cells':rows,
                      'source_sha256':{name:digest(p) for name,p in sources.items()}})
    return {'status':'CANDIDATE_EXACT_UNIFORM_MASS_AND_GRADIENT_CERTIFICATE_WAITING_FOR_REVIEW',
            'cases':cases,'cells':sum(len(c['cells']) for c in cases),
            'coefficient_slots':sum(r['coefficient_slots'] for c in cases for r in c['cells']),
            'positive_coefficients':sum(r['positive_coefficients'] for c in cases for r in c['cells']),
            'excluded_zero_faces':sum(len(r['zero_faces']) for c in cases for r in c['cells']),
            'elapsed_seconds':time.monotonic()-started,
            'scope':'144-/144+/145+ under MX72 contract. Necessary Ga=Gb=0 and nonnegative mass2_line00 contradict strictly positive -numerator+cGa+dGb.145- is a separate marginal obligation. No global H0/H1 theorem or compiled formalisation.'}


def main():
    signal.alarm(540);out=run();(HERE/'certificate.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)

if __name__=='__main__':main()
