"""Explicit rational subfamily certificates, using frozen75 tools read-only."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round65_separator.domain import build
from .common import GROUPS,ANGLE_ORDER,ANGLE_MAP,obligations,transform,coefficients,source_polynomials,digest,physical_zero_faces,simplify_multiplier
HERE=Path(__file__).resolve().parent

def run(group):
    started=time.monotonic();cases=[]
    for index,sign in obligations(group):
        discovery=json.loads((HERE/f'probe_{index}_{sign}.json').read_text());assert discovery['complete']
        retries={};retry_data=None
        if discovery['passed']!=len(discovery['rows']):
            retry_data=json.loads((HERE/f'triangle_{index}_{sign}.json').read_text())
            retries={r['number']:r for r in retry_data['rows']}
        data=reconstruct(index,sign);domain=build(projected_rows(data));raw=source_polynomials(data);cells=[]
        for row in discovery['rows']:
            number=row['number'];chosen=row['chosen'];angle_map=discovery.get('angle_map','identity');trial=discovery
            if chosen is None:
                chosen=retries[number]['chosen'];assert chosen is not None
                trial=retry_data;angle_map=trial['angle_map']
                assert trial['dual_audit_reference'], 'no angular adaptation without dual audit'
                assert angle_map==ANGLE_MAP[ANGLE_ORDER[index]]
            if angle_map!='identity':
                assert trial['dual_audit_reference'] and angle_map==ANGLE_MAP[ANGLE_ORDER[index]]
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
                          'positive_coefficients':len(encoded),'zero_faces':zero,'simple_multiplier_kept':simple_kept,
                          'simple_denominator_trial':simple_den,'initial_multipliers':[str(v) for v in original]})
            print(json.dumps({'event':'curated_cell','group':group,'index':index,'sign':sign,'number':number,'source':name,'c':str(c),'d':str(d),'map':angle_map}),flush=True)
        case={'index':index,'sign':sign,'context':data['context'],'circuit':data['circuit'],
                      't':[[list(k),str(v)] for k,v in sorted(data['t'].terms.items())],
                      'y':[[list(k),str(v)] for k,v in sorted(data['y'].terms.items())],
                      'domain':domain,'cells':cells}
        if index in ANGLE_ORDER:
            case['physical_angle_order']=ANGLE_ORDER[index]
            case['diagonal_double_link_union']=196+index%2
        if retry_data is not None:case['dual_audit_reference']=retry_data['dual_audit_reference']
        elif discovery.get('dual_audit_reference'):case['dual_audit_reference']=discovery['dual_audit_reference']
        cases.append(case)
    return {'status':'CANDIDATE_EXACT_UNIFORM_MASS_GRADIENT_CERTIFICATE','group':group,'obligations':obligations(group),'cases':cases,
            'cells':sum(len(c['cells']) for c in cases),'coefficient_slots':sum(r['coefficient_slots'] for c in cases for r in c['cells']),
            'positive_coefficients':sum(r['positive_coefficients'] for c in cases for r in c['cells']),
            'excluded_zero_faces':sum(len(r['zero_faces']) for c in cases for r in c['cells']),
            'elapsed_seconds':time.monotonic()-started,
            'scope':'Necessary-condition exclusions under MX72 for the stated group. Seven soft columns tight for one dual, one usable hard pair, eight positive integer populations,c,h>0; independent angles, zero masses/singular matrices. Angular adaptation requires dual audit; diagonal extra columns retained and separately excluded byDL65. No global H0/H1 or novelty assertion.'}

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--group',choices=GROUPS,required=True);p.add_argument('--output',type=Path);a=p.parse_args();out=run(a.group)
    output=a.output or HERE/f'certificate_{a.group}.json';output.write_text(json.dumps(out,separators=(',',':'),default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)
if __name__=='__main__':main()
