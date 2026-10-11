"""Search-free exact check of26-cell integer profile certificate114-minus."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse,copy,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
from experiments.round65_separator.domain import build
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]
BRANCHES=('a0_ge3',)+tuple(f'a0_eq2_k{k}'for k in range(1,9))+('a0_eq1_k1','a0_eq1_k4')

def rational_hash(co,denominator=1):
    records=[[list(k),str(F(v,denominator))]for k,v in sorted(co.items())if v]
    return sha256(json.dumps(records,separators=(',',':')).encode()).hexdigest()

def branch_domain(branch):
    base=domain(114,-1,1,0,1)['inequalities']
    if branch=='a0_ge3':added=[(0,1,0,-3,0)]
    else:
        A=int(branch.split('_')[1][2:]);k=int(branch.split('_')[2][1:])
        added=[(0,1,0,-A,0),(0,-1,0,A,0),(-1,0,1,0,k),(1,0,-1,0,-k)]
        if A==1:added +=[(0,0,0,8,-3*k-1),(0,0,0,-2,2*k+1),(1,0,0,2,-4*k)]
    return build(sorted(set(base+[tuple(map(F,r))for r in added])))

def header(cert):
    assert cert['status']=='RATIONAL_INTEGER_PROFILE_RESULTANT_CERTIFICATE'
    assert (cert['index'],cert['sign'],cert['context'])==(114,-1,[1,0,1])
    assert cert['a_interval']==['1/2','1'] and cert['a_upper_endpoint_excluded'] is True
    assert cert['factor_identity']=='E=36*C*(p+q)*Q'
    assert cert['positive_factor_on_physical_domain']=='36*C*(p+q)'
    assert cert['integer_disjunction']=='a0>=3 or a0=2,k in1..8 or a0=1,k in1..4'
    assert tuple(c['branch']for c in cert['cases'])==BRANCHES
    for c in cert['cases']:
        assert (c['index'],c['sign'],c['context'])==(114,-1,[1,0,1])
        assert (c['profile_degree'],c['a_degree'],c['v_degree'])==(10,4,0)
        assert [r['number']for r in c['cells']]==list(range(len(c['cells'])))
        assert [r['simplex']for r in c['cells']]==c['domain']['simplices']
        assert all(r['orientation']==1 for r in c['cells'])
    assert sum(len(c['cells'])for c in cert['cases'])==26

def verify(cert):
    header(cert);source=ROOT/cert['source_path']
    assert cert['source_path']=='experiments/round69_construct/resultants.json'
    assert cert['source_sha256']==sha256(source.read_bytes()).hexdigest()
    record=next(r for r in json.loads(source.read_text())['rows']if(r['index'],r['sign'])==(114,-1))
    Q=Poly({tuple(r['powers']):F(r['coefficient'])for r in record['quotient']})
    assert rational_hash(Q.terms)==cert['quotient_sha256']
    assert (max(sum(k[:4])for k in Q.terms),max(k[4]for k in Q.terms))==(10,4)
    assert all(k[5]==0 for k in Q.terms)
    P=Q.substitute([variable(i)if i!=4 else (1+variable(4))*F(1,2)for i in range(6)])
    rows=[]
    for case in cert['cases']:
        dd=branch_domain(case['branch']);assert json.loads(json.dumps(dd,default=str))==case['domain']
        for cell in case['cells']:
            vv=[dd['vertices'][i]for i in cell['simplex']];vv += [vv[0]]*(5-len(vv))
            affine,scale=affine_integer(P.terms,vv,10);co,extra=bernstein(affine,10,(4,0))
            assert all(v>=0 for v in co.values());zero,bad=faces(co,vv,10);assert not bad
            rows.append({'branch':case['branch'],'number':cell['number'],'simplex':cell['simplex'],
                'coefficient_slots':comb(14,4)*5,'positive_coefficients':sum(v>0 for v in co.values()),
                'excluded_faces':zero,'rational_coefficient_sha256':rational_hash(co,scale*extra)})
        print(case['branch'],len(case['cells']),'PASS',flush=True)
    return rows

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json');args=ap.parse_args()
    path=HERE/'certificate.json';cert=json.loads(path.read_text());rows=verify(cert);mutations=[]
    for name in ('missing_branch','missing_cell','wrong_sign','closed_a_upper_endpoint','negative_orientation','wrong_disjunction'):
        bad=copy.deepcopy(cert)
        if name=='missing_branch':bad['cases'].pop()
        elif name=='missing_cell':bad['cases'][0]['cells'].pop()
        elif name=='wrong_sign':bad['sign']=1
        elif name=='closed_a_upper_endpoint':bad['a_upper_endpoint_excluded']=False
        elif name=='negative_orientation':bad['cases'][0]['cells'][0]['orientation']=-1
        else:bad['integer_disjunction']='a0>=3 only'
        try:header(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted_mutation',name))
    out={'status':'PASS_EXACT_INTEGER_PROFILE_REDUCTION_114_MINUS','cells':len(rows),
        'coefficient_slots':sum(r['coefficient_slots']for r in rows),
        'positive_coefficients':sum(r['positive_coefficients']for r in rows),
        'excluded_faces':sum(len(r['excluded_faces'])for r in rows),'arithmetic_exceptional_faces':0,
        'rows':rows,'rejected_mutations':mutations,'certificate_sha256':sha256(path.read_bytes()).hexdigest(),
        'remaining_branches':[[1,2],[1,3]],'general_114_minus_exclusion_established':False,
        'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({k:v for k,v in out.items()if k!='rows'}),flush=True)
if __name__=='__main__':main()
