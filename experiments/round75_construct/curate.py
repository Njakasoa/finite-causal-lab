"""Make explicit rational witnesses from archived discoveries, no historical writes."""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,signal,time
from experiments.round74_construct.model import reconstruct,projected_rows
from experiments.round74_construct.mass_probe import physical_zero_faces,digest
from experiments.round74_construct.curate import coefficients,simplify_multiplier
from experiments.round65_separator.domain import build

HERE=Path(__file__).resolve().parent

def source_polynomials(data):
    out={m['name']:-m['numerator'] for m in data['masses']}
    out.update(scale_X=-data['scale_X'],scale_w=-data['scale_w'],Ga=data['Ga'],Gb=data['Gb'])
    out.update({'-Ga':-data['Ga'],'-Gb':-data['Gb']})
    return out

def run(indices,signs):
    started=time.monotonic();cases=[]
    for index in indices:
        for sign in signs:
            discovery=json.loads((HERE/f'probe_{index}_{sign}.json').read_text())
            assert discovery['complete'] and discovery['passed']==len(discovery['rows'])
            data=reconstruct(index,sign);domain=build(projected_rows(data));sources=source_polynomials(data)
            cells=[]
            for number,row in enumerate(discovery['rows']):
                chosen=row['chosen'];name=chosen['source'];base=sources[name]
                c,d=F(chosen['c']),F(chosen['d']);poly=base+c*data['Ga']+d*data['Gb']
                degree=max(sum(k[:4]) for k in poly.terms);angles=tuple(max(k[i] for k in poly.terms) for i in (4,5))
                vertices=[domain['vertices'][i] for i in row['simplex']]
                co=coefficients(poly,vertices,degree,angles)
                zero,bad=physical_zero_faces(co,vertices,degree) if all(v>=0 for v in co.values()) else ([],[{}])
                if bad:
                    degree=discovery['profile_degree'];angles=tuple(discovery['angular_degrees'])
                    co=coefficients(poly,vertices,degree,angles);assert all(v>=0 for v in co.values())
                    zero,bad=physical_zero_faces(co,vertices,degree);assert not bad
                if c or d:
                    for parts in (1,):
                        selection={'mass':coefficients(base,vertices,degree,angles),'Ga':coefficients(data['Ga'],vertices,degree,angles),'Gb':coefficients(data['Gb'],vertices,degree,angles)}
                        (c,d),unused=simplify_multiplier({'multipliers':[str(c),str(d)]},selection)
                        poly=base+c*data['Ga']+d*data['Gb'];co=coefficients(poly,vertices,degree,angles)
                        assert all(v>=0 for v in co.values());zero,bad=physical_zero_faces(co,vertices,degree);assert not bad
                encoded=[[list(k),str(v)] for k,v in sorted(co.items()) if v]
                cell={'number':number,'simplex':row['simplex'],'source':name,'c':str(c),'d':str(d),
                      'profile_degree':degree,'angular_degrees':angles,'source_polynomial_sha256':digest(base),
                      'polynomial_sha256':digest(poly),'coefficients':encoded,
                      'coefficient_sha256':hashlib.sha256(json.dumps(encoded,separators=(',',':')).encode()).hexdigest(),
                      'coefficient_slots':comb(degree+4,4)*(angles[0]+1)*(angles[1]+1),
                      'positive_coefficients':len(encoded),'zero_faces':zero}
                cells.append(cell)
            cases.append({'index':index,'sign':sign,'context':data['context'],'circuit':data['circuit'],'t':[[list(k),str(v)] for k,v in sorted(data['t'].terms.items())],
                          'y':[[list(k),str(v)] for k,v in sorted(data['y'].terms.items())],'domain':domain,'cells':cells})
            print(json.dumps({'event':'curated_case','index':index,'sign':sign,'cells':len(cells),'sources':sorted({r['source'] for r in cells})}),flush=True)
    return {'status':'CANDIDATE_EXACT_UNIFORM_MASS_GRADIENT_CERTIFICATE','cases':cases,
            'cells':sum(len(c['cells']) for c in cases),'coefficient_slots':sum(r['coefficient_slots'] for c in cases for r in c['cells']),
            'positive_coefficients':sum(r['positive_coefficients'] for c in cases for r in c['cells']),
            'excluded_zero_faces':sum(len(r['zero_faces']) for c in cases for r in c['cells']),
            'elapsed_seconds':time.monotonic()-started,
            'scope':'Necessary-condition exclusions under MX72: all seven soft columns tight for one dual, one usable hard pair, eight positive integer populations, c,h>0. Independent angles, zero masses and singular matrices allowed. No formal compilation, global H0/H1 or novelty assertion.'}

def main():
    signal.alarm(540);p=argparse.ArgumentParser();p.add_argument('--indices',type=int,nargs='+',default=[216,217]);p.add_argument('--signs',type=int,nargs='+',default=[-1,1]);p.add_argument('--output',type=Path,default=HERE/'certificate_216_217.json');a=p.parse_args();out=run(a.indices,a.signs);a.output.write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)
if __name__=='__main__':main()
