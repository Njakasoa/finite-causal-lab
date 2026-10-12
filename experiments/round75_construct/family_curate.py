"""Distinct certificate for126..129; preserve216/217 canonical packet."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round74_construct.mass_probe import physical_zero_faces,digest
from experiments.round74_construct.curate import coefficients,simplify_multiplier
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round65_separator.domain import build
from .curate import source_polynomials

HERE=Path(__file__).resolve().parent

def transform(poly,angle_map):
    if angle_map=='identity':return poly
    assert angle_map=='a=u,b=uv'
    return poly.substitute(tuple(variable(i) for i in range(5))+(variable(4)*variable(5),))

def run(indices,signs):
    started=time.monotonic();cases=[]
    for index in indices:
        for sign in signs:
            discovery=json.loads((HERE/f'probe_{index}_{sign}.json').read_text());assert discovery['complete']
            retries={}
            if discovery['passed']!=len(discovery['rows']):
                retries={r['number']:r for r in json.loads((HERE/f'triangle_{index}_{sign}.json').read_text())['rows']}
            data=reconstruct(index,sign);domain=build(projected_rows(data));raw=source_polynomials(data);cells=[]
            for row in discovery['rows']:
                number=row['number'];chosen=row['chosen'];angle_map='identity';trial=discovery
                if chosen is None:
                    chosen=retries[number]['chosen'];assert chosen is not None
                    angle_map='a=u,b=uv';trial=json.loads((HERE/f'triangle_{index}_{sign}.json').read_text())
                name=chosen['source'];raw_base=raw[name];base=transform(raw_base,angle_map)
                ga,gb=transform(data['Ga'],angle_map),transform(data['Gb'],angle_map)
                c,d=F(chosen['c']),F(chosen['d']);poly=base+c*ga+d*gb
                degree=max(sum(k[:4]) for k in poly.terms);angles=tuple(max(k[i] for k in poly.terms) for i in (4,5))
                vertices=[domain['vertices'][i] for i in row['simplex']]
                co=coefficients(poly,vertices,degree,angles)
                zero,bad=physical_zero_faces(co,vertices,degree) if all(v>=0 for v in co.values()) else ([],[{}])
                if bad:
                    degree=trial['profile_degree'];angles=tuple(trial['angular_degrees']);co=coefficients(poly,vertices,degree,angles)
                    assert all(v>=0 for v in co.values());zero,bad=physical_zero_faces(co,vertices,degree);assert not bad
                original=(c,d);simple_den=None;simple_kept=False
                if c or d:
                    selection={'mass':coefficients(base,vertices,degree,angles),'Ga':coefficients(ga,vertices,degree,angles),'Gb':coefficients(gb,vertices,degree,angles)}
                    point,simple_den=simplify_multiplier({'multipliers':[str(c),str(d)]},selection)
                    candidate=base+point[0]*ga+point[1]*gb;candidate_co=coefficients(candidate,vertices,degree,angles)
                    assert all(v>=0 for v in candidate_co.values());zz,bb=physical_zero_faces(candidate_co,vertices,degree)
                    if not bb:c,d=point;poly=candidate;co=candidate_co;zero=zz;simple_kept=True
                encoded=[[list(k),str(v)] for k,v in sorted(co.items()) if v]
                cells.append({'number':number,'simplex':row['simplex'],'source':name,'c':str(c),'d':str(d),'angle_map':angle_map,
                              'profile_degree':degree,'angular_degrees':angles,'source_polynomial_sha256':digest(raw_base),
                              'polynomial_sha256':digest(poly),'coefficients':encoded,
                              'coefficient_sha256':hashlib.sha256(json.dumps(encoded,separators=(',',':')).encode()).hexdigest(),
                              'coefficient_slots':comb(degree+4,4)*(angles[0]+1)*(angles[1]+1),
                              'positive_coefficients':len(encoded),'zero_faces':zero,
                              'simple_multiplier_kept':simple_kept,'simple_denominator_trial':simple_den,
                              'initial_multipliers':[str(v) for v in original]})
                print(json.dumps({'event':'family_curated_cell','index':index,'sign':sign,'number':number,'source':name,'c':str(c),'d':str(d),'map':angle_map}),flush=True)
            cases.append({'index':index,'sign':sign,'context':data['context'],'circuit':data['circuit'],
                          't':[[list(k),str(v)] for k,v in sorted(data['t'].terms.items())],
                          'y':[[list(k),str(v)] for k,v in sorted(data['y'].terms.items())],
                          'domain':domain,'cells':cells,'physical_angle_order':'b<=a',
                          'diagonal_extra_columns':'MX72/DL65 explicitly excludes the eight-column union on a=b'})
    return {'status':'CANDIDATE_EXACT_UNIFORM_MASS_GRADIENT_CERTIFICATE','cases':cases,
            'cells':sum(len(c['cells']) for c in cases),'coefficient_slots':sum(r['coefficient_slots'] for c in cases for r in c['cells']),
            'positive_coefficients':sum(r['positive_coefficients'] for c in cases for r in c['cells']),
            'excluded_zero_faces':sum(len(r['zero_faces']) for c in cases for r in c['cells']),
            'elapsed_seconds':time.monotonic()-started,
            'scope':'Necessary-condition exclusions126..129 under MX72. Seven soft columns tight for one dual, one usable hard pair, eight positive integer populations,c,h>0; independent angles, zero masses/singular matrices. Diagonal extra column retained and excluded separately byDL65. No global H0/H1 or novelty assertion.'}

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--indices',type=int,nargs='+',default=[126,127,128,129]);p.add_argument('--signs',type=int,nargs='+',default=[-1,1]);p.add_argument('--output',type=Path,default=HERE/'certificate_126_129.json');a=p.parse_args();out=run(a.indices,a.signs);a.output.write_text(json.dumps(out,separators=(',',':'),default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)
if __name__=='__main__':main()
