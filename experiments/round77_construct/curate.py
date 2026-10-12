"""Explicit rational certificates for the round77 w<x subfamilies."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round65_separator.domain import build
from experiments.round75_construct.curate import coefficients,source_polynomials,digest,physical_zero_faces,simplify_multiplier
from .common import HERE,GROUPS,ANGLE_ORDER,DIAGONAL_UNION,obligations,transform,audited_reference

def run(group):
    began=time.monotonic();cases=[]
    for index,sign in obligations(group):
        discovery=json.loads((HERE/f'probe_{index}_{sign}.json').read_text())
        assert discovery['complete'] and discovery['passed']==len(discovery['rows'])
        data=reconstruct(index,sign);domain=build(projected_rows(data));raw=source_polynomials(data)
        angle_map=discovery['angle_map'];reference=audited_reference(index,angle_map)
        assert discovery['dual_audit_reference']==reference
        ga,gb=(transform(data[name],angle_map) for name in ('Ga','Gb'));cells=[]
        for row in discovery['rows']:
            chosen=row['chosen'];assert chosen is not None
            name=chosen['source'];raw_base=raw[name];base=transform(raw_base,angle_map)
            c,d=F(chosen['c']),F(chosen['d']);original=(c,d);poly=base+c*ga+d*gb
            degree=max(sum(k[:4]) for k in poly.terms)
            angles=tuple(max(k[i] for k in poly.terms) for i in (4,5))
            vertices=[domain['vertices'][i] for i in row['simplex']]
            co=coefficients(poly,vertices,degree,angles)
            zero,bad=physical_zero_faces(co,vertices,degree) if all(v>=0 for v in co.values()) else ([],[{}])
            if bad:
                degree=discovery['profile_degree'];angles=tuple(discovery['angular_degrees'])
                co=coefficients(poly,vertices,degree,angles);assert all(v>=0 for v in co.values())
                zero,bad=physical_zero_faces(co,vertices,degree);assert not bad
            simple_den=None;simple_kept=False
            if c or d:
                selection={'mass':coefficients(base,vertices,degree,angles),
                           'Ga':coefficients(ga,vertices,degree,angles),'Gb':coefficients(gb,vertices,degree,angles)}
                point,simple_den=simplify_multiplier({'multipliers':list(map(str,original))},selection)
                candidate=base+point[0]*ga+point[1]*gb;candidate_co=coefficients(candidate,vertices,degree,angles)
                assert all(v>=0 for v in candidate_co.values())
                zz,bb=physical_zero_faces(candidate_co,vertices,degree)
                if not bb:c,d=point;poly=candidate;co=candidate_co;zero=zz;simple_kept=True
            encoded=[[list(k),str(v)] for k,v in sorted(co.items()) if v]
            cells.append({'number':row['number'],'simplex':row['simplex'],'source':name,'c':str(c),'d':str(d),
                          'angle_map':angle_map,'profile_degree':degree,'angular_degrees':angles,
                          'source_polynomial_sha256':digest(raw_base),'polynomial_sha256':digest(poly),
                          'coefficients':encoded,'coefficient_sha256':hashlib.sha256(json.dumps(encoded,separators=(',',':')).encode()).hexdigest(),
                          'coefficient_slots':comb(degree+4,4)*(angles[0]+1)*(angles[1]+1),
                          'positive_coefficients':len(encoded),'zero_faces':zero,'simple_multiplier_kept':simple_kept,
                          'simple_denominator_trial':simple_den,'initial_multipliers':list(map(str,original))})
            print(json.dumps({'event':'curated_cell','group':group,'index':index,'sign':sign,'number':row['number'],
                              'source':name,'c':str(c),'d':str(d),'map':angle_map}),flush=True)
        case={'index':index,'sign':sign,'context':data['context'],'circuit':data['circuit'],
              't':[[list(k),str(v)] for k,v in sorted(data['t'].terms.items())],
              'y':[[list(k),str(v)] for k,v in sorted(data['y'].terms.items())],
              'domain':domain,'cells':cells,'dual_audit_reference':reference}
        if index in ANGLE_ORDER:
            case['physical_angle_order']=ANGLE_ORDER[index]
            case['diagonal_double_link_union']=DIAGONAL_UNION[index]
        cases.append(case)
    return {'status':'CANDIDATE_EXACT_UNIFORM_W_LT_X_MASS_GRADIENT_CERTIFICATE','group':group,
            'obligations':obligations(group),'cases':cases,'cells':sum(len(c['cells']) for c in cases),
            'coefficient_slots':sum(r['coefficient_slots'] for c in cases for r in c['cells']),
            'positive_coefficients':sum(r['positive_coefficients'] for c in cases for r in c['cells']),
            'excluded_zero_faces':sum(len(r['zero_faces']) for c in cases for r in c['cells']),
            'elapsed_seconds':time.monotonic()-began,
            'scope':'Necessary-condition exclusions for the stated mixed-circuit subfamily under MX72 and independently audited complete duals. Continuous projected population relaxation, independent angles, zero masses and singular energy matrices allowed. Extra diagonal columns are retained and excluded separately by DL65. This is neither the global w<x lemma nor a global H0/H1 theorem.'}

def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--group',choices=GROUPS,required=True)
    ap.add_argument('--output',type=Path,required=True);a=ap.parse_args();assert not a.output.exists()
    out=run(a.group);a.output.write_text(json.dumps(out,separators=(',',':'),default=str)+'\n')
    print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)
if __name__=='__main__':main()
