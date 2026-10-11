"""Independent root68 multiplication-back audit of the new normal model71.

The candidate model uses frozen68_review. This audit uses root68 scalar
moment reconstruction; all equalities are exact polynomial identities.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round68.model import reconstruct as original_model
from experiments.round71_analytic.model import reconstruct as candidate_model
from experiments.round70_analytic.normal_reparam import certificate as slope_certificate
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def same(left,right,label,ledger):
    assert not(left-right).terms,label
    ledger.append(label)

def parts(poly):
    assert all(k[5]<=1 for k in poly.terms)
    return [Poly({k[:5]+(0,):v for k,v in poly.terms.items()if k[5]==degree})for degree in(0,1)]

def check(k):
    original=original_model(114,-1,1,0,1);new=candidate_model(k)
    z,q,a,zeta,unused,t=map(variable,range(6));replacement=(z*q,1-k*q,z*q,q,a,t)
    D,N,Eh,Es=[new[key]for key in('positive_t_denominator','t_numerator','hard_denominator','soft_denominator')]
    ledger=[]
    def sub(poly):return Poly.cast(poly).substitute(replacement)
    def cleared(poly):
        zero,one=parts(sub(poly));return D*zero+N*one
    common=3*z*q**4
    nh0,nht=parts(sub(original['N_h']))
    same(-nht,common*D,'negative_t_slope',ledger)
    same(nh0,common*(N+Eh*q*zeta),'t_reconstruction_from_theta',ledger)
    same(sub(original['H']*original['C_t']),common*Eh,'positive_hard_denominator',ledger)
    same(2*a*sub(original['J']*original['C_t']),common*Es,'positive_soft_denominator',ledger)
    for key in('angular','radial'):
        same(cleared(original[key]),common*q*new[key],key+'_compatibility',ledger)
    same(D*(1+a-a*a)-N,q*new['exposure'],'exposure',ledger)
    same(N-D,new['above_one'],'strict_t_above_one',ledger)
    etaN,etaD=new['eta_numerator'],new['eta_denominator']
    same(etaD,D*Es,'positive_eta_denominator',ledger)
    same(cleared(original['N_s']),common*(etaD+q*etaN),'soft_phi_reconstruction',ledger)
    names={
        (1,'cube',(0,1,1)):('hard_theta',q),
        (1,'cube',(0,0,1)):('hard_cube001',q),
        (1,'line',(2,0)):('hard_line20',q),
        (1,'cube',(1,0,0)):('hard_cube100',q),
        (1,'line',(1,0)):('hard_line10',q),
        (1,'cube',(0,1,0)):('hard_cube010',Poly(1)),
        (2,'line',(0,1)):('soft_line01',q),
        (2,'line',(1,0)):('soft_line10',q),
        (2,'line',(1,1)):('soft_line11',q),
        (2,'line',(2,0)):('soft_line20',Poly(1))}
    automatic=[]
    for row in original['mass_numerators']:
        key=(row['layer'],row['kind'],row['cell'])
        if key in names:
            name,factor=names[key]
            multiplier=common*D*Eh if row['layer']==1 else common
            same(cleared(row['reduced_numerator']),multiplier*factor*new['nonnegative_polynomials'][name],name,ledger)
        else:
            assert row['coefficient']==0
            automatic.append({'layer':row['layer'],'kind':row['kind'],'cell':list(row['cell']),
                'mass_terms':[[list(p),str(c)]for p,c in sorted(sub(row['base']).terms.items())]})
    assert len(automatic)==4
    same(cleared(original['R_t']),q**3*new['scale_R'],'positive_R',ledger)
    for old,newname in(('X','scale_X'),('w','scale_w')):
        same(cleared(original['scale_bounds'][old]),q**3*new['nonnegative_polynomials'][newname],newname,ledger)
    slope=slope_certificate(k)
    assert all(F(v)>0 for row in slope['coefficients_by_v_then_z']for v in row)
    return {'k':k,'identities':ledger,'identity_count':len(ledger),'automatic_positive_masses':automatic,
        'slope_certificate_minimum':slope['minimum_coefficient'],
        'strict_positive_factors':'z,q,a,D,Es,Eh; Eh>0 uses z<2, all remaining factors use NR70 and positive populations',
        'zero_masses_preserved':True,'energy_matrix_inverse_used':False}

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'normal_model_verification.json');args=ap.parse_args()
    rows=[check(k)for k in(2,3)]
    deps=('experiments/round71/check_normal_model.py','experiments/round71_analytic/model.py','experiments/round68/model.py',
        'experiments/round66_line/model.py','experiments/round70_analytic/normal_reparam.py')
    out={'status':'PASS_EXACT_NORMAL_MODEL_MULTIPLICATION_BACK','cases':rows,
        'identity_count':sum(r['identity_count']for r in rows),'scope':'Necessary stationarity/exposure/mass reconstruction only; no energetic exclusion',
        'dependencies_sha256':{p:sha256((ROOT/p).read_bytes()).hexdigest()for p in deps},'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n');print(out['status'],out['identity_count'],out['elapsed_seconds'],flush=True)
if __name__=='__main__':main()
