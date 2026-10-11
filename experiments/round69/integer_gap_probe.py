"""Bounded exact diagnostic for the three remaining above-one contexts."""
from fractions import Fraction as F
from pathlib import Path
import argparse, json, signal, time
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer, bernstein
from experiments.round66_line.domain import domain
from experiments.round67_co.full_mass_probe import discover
from experiments.round68.inequalities import sources
from experiments.round68.transform import clear
HERE=Path(__file__).resolve().parent


def open_faces(coeff, vertices, degree):
    # 0<tau<1 and 0<v<=1 follow from t>1 and t<=1+2*tau*S/(3*q).
    # Every tau Bernstein basis is positive there; the v=1 basis is positive.
    supports={frozenset(i for i,n in enumerate((degree-sum(k[:4]),)+k[:4]) if n)
              for k,value in coeff.items() if value>0 and k[5]==1}
    zeros=[]; bad=[]
    for mask in range(1,32):
        face=frozenset(i for i in range(5) if mask>>i&1)
        if any(s<=face for s in supports):
            continue
        excluded=[name for name,f in [('p',lambda z:z[2]),('q',lambda z:z[3]),
                    ('h',lambda z:2*z[2]-z[3]),('c',lambda z:2*z[3]-z[2])]
                  if all(f(vertices[i])==0 for i in face)]
        row={'face':sorted(face),'zero_constraints':excluded}
        zeros.append(row)
        if not excluded:bad.append(row)
    return zeros,bad


def main():
    signal.alarm(540)
    ap=argparse.ArgumentParser()
    ap.add_argument('--max-cells',type=int,default=1)
    ap.add_argument('--a-segments',type=int,default=1)
    ap.add_argument('--output',type=Path,required=True)
    args=ap.parse_args()
    assert not args.output.exists(), 'Preserve old diagnostics.'
    assert args.a_segments>=1
    started=time.monotonic(); cases=[]
    for index,sign in [(114,-1),(114,1),(115,1)]:
        eh,lh,order=1,0,1
        data=domain(index,sign,eh,lh,order)
        names,raw=sources(index,sign,eh,lh,order,exact_co=True,a_low_co=True)
        alpha,rho,p,q,a,t=map(variable,range(6))
        raw.extend([2*q-p-p*q,2*p-q-p*q])
        names.extend(['integer_c>=1','integer_h>=1'])
        polys=[clear(P,index,eh,lh,order)for P in raw]
        degree=max(sum(k[:4])for P in polys for k in P.terms)
        adegree=max(k[4]for P in polys for k in P.terms)
        rows=[]
        case={'index':index,'sign':sign,'eh':eh,'lh':lh,'order':order,'domain':data,
              'profile_degree':degree,'a_degree':adegree,'v_degree':1,
              'nonnegative_polynomials':names,'total_cells':len(data['simplices']),'rows':rows}
        cases.append(case)
        for number,simplex in enumerate(data['simplices'][:args.max_cells]):
            vv=[data['vertices'][i]for i in simplex]
            vv += [vv[0]]*(5-len(vv))
            for segment in range(args.a_segments):
                subs=[variable(i) if i!=4 else F(segment,args.a_segments)+variable(4)*F(1,args.a_segments) for i in range(6)]
                values=[]
                for P in polys:
                    transformed,scale=affine_integer(P.substitute(subs).terms,vv,degree)
                    co,extra=bernstein(transformed,degree,(adegree,1))
                    values.append({k:F(value,scale*extra)for k,value in co.items()})
                attempts=[]
                for orientation in (1,-1):
                    result,combined=discover(values,orientation)
                    if result['feasible']:
                        zero,bad=open_faces(combined,vv,degree)
                        result.update(zero_faces=zero,bad_faces=bad,
                                      strict_on_open_local_a=not bad)
                        # Interior partition endpoints need additional anchors.
                        result['strict_physical_domain']=not bad and args.a_segments==1
                    attempts.append(result)
                    if result.get('strict_physical_domain'):break
                rows.append({'number':number,'simplex':simplex,'a_segment':segment,'attempts':attempts})
                out={'status':'EXACT_BOUNDED_PILOT_ONLY','cases':cases,
                     'integer_gap_necessity':'c,h are positive integers, hence 2q-p>=pq and 2p-q>=pq',
                     'physical_open_parameters':'0<tau<1, 0<v<=1 for above10',
                     'a_segments':args.a_segments,'elapsed_seconds':time.monotonic()-started}
                args.output.write_text(json.dumps(out,indent=2,default=str)+'\n')
                print(index,sign,number,segment,[r.get('strict_physical_domain',False)for r in attempts],flush=True)
if __name__=='__main__':main()
