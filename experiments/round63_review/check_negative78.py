"""Independent exact uniform card78 negative sign certificate on r>=4."""
from fractions import Fraction as F
from math import comb,gcd
from pathlib import Path
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import moments,variable
from experiments.round62_pure_cube.check import generic_reconstruction
from experiments.round62_pure_cube.probe_universal import bernstein
from experiments.round63_gradient.cut_domain import domain
from experiments.round63_gradient.strong_st import polynomial
from .check_transforms import expand_st,digest
from .transforms import direct_affine,invert_bernstein,strict_faces
HERE=Path(__file__).resolve().parent


def main():
    signal.alarm(540);start=time.monotonic();parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'negative78_report.json');args=parser.parse_args()
    m=generic_reconstruction(78,-1);raw=m['Ga']-F(3,5)*variable(5)*m['Gb'];poly=expand_st(raw.terms)
    assert poly==polynomial(78,-1,'Ga_three_fifths_bGb').terms
    data=domain();degree=max(sum(k[:4]) for k in poly);contrasts=tuple(max(k[i] for k in poly) for i in (4,5))
    assert degree==10 and contrasts==(3,3)
    from experiments.round63_margins.coverage import verify
    geometry=verify(data,extra_rows=[('r_ge_four',(F(1),F(0),F(0),F(0),F(-4)))])
    rows=[]
    for simplex in data['simplices']:
        vv=[data['vertices'][i] for i in simplex];affine,scale=direct_affine(poly,vv,degree);coeff,extra=bernstein(affine,degree,contrasts)
        assert invert_bernstein(coeff,degree,contrasts)=={k:v*extra for k,v in affine.items()}
        assert all(v>0 for v in coeff.values())
        zero,bad=strict_faces(coeff,degree,vv);assert not bad
        rows.append({'simplex':simplex,'positive_coefficients':len(coeff),'zero_coefficients':comb(14,4)*16-len(coeff),
                     'coefficient_sha256':digest(coeff),'coefficient_scale':str(scale*extra),
                     'minimum_positive':str(F(min(coeff.values()),scale*extra)),'excluded_zero_faces':zero})
    # Analytic reduction: r=3 forces b0=2, alpha=1/3, l=3 and a0=1.
    # The necessary AR52 congruence has no solution since gcd(2r,l) does not divide a0-2b0-s.
    assert gcd(6,3)==3 and (1-2*2-(-1))%3!=0
    out={'status':'PASS_UNIFORM_NEGATIVE78','scope':'CP profiles; r=3 excluded analytically by AR52, r>=4 by exact positivity',
         'geometry':geometry,'degree':degree,'contrasts':contrasts,'polynomial_sha256':digest(poly),
         'vertices':data['vertices'],'rows':rows,'bernstein_coefficients':len(rows)*comb(14,4)*16,
         'positive_coefficients':sum(r['positive_coefficients'] for r in rows),'zero_coefficients':sum(r['zero_coefficients'] for r in rows),
         'r3_obstruction':{'l':3,'r':3,'a0':1,'b0':2,'sign':-1,'gcd':3,'rhs':-2},'elapsed_seconds':time.monotonic()-start}
    args.output.write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({k:v for k,v in out.items() if k not in ('rows','vertices')}),flush=True)
if __name__=='__main__':main()
