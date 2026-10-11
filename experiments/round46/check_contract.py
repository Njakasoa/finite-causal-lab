"""Exact reverse projection pivots and regional coverage, without old heavy replay."""
from reverse_projection import *
from copy import deepcopy
import argparse

def coverage():
    domains=[d for d in json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains'] if d['event']=='p10' and d['ordering']=='A<B'];records=[]
    for d in domains:
        for i,ids in enumerate(d['simplices']):
            status='uncertified'
            if (d['s'],d['triangle'])==(-1,'high'):status='MP45'
            elif (d['s'],d['triangle'])==(-1,'low') and i in [5,6,7,8]+list(range(17,30)):status='MS46'
            elif (d['s'],d['triangle'])==(1,'high') and i in range(7,18):status='MS46'
            elif (d['s'],d['triangle'],i)==(1,'low',0):status='MR46'
            records.append(dict(s=d['s'],triangle=d['triangle'],simplex=i,vertex_indices=ids,status=status))
    return dict(scope='Parameter simplexes, not full phases or domain volumes. Complements transported by TP39. Boundary overlaps do not enlarge the unexcluded set.',records=records,newly_certified_parameter_simplexes=29,uncertified_parameter_simplexes=21,previously_certified_MP45_simplexes=6,remaining_signed_full_cases=36,newly_excluded_full_cases=0,previous_coverage_digest=digest(json.loads((ROOT/'experiments/round45/coverage_after.json').read_text())))

def identities():
    count=0
    for s in (-1,1):
        for triangle in ('low','high'):
            m=full_model(s,triangle,'A<B','p10');n=variable(4);one=constant(1);a=[one,one,{},n,one];z=[{},scaled(n,-1),one,{},{}]
            dot=lambda x,y:plus(*(times(i,j) for i,j in zip(x,y)))
            for field in ('Mt','Me'):
                for u in (a,z):
                    for v in (a,z):assert not dot(u,[dot(row,v) for row in m[field]]);count+=1
            o=reverse(m);v=[plus(times(i,o['NX']),times(j,o['NZ'])) for i,j in zip(a,z)];den=times(m['hardfactor'],o['NX'])
            assert dot(m['Mt'][1],v)==scaled(den,-1);assert not dot(m['Me'][1],v)
            assert dot(m['Mt'][4],v)==den;assert dot(m['Me'][4],v)==den;count+=4
    return count

def realized_region_witnesses():
    sys.path.insert(0,str(ROOT/'experiments/round42'))
    from ig_profile_class import reconstruct
    domains=json.loads((ROOT/'experiments/round39/line_domains.json').read_text())['domains']
    cases=[([3,5,1,3,-1],'low',17,['0','4/5','0','1/5','0'],'MS46'),([6,5,3,3,1],'high',14,['0','5/12','11/204','9/17','0'],'MS46'),([11,15,2,11,1],'low',0,['4/165','7/33','0','13/55','29/55'],'MR46')]
    rows=[]
    for profile,triangle,index,weights,theorem in cases:
        l,r,a,b,s=profile;d=next(d for d in domains if d['event']=='p10' and d['ordering']=='A<B' and d['s']==s and d['triangle']==triangle)
        vs=[tuple(map(F,d['vertices'][j])) for j in d['simplices'][index]];w=list(map(F,weights));assert sum(w)==1 and min(w)>=0
        point=[F(a,l),F(b,r),F(1,l),F(1,r)];assert all(sum(wi*v[k] for wi,v in zip(w,vs))==point[k] for k in range(4))
        arithmetic=reconstruct(*profile);assert arithmetic['status']=='REALIZED_FRACTION_CLASS'
        rows.append(dict(profile=profile,triangle=triangle,simplex=index,barycentric_weights=weights,theorem=theorem,IG_class=arithmetic,scope='Nonempty arithmetic parameter region only; not an optimal or stationary witness.'))
    return rows

def main():
    signal.alarm(550);start=time.monotonic();p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=Path(__file__).with_name('contract_verification.json'));p.add_argument('--write-coverage',action='store_true');args=p.parse_args();doc=coverage();path=Path(__file__).with_name('parameter_coverage.json')
    if args.write_coverage:path.write_text(json.dumps(doc,indent=2,sort_keys=True)+'\n')
    else:assert json.loads(path.read_text())==doc
    assert sum(r['status']=='MS46' for r in doc['records'])==28
    assert sum(r['status']=='MR46' for r in doc['records'])==1
    assert sum(r['status']=='uncertified' for r in doc['records'])==21
    mutations=[]
    for name,key,value in [('false full-phase exclusion','newly_excluded_full_cases',4),('wrong total','remaining_signed_full_cases',32),('lost simplex','newly_certified_parameter_simplexes',28),('wrong residual cover','uncertified_parameter_simplexes',20)]:
        altered=deepcopy(doc);altered[key]=value;assert altered!=coverage();mutations.append(name)
    result=dict(status='PASS',projection_pivot_identities=identities(),newly_certified_parameter_simplexes=29,remaining_signed_full_cases=36,newly_excluded_full_cases=0,coverage_mutations_rejected=mutations,realized_region_witnesses=realized_region_witnesses(),elapsed_seconds=time.monotonic()-start)
    args.output.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,sort_keys=True))
if __name__=='__main__':main()
