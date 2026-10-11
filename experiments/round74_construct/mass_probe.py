"""Exact Bernstein discovery on selected t>1 mass numerators.

Historical domain/Bernstein algorithms are reused here and do not count as
an independent coverage or coefficient audit. Negative coefficients are
only failures of this attempted certificate, never counterexamples.
"""
from fractions import Fraction as F
from pathlib import Path
from math import comb
import argparse,hashlib,json,signal,time
from .model import reconstruct,projected_rows
from experiments.round65_separator.domain import build
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein

HERE=Path(__file__).resolve().parent


def digest(poly):
    return hashlib.sha256(json.dumps([[list(k),str(v)] for k,v in sorted(poly.terms.items())],separators=(',',':')).encode()).hexdigest()


def physical_zero_faces(coeff,vertices,degree):
    positive={frozenset(i for i,n in enumerate((degree-sum(k[:4]),)+k[:4]) if n)
              for k,v in coeff.items() if v>0}
    zero=[];bad=[]
    for mask in range(1,32):
        face=frozenset(i for i in range(5) if mask>>i&1)
        if any(s<=face for s in positive):continue
        excluded=[name for name,test in (('p',lambda v:v[2]),('q',lambda v:v[3]),
            ('c',lambda v:2*v[3]-v[2]),('h',lambda v:2*v[2]-v[3]))
            if all(test(vertices[i])==0 for i in face)]
        row={'face':sorted(face),'zero_constraints':excluded};zero.append(row)
        if not excluded:bad.append(row)
    return zero,bad


def run(indices,signs):
    started=time.monotonic();cases=[]
    for ix in indices:
        for s in signs:
            data=reconstruct(ix,s);domain=build(projected_rows(data))
            candidates={m['name']:-m['numerator'] for m in data['masses']
                        if m['name'] in ('2_cube_110','2_line_00','1_line_20','1_cube_001','2_cube_001','2_line_21')}
            print(json.dumps({'event':'domain','index':ix,'sign':s,'dimension':domain['dimension'],
                              'vertices':len(domain['vertices']),'cells':len(domain['simplices'])}),flush=True)
            rows=[]
            for number,simplex in enumerate(domain['simplices']):
                vertices=[domain['vertices'][i] for i in simplex]
                vertices+=[vertices[0]]*(5-len(vertices))
                for name,poly in candidates.items():
                    degree=max(sum(k[:4]) for k in poly.terms)
                    ad=max(k[4] for k in poly.terms);bd=max(k[5] for k in poly.terms)
                    transformed,scale=affine_integer(poly.terms,vertices,degree)
                    coeff,extra=bernstein(transformed,degree,(ad,bd))
                    neg=[(k,v) for k,v in sorted(coeff.items()) if v<0]
                    zero,bad=physical_zero_faces(coeff,vertices,degree) if not neg else ([],[])
                    slots=comb(degree+4,4)*(ad+1)*(bd+1)
                    records=[[list(k),str(F(v,scale*extra))] for k,v in sorted(coeff.items())]
                    rows.append({'simplex':simplex,'source':name,'source_polynomial_sha256':digest(poly),
                                 'profile_degree':degree,'angular_degrees':[ad,bd],'coefficient_slots':slots,
                                 'positive_coefficients':sum(v>0 for v in coeff.values()),
                                 'negative_coefficients':len(neg),'first_negative':[[list(k),str(F(v,scale*extra))] for k,v in neg[:2]],
                                 'zero_faces':zero,'unresolved_zero_faces':bad,
                                 'coefficient_sha256':hashlib.sha256(json.dumps(records,separators=(',',':')).encode()).hexdigest()})
                print(json.dumps({'event':'cell_complete','index':ix,'sign':s,'cell':number}),flush=True)
            successes=[name for name in candidates if all(r['negative_coefficients']==0 and not r['unresolved_zero_faces']
                        for r in rows if r['source']==name)]
            cases.append({'index':ix,'sign':s,'domain':domain,'rows':rows,'uniform_strict_negative_mass_candidates':successes,
                          'independent_audit_done':False})
    return {'status':'EXACT_BERNSTEIN_MASS_DISCOVERY','cases':cases,'elapsed_seconds':time.monotonic()-started,
            'scope':'Exact coefficients on complete closed marginal profile polytopes and both free angles. Only a candidate certificate until independent domain/sign audit. Negative coefficients are failed certificates, not counterexamples.'}


def main():
    signal.alarm(540);ap=argparse.ArgumentParser();ap.add_argument('--indices',type=int,nargs='+',default=[144,145]);ap.add_argument('--signs',type=int,nargs='+',default=[-1,1]);ap.add_argument('--output',type=Path,default=HERE/'mass_probe.json');args=ap.parse_args()
    out=run(args.indices,args.signs);args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
    print(json.dumps({'status':out['status'],'elapsed_seconds':out['elapsed_seconds'],'successes':[[r['index'],r['sign'],r['uniform_strict_negative_mass_candidates']] for r in out['cases']]}),flush=True)

if __name__=='__main__':main()
