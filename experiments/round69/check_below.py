"""No-search exact checker for non-above10 contexts of cards114/115."""
from fractions import Fraction as F
from hashlib import sha256
from math import comb
from pathlib import Path
import argparse,copy,json,signal,time
from experiments.round62_pure_cube.probe_universal import affine_integer,bernstein
from experiments.round64_double.strict_probe import faces
from experiments.round66_line.domain import domain
from experiments.round68.inequalities import sources
from experiments.round68.model import CONTEXTS
from experiments.round68.transform import clear
HERE=Path(__file__).resolve().parent

def verify(cert):
    expected=[(i,s,*ctx)for i in(114,115)for ctx in CONTEXTS[i]if ctx!=(1,0,1)for s in(-1,1)]
    assert [(c['index'],c['sign'],c['eh'],c['lh'],c['order'])for c in cert['cases']]==expected
    assert cert['exact_soft_conditional_means']is True and cert['a_low_conditional_mean']is False
    assert cert['equations']==['angular','radial']
    assert cert['combination']=='orientation*angular+c*radial-sum(d_i*N_i)'
    cases=[]
    for case in cert['cases']:
        index,sign,eh,lh,order=(case[k]for k in('index','sign','eh','lh','order'))
        data=domain(index,sign,eh,lh,order)
        assert json.loads(json.dumps(data,default=str))==case['domain']
        assert [tuple(c['simplex'])for c in case['cells']]==list(data['simplices'])
        names,raw=sources(index,sign,eh,lh,order,exact_co=True)
        assert names==case['nonnegative_polynomials']
        polys=[clear(P,index,eh,lh,order)for P in raw]
        degree=max(sum(k[:4])for P in polys for k in P.terms)
        adegree=max(k[4]for P in polys for k in P.terms)
        assert(degree,adegree,1)==(case['profile_degree'],case['a_degree'],case['v_degree'])
        rows=[]
        for number,cell in enumerate(case['cells']):
            assert cell['number']==number
            orientation=cell['orientation'];assert orientation in(-1,0,1)
            count=cell['summed_witness_count'];assert count in(1,2)
            if count==2:assert(index,sign,eh,lh,order,number,orientation)==(114,-1,1,0,-1,6,0)
            else:assert orientation in(-1,1)
            dd=list(map(F,cell['d']));assert len(dd)==len(names)and all(d>=0 for d in dd)
            P=orientation*polys[0]+F(cell['c'])*polys[1]
            for d,poly in zip(dd,polys[2:]):P-=d*poly
            assert P.terms
            vv=[data['vertices'][i]for i in cell['simplex']];vv += [vv[0]]*(5-len(vv))
            transformed,scale=affine_integer(P.terms,vv,degree)
            co,extra=bernstein(transformed,degree,(adegree,1))
            assert all(v>=0 for v in co.values())
            zz=[]
            for endpoint in(0,1):
                zeros,bad=faces({k:v for k,v in co.items()if k[5]==endpoint},vv,degree)
                assert not bad,(index,sign,eh,lh,order,number,endpoint,bad)
                zz.append(zeros)
            rational=[[list(k),str(F(v,scale*extra))]for k,v in sorted(co.items())if v]
            rows.append({'number':number,'simplex':cell['simplex'],'orientation':orientation,
                'coefficient_slots':comb(degree+4,4)*(adegree+1)*2,
                'positive_coefficients':len(rational),'excluded_faces_by_v_endpoint':zz,
                'rational_coefficient_sha256':sha256(json.dumps(rational,separators=(',',':')).encode()).hexdigest()})
        cases.append({'index':index,'sign':sign,'eh':eh,'lh':lh,'order':order,'cells':rows})
    return cases

def main():
    signal.alarm(540);started=time.monotonic()
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification_below.json');args=ap.parse_args()
    path=HERE/'certificate_below.json';cert=json.loads(path.read_text());cases=verify(cert)
    mutations=[]
    for name in('negative_mass_multiplier','missing_cell','altered_context','wrong_pair_orientation'):
        bad=copy.deepcopy(cert)
        if name=='negative_mass_multiplier':bad['cases'][0]['cells'][0]['d'][0]='-1'
        elif name=='missing_cell':bad['cases'][0]['cells'].pop()
        elif name=='altered_context':bad['cases'][0]['order']=1
        else:
            pair=next(c for case in bad['cases']for c in case['cells']if c['summed_witness_count']==2)
            pair['orientation']=1
        try:verify(bad)
        except AssertionError:mutations.append(name)
        else:raise AssertionError(('accepted_mutation',name))
    cells=[c for case in cases for c in case['cells']]
    out={'status':'PASS_EXACT_NON_ABOVE10_CONTRADICTION','cases':cases,'cells':len(cells),
        'coefficient_slots':sum(c['coefficient_slots']for c in cells),
        'positive_coefficients':sum(c['positive_coefficients']for c in cells),
        'excluded_faces':sum(len(z)for c in cells for z in c['excluded_faces_by_v_endpoint']),
        'arithmetic_exceptional_faces':0,'rejected_mutations':mutations,
        'certificate_sha256':sha256(path.read_bytes()).hexdigest(),'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({k:v for k,v in out.items()if k!='cases'}))
if __name__=='__main__':main()
