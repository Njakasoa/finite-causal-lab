"""No-search exact root checker of the five positive resultant cells."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse,copy,json,signal,time
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]

def rational_hash(co,denominator=1):
    records=[[list(k),str(F(v,denominator))]for k,v in sorted(co.items())if v]
    return sha256(json.dumps(records,separators=(',',':')).encode()).hexdigest()

def header(cert):
    assert cert['status']=='RATIONAL_RESULTANT_POSITIVITY_CERTIFICATE'
    assert cert['context']==[1,0,1] and cert['a_interval']==['1/2','1']
    assert cert['a_upper_endpoint_excluded'] is True
    assert cert['factor_identity']=='E=36*C*(p+q)*Q'
    assert cert['positive_factor_on_physical_domain']=='36*C*(p+q)'
    assert[(c['index'],c['sign'])for c in cert['cases']]==[(114,1),(115,1)]
    for c in cert['cases']:
        assert c['context']==[1,0,1] and(c['profile_degree'],c['a_degree'],c['v_degree'])==(10,4,0)
        assert[c['number']for c in c['cells']]==list(range(len(c['cells'])))
        assert[c['simplex']for c in c['cells']]==c['domain']['simplices']
        assert all(row['orientation']==1 for row in c['cells'])
    assert sum(len(c['cells'])for c in cert['cases'])==5

def verify(cert):
    header(cert);source=ROOT/cert['source_path']
    assert cert['source_path']=='experiments/round69_construct/resultants.json'
    assert cert['source_sha256']==sha256(source.read_bytes()).hexdigest()
    data=json.loads(source.read_text());rows=[]
    for case in cert['cases']:
        index,sign=case['index'],case['sign'];dd=domain(index,sign,1,0,1)
        assert json.loads(json.dumps(dd,default=str))==case['domain']
        record=next(c for c in data['rows']if(c['index'],c['sign'])==(index,sign))
        Q=Poly({tuple(r['powers']):F(r['coefficient'])for r in record['quotient']})
        assert rational_hash(Q.terms)==case['quotient_sha256']
        assert(max(sum(k[:4])for k in Q.terms),max(k[4]for k in Q.terms))==(10,4)
        assert all(k[5]==0 for k in Q.terms)
        P=Q.substitute([variable(i)if i!=4 else F(1,2)*(1+variable(4))for i in range(6)])
        for cell in case['cells']:
            vv=[dd['vertices'][i]for i in cell['simplex']];vv += [vv[0]]*(5-len(vv))
            affine,scale=affine_integer(P.terms,vv,10);co,extra=bernstein(affine,10,(4,0))
            assert all(v>=0 for v in co.values())
            zero,bad=faces(co,vv,10);assert not bad
            rows.append({'index':index,'sign':sign,'number':cell['number'],'simplex':cell['simplex'],
              'coefficient_slots':comb(14,4)*5,'positive_coefficients':sum(v>0 for v in co.values()),
              'excluded_faces':zero,'rational_coefficient_sha256':rational_hash(co,scale*extra)})
    return rows

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json');args=ap.parse_args()
    path=HERE/'certificate.json';cert=json.loads(path.read_text());rows=verify(cert);mutations=[]
    for name in('missing_cell','wrong_context','closed_a_upper_endpoint','negative_orientation'):
        bad=copy.deepcopy(cert)
        if name=='missing_cell':bad['cases'][0]['cells'].pop()
        elif name=='wrong_context':bad['context']=[1,0,-1]
        elif name=='closed_a_upper_endpoint':bad['a_upper_endpoint_excluded']=False
        else:bad['cases'][0]['cells'][0]['orientation']=-1
        try:header(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted_mutation',name))
    out={'status':'PASS_EXACT_POSITIVE_RESULTANT_114_PLUS_115_PLUS','cells':len(rows),
      'coefficient_slots':sum(r['coefficient_slots']for r in rows),
      'positive_coefficients':sum(r['positive_coefficients']for r in rows),
      'excluded_faces':sum(len(r['excluded_faces'])for r in rows),'arithmetic_exceptional_faces':0,
      'rows':rows,'rejected_mutations':mutations,'certificate_sha256':sha256(path.read_bytes()).hexdigest(),
      'general_114_minus_exclusion_established':False,'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if k!='rows'}))
if __name__=='__main__':main()
