"""Independent matrix reconstruction and full compact-witness verification.

Every coefficient and inverse identity is regenerated exactly. No samples,
historical imports, or floating solver are used for the universal sign.
"""
from copy import deepcopy
from fractions import Fraction as F
from functools import lru_cache
from hashlib import sha256
from math import comb
from pathlib import Path
from time import monotonic
import argparse,json,signal,sys
from independent_piA import reduction,obstruction
from piA_polytope import domain
from bernstein_exact import affine_integer,integer_to_bernstein,integer_from_bernstein


def require(ok,message):
    if not ok:raise ValueError(message)


def canonical(value):return json.loads(json.dumps(value,default=str))


@lru_cache(None)
def reconstructed_domain(s,triangle):
    return canonical(domain(s,triangle))


def structure(doc):
    require(doc['schema']=='finite-causal-lab/two-pair-piA-domain/v1','schema')
    require(doc['status']=='EXACT_SIGN_WITNESS_PENDING_INDEPENDENT_CHECK','complete witness status')
    require(doc['motif']=='1000' and doc['s'] in [-1,1] and doc['triangle'] in ['low','high'],'branch')
    require(doc['coordinates']==['alpha','rho','p=1/l','q=1/r'],'coordinates')
    require(doc['polynomial']=='[Pcrit+kappa D d0(NU-NX)]/(p+q)','obstruction normalization')
    require(doc['removed_positive_factor_p_plus_q']==1,'positive factor')
    expected=reconstructed_domain(doc['s'],doc['triangle'])
    require(doc['domain']==expected,'complete margin domain and pulling triangulation')
    require(len(doc['charts'])==len(expected['simplices']),'all simplices included')
    for index,row in enumerate(doc['charts']):
        require(row['s']==doc['s'] and row['triangle']==doc['triangle'] and row['simplex']==index,'chart identity')
        require(row['vertex_indices']==expected['simplices'][index],'chart vertex indices')
        require(row['vertices']==[expected['vertices'][i] for i in expected['simplices'][index]],'chart vertices')
        require(row['parameter_degree']==17 and row['lambda_degree']==8,'exact basis degrees')
        require(row['removed_factor_p_plus_q']==1,'chart normalization')
        require(F(row['multiplier_kappa'])>=0,'nonnegative multiplier')
        require(row['negative_count']==0 and row['strict_all_finite_vertices'],'claimed sign and strictness')
    return expected


def digest_coefficients(coefficients,normalization):
    digest=sha256()
    for key,value in sorted(coefficients.items()):digest.update((','.join(map(str,key))+':'+str(F(value,normalization))+'\n').encode())
    return digest.hexdigest()


def verify_chart(model,row,cache):
    key=(tuple(tuple(v) for v in row['vertices']),F(row['multiplier_kappa']))
    if key not in cache:
        vertices=[tuple(map(F,v)) for v in row['vertices']];poly=obstruction(model,key[1]);require(all(sum(k[:4])<=17 and k[4]<=8 for k in poly),'complete polynomial degrees')
        power,scale=affine_integer(poly,vertices,17);coefficients,bscale=integer_to_bernstein(power,17,8)
        require(integer_from_bernstein(coefficients,17,8)==power,'complete inverse Bernstein identity')
        require(all(value>=0 for value in coefficients.values()),'all exact Bernstein signs')
        finite=[i for i,v in enumerate(vertices) if v[2]+v[3]>0];strict=[]
        for i in finite:
            index=[0]*4
            if i:index[i-1]=17
            if any(coefficients.get(tuple(index)+(j,),0)>0 for j in range(9)):strict.append(i)
        require(strict==finite,'strict positivity for every finite-size parameter face')
        cache[key]={'coefficient_sha256':digest_coefficients(coefficients,scale*bscale),'positive_count':sum(v>0 for v in coefficients.values()),'negative_count':0,'zero_count':comb(21,4)*9-len(coefficients),'basis_count':comb(21,4)*9,'finite_vertices':finite,'strict_vertices':strict}
    data=cache[key]
    for name,value in data.items():require(row[name]==value,'exact chart '+name)
    return data


def mutations(doc,model,cache):
    variants=[]
    def altered(name,change):
        value=deepcopy(doc);change(value);variants.append((name,value))
    altered('schema',lambda x:x.update(schema='changed'))
    altered('polynomial normalization',lambda x:x.update(polynomial='Pcrit'))
    altered('positive factor',lambda x:x.update(removed_positive_factor_p_plus_q=2))
    altered('domain inequality',lambda x:x['domain']['inequalities'][0][1].__setitem__(0,str(F(x['domain']['inequalities'][0][1][0])+1)))
    altered('missing simplex',lambda x:x['charts'].pop())
    altered('simplex vertex',lambda x:x['charts'][0]['vertices'][0].__setitem__(0,str(F(x['charts'][0]['vertices'][0][0])+1)))
    altered('parameter degree',lambda x:x['charts'][0].__setitem__('parameter_degree',16))
    altered('contrast degree',lambda x:x['charts'][0].__setitem__('lambda_degree',6))
    altered('negative multiplier',lambda x:x['charts'][0].__setitem__('multiplier_kappa','-1'))
    rejected=[]
    for name,value in variants:
        try:structure(value)
        except (ValueError,KeyError):rejected.append(name)
        else:raise ValueError('structural mutation accepted: '+name)
    value=deepcopy(doc['charts'][0]);value['coefficient_sha256']='0'*64
    try:verify_chart(model,value,cache)
    except ValueError:rejected.append('coefficient digest')
    else:raise ValueError('coefficient digest mutation accepted')
    value=deepcopy(doc['charts'][0]);value['multiplier_kappa']=str(F(value['multiplier_kappa'])+1)
    try:verify_chart(model,value,cache)
    except ValueError:rejected.append('positive multiplier with stale identity')
    else:raise ValueError('multiplier mutation accepted')
    return rejected


def verify(certificate,with_mutations=False,progress=False):
    start=monotonic();doc=json.loads(certificate.read_text());structure(doc);model=reduction(doc['s'],doc['triangle']);cache={};count=0
    for row in doc['charts']:
        data=verify_chart(model,row,cache);count+=data['basis_count']
        if progress:print('checked',doc['s'],doc['triangle'],row['simplex'],file=sys.stderr,flush=True)
    rejected=mutations(doc,model,cache) if with_mutations else []
    return {'status':'PASS','s':doc['s'],'triangle':doc['triangle'],'chart_count':len(doc['charts']),'coefficient_count':count,'mutations_rejected':len(rejected),'mutation_names':rejected,'certificate_sha256':sha256(certificate.read_bytes()).hexdigest(),'elapsed_seconds':monotonic()-start}


def main():
    signal.alarm(570);parser=argparse.ArgumentParser();parser.add_argument('certificate',type=Path);parser.add_argument('--report',type=Path);parser.add_argument('--mutations',action='store_true');parser.add_argument('--progress',action='store_true');args=parser.parse_args()
    report=verify(args.certificate,args.mutations,args.progress)
    if args.report:args.report.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(report,indent=2))


if __name__=='__main__':main()
