"""Replay the rational three-branch certificate for card196 negative."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse,copy,json,signal,time
from experiments.round64_double.domain import inequalities
from experiments.round64_double.model import moments
from experiments.round64_double.hard_mass import numerator
from experiments.round64_double.strict_probe import faces
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from .domain import build
HERE=Path(__file__).resolve().parent
EXTRA={
 'many':[(0,1,0,-2,0)],
 'one_k1':[(0,1,0,-1,0),(0,-1,0,1,0),(1,0,-1,0,-1),(-1,0,1,0,1)],
 'one_kmany':[(0,1,0,-1,0),(0,-1,0,1,0),(1,0,-1,0,-2)]}

def plain(x):return json.loads(json.dumps(x,default=str))

def verify(cert):
    assert cert['index']==196 and cert['sign']==-1
    assert cert['contrast_interval']==['1/2','1'] and cert['upper_endpoint_excluded'] is True
    assert (cert['profile_degree'],cert['contrast_degree'])==(7,4)
    assert [b['branch'] for b in cert['branches']]==list(EXTRA)
    G,N=moments(196,-1)['G'],numerator();records=[]
    for b in cert['branches']:
        rows=inequalities(196,-1)+[tuple(map(F,r)) for r in EXTRA[b['branch']]]
        data=build(rows);assert plain(data)==b['domain']
        assert [tuple(c['simplex']) for c in b['cells']]==list(data['simplices'])
        cellrecords=[]
        for cell in b['cells']:
            c=F(cell['c']);assert c<=0
            poly=(G+c*N).substitute([variable(i) if i!=4 else (1+variable(4))*F(1,2) for i in range(6)])
            vv=[data['vertices'][i] for i in cell['simplex']];vv+=[vv[0]]*(5-len(vv))
            transformed,scale=affine_integer(poly.terms,vv,7);co,extra=bernstein(transformed,7,(4,0));assert all(v>=0 for v in co.values())
            zeros,bad=faces(co,vv,7);assert not bad
            rational=[[list(k),str(F(v,scale*extra))] for k,v in sorted(co.items()) if v]
            cellrecords.append({'simplex':cell['simplex'],'c':str(c),'positive_coefficients':len(rational),'excluded_faces':zeros,'rational_coefficient_sha256':sha256(json.dumps(rational,separators=(',',':')).encode()).hexdigest()})
        records.append({'branch':b['branch'],'dimension':data['dimension'],'simplices':len(cellrecords),'cells':cellrecords})
    return records

def main():
    signal.alarm(540);start=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json');args=ap.parse_args();cert=json.loads((HERE/'certificate.json').read_text());records=verify(cert)
    mutations=[]
    for name in ('positive_multiplier','missing_cell','wrong_branch'):
        bad=copy.deepcopy(cert)
        if name=='positive_multiplier':bad['branches'][0]['cells'][0]['c']='1'
        elif name=='missing_cell':bad['branches'][0]['cells'].pop()
        else:bad['branches'][0]['branch']='one_kmany'
        try:verify(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted mutation',name))
    out={'status':'PASS_RATIONAL_196_MINUS_CERTIFICATE','branches':records,'simplices':sum(b['simplices'] for b in records),'positive_coefficients':sum(c['positive_coefficients']for b in records for c in b['cells']),'coefficient_slots':33*330*5,'rejected_mutations':mutations,'elapsed_seconds':time.monotonic()-start}
    args.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='branches'}))
if __name__=='__main__':main()
