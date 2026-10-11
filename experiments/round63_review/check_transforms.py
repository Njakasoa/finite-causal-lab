"""Independent ST expansion, affine substitution and inverse basis audit."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import argparse,hashlib,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import moments,variable
from experiments.round62_pure_cube.profile_domain import domain
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round63_gradient.strong_st import polynomial
from .transforms import direct_affine,invert_bernstein,strict_faces
HERE=Path(__file__).resolve().parent


def expand_st(raw):
    """Expand [p(1-t)+q(1+2t)]^j by binomials, without Poly arithmetic."""
    d=max(k[5] for k in raw);answer={}
    for k,value in raw.items():
        j=k[5]
        for i in range(j+1):
            for u in range(i+1):
                for v in range(j-i+1):
                    key=(k[0],k[1],k[2]+i,k[3]+d-i,k[4],u+v)
                    factor=3**(d-j)*comb(j,i)*comb(i,u)*(-1)**u*comb(j-i,v)*2**v
                    answer[key]=answer.get(key,F(0))+value*factor
    return {k:v for k,v in answer.items() if v}


def digest(poly):
    return hashlib.sha256(json.dumps([[list(k),str(v)] for k,v in sorted(poly.items())],separators=(',',':')).encode()).hexdigest()


def main():
    signal.alarm(540);start=time.monotonic();cases=[]
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'transforms_report.json');args=parser.parse_args()
    for index,sign,label in [(i,s,'Ga') for i in (218,219) for s in (-1,1)]+[(78,1,'Ga_half_bGb')]:
        m=moments(index,sign);raw=m['Ga'] if label=='Ga' else m['Ga']-F(1,2)*variable(5)*m['Gb']
        poly=expand_st(raw.terms)
        assert poly==polynomial(index,sign,label).terms
        if index!=78:
            from experiments.round63_margins.stronger_bound import polynomial as agent_poly
            assert poly==agent_poly(index,sign,label).terms
        degree=max(sum(k[:4]) for k in poly);contrasts=tuple(max(k[i] for k in poly) for i in (4,5));data=domain(index,sign);rows=[]
        from experiments.round63_margins.coverage import verify as geometry_verify
        geometry=geometry_verify(data)
        for simplex in data['simplices']:
            vv=[data['vertices'][i] for i in simplex]
            independent,scale=direct_affine(poly,vv,degree)
            forward,scale2=affine_integer(poly,vv,degree)
            assert scale==scale2 and independent==forward
            coefficients,extra=bernstein(forward,degree,contrasts)
            assert invert_bernstein(coefficients,degree,contrasts)=={k:v*extra for k,v in independent.items()}
            assert all(v>=0 for v in coefficients.values())
            zeros,bad=strict_faces(coefficients,degree,vv);assert not bad
            rows.append({'simplex':simplex,'coefficient_sha256':digest(coefficients),'stored_positive':sum(v>0 for v in coefficients.values()),'excluded_zero_faces':zeros})
        case={'index':index,'sign':sign,'label':label,'degree':degree,'contrasts':contrasts,'polynomial_sha256':digest(poly),'geometry':geometry,'simplices':len(rows),'rows':rows};cases.append(case)
        print(json.dumps({k:v for k,v in case.items() if k!='rows'}),flush=True)
    out={'status':'PASS_INDEPENDENT_IDENTITIES_AND_STRICT_SIGNS','geometry_coverage':'independently audited oriented boundary chains','cases':cases,'elapsed_seconds':time.monotonic()-start}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()
