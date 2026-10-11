"""Exact ST-based diagnostics on card78; includes strict-face checks."""
from fractions import Fraction as F
from pathlib import Path
import argparse,json,signal,time
from experiments.round63_margins.probe_closed import polynomial
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
HERE=Path(__file__).resolve().parent


def faces(values,degree,vertices):
    supports={frozenset(i for i,power in enumerate((degree-sum(key[:4]),)+key[:4]) if power)
              for key,value in values.items() if value>0 and key[5]==0}
    null=[];bad=[]
    for mask in range(1,32):
        active=frozenset(i for i in range(5) if mask>>i&1)
        if any(support<=active for support in supports):continue
        impossible=[name for name,test in (('p',lambda v:v[2]),('q',lambda v:v[3]),
                    ('h',lambda v:2*v[2]-v[3]),('c',lambda v:2*v[3]-v[2]))
                    if all(test(vertices[i])==0 for i in active)]
        row={'face':sorted(active),'zero_constraints':impossible};null.append(row)
        if not impossible:bad.append(row)
    return null,bad


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--label',choices=('Ga','Ga_half_bGb','G','Ga_b2Gb'),required=True);parser.add_argument('--strong',action='store_true');args=parser.parse_args();cases=[]
    build=polynomial
    if args.strong:
        from .strong_st import polynomial as build
    for sign in (-1,1):
        data=domain(78,sign);poly=build(78,sign,args.label,True).terms
        degree=max(sum(k[:4]) for k in poly);contrasts=tuple(max(k[i] for k in poly) for i in (4,5));rows=[]
        for simplex in data['simplices']:
            vertices=[data['vertices'][i] for i in simplex]
            transformed,scale=affine_integer(poly,vertices,degree);values,extra=bernstein(transformed,degree,contrasts)
            negative=sum(v<0 for v in values.values());null,bad=faces(values,degree,vertices) if not negative else ([],[])
            rows.append({'simplex':simplex,'negative_coefficients':negative,'stored_nonzero':len(values),
                         'minimum_nonzero':str(F(min(values.values()),scale*extra)),
                         'zero_faces':null,'unresolved_physical_zero_faces':bad})
        case={'sign':sign,'degree':degree,'contrast_degrees':contrasts,'vertices':data['vertices'],
              'simplices':len(rows),'negative_simplices':sum(r['negative_coefficients']>0 for r in rows),
              'unresolved_zero_faces':sum(len(r['unresolved_physical_zero_faces']) for r in rows),'rows':rows}
        cases.append(case);print(json.dumps({k:v for k,v in case.items() if k not in ('vertices','rows')}),flush=True)
    out={'status':'EXACT_ST_DIAGNOSTIC_NEEDS_INDEPENDENT_COVERAGE_REVIEW','index':78,'label':args.label,'strong_ST':args.strong,
         'cases':cases,'elapsed_seconds':time.monotonic()-start}
    (HERE/(args.label+('_strong_ST.json' if args.strong else '_ST.json'))).write_text(json.dumps(out,indent=2,default=str)+'\n')
if __name__=='__main__':main()
