"""Independent exact replay of bounded search and diagonal resultant proof.

Reads data files only from discovery. Does not import search.py,
structure.py, or root68.model. Calls no LP or historical Bernstein routine.
The independent frozen category-matrix reconstruction is GEL68_review; its
historical transitive imports are allowed and are never used as sign checks.
"""
import argparse
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import hashlib
import json
import signal
import sys
import time

from experiments.round62_pure_cube.universal_polynomial import Poly, variable
from experiments.round68_review.full_stationarity import mass_polynomials, closed_layers

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def clean(poly):return {key:value for key,value in poly.items() if value}


def plus(left,right):
    out=dict(left)
    for key,value in right.items():out[key]=out.get(key,F(0))+value
    return clean(out)


def times(left,right):
    out={}
    for x,v in left.items():
        for y,w in right.items():
            key=tuple(a+b for a,b in zip(x,y));out[key]=out.get(key,F(0))+v*w
    return clean(out)


def scalar(poly,value):return clean({key:coefficient*value for key,coefficient in poly.items()})


def primitive(poly):
    denominator=lcm(*(value.denominator for value in poly.values()))
    integers=[int(value*denominator) for value in poly.values()]
    divisor=gcd(*integers)
    return scalar(poly,F(denominator,divisor)) if divisor else {}


def fixed(poly,point):
    out={}
    for key,coefficient in poly.terms.items():
        for x,power in zip(point,key[:4]):coefficient*=x**power
        suffix=key[4:];out[suffix]=out.get(suffix,F(0))+coefficient
    return clean(out)


def resultant(angular,radial,t_axis):
    def coefficient(poly,degree):return {key[:t_axis]+key[t_axis+1:]:value for key,value in poly.items() if key[t_axis]==degree}
    assert all(key[t_axis]<=1 for poly in (angular,radial) for key in poly)
    return plus(times(coefficient(angular,0),coefficient(radial,1)),scalar(times(coefficient(angular,1),coefficient(radial,0)),-1))


def dict_from_records(records):
    out={tuple(row['powers']):F(row['coefficient']) for row in records}
    assert len(out)==len(records) and all(out.values())
    return out


def affine(poly,bounds):
    out={}
    for key,value in poly.items():
        for powers in product(*(range(exponent+1) for exponent in key)):
            coefficient=value
            for exponent,power,(low,high) in zip(key,powers,bounds):coefficient*=comb(exponent,power)*low**(exponent-power)*(high-low)**power
            out[powers]=out.get(powers,F(0))+coefficient
    return clean(out)


def inverse_tensor_bernstein(coefficients,degrees):
    """Expand each tensor Bernstein basis by signed binomial sums."""
    out={}
    for indices,value in coefficients.items():
        for powers in product(*(range(index,degree+1) for index,degree in zip(indices,degrees))):
            coefficient=value
            for power,index,degree in zip(powers,indices,degrees):coefficient*=comb(degree,index)*comb(degree-index,power-index)*(-1)**(power-index)
            out[powers]=out.get(powers,F(0))+coefficient
    return clean(out)


def independent_cp(l,r,a0,b0,sign):
    """Finite modular check, independent of historical CRT implementation."""
    period=lcm(3*l,3*r);c=2*l-r
    residues=[Q for Q in range(period) if (2*c*Q-2*r-3*a0+sign)%(3*l)==0 and (c*Q-r-3*b0-sign)%(3*r)==0]
    if not residues:return None
    primitive_period=period//len(residues)
    assert residues==list(range(residues[0],period,primitive_period))
    return {'q_residue':residues[0],'q_period':primitive_period}


def margin_feasible(layers,point):
    for cells,base,direction,_ in layers:
        values=[mass.evaluate(point+(F(0),F(0))) for mass in base]
        if any(value<0 for value,d in zip(values,direction) if d==0):return False
        low=max((-value/d for value,d in zip(values,direction) if d>0),default=None)
        high=min((-value/d for value,d in zip(values,direction) if d<0),default=None)
        assert low is not None and high is not None
        if low>high:return False
    return True


def diagonal(poly):
    """Direct expansion alpha=(1-p)/3,rho=(2+p)/3,q=p."""
    out={}
    for (al,rh,pp,qq,aa,tt),value in poly.terms.items():
        for i,j in product(range(al+1),range(rh+1)):
            coefficient=value*F(comb(al,i)*(-1)**i,3**al)*F(comb(rh,j)*2**(rh-j),3**rh)
            key=(i+j+pp+qq,aa,tt);out[key]=out.get(key,F(0))+coefficient
    return clean(out)


def main():
    signal.alarm(540);started=time.monotonic()
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json');args=parser.parse_args()
    scan=json.loads((HERE/'search12.json').read_text());structure=json.loads((HERE/'structure12.json').read_text());factors=json.loads((HERE/'resultants.json').read_text())
    assert scan['status']=='BOUNDED_EXACT_CP_STATIONARY_SEARCH_COMPLETE' and not scan['stopped_at_time_budget']
    assert scan['parameters']['size_range']==[3,12] and scan['parameters']['context']==[1,0,1]
    assert scan['parameters']['a_interval']==['1/2','1'] and scan['parameters']['a_upper_excluded']
    assert not scan['candidates'] and not scan['degeneracies'] and not scan['rejections']
    models={(index,sign):mass_polynomials(index,sign,1,0,1) for index,sign in product((114,115),(-1,1))}
    layers={(index,sign):closed_layers(index,sign,1,0,1) for index,sign in product((114,115),(-1,1))}
    rows={(tuple(row['profile']),row['index']):row for row in structure['rows']}
    assert len(rows)==len(structure['rows'])==97
    seen=[];counters=Counter();certificate_rows=[]
    for l,r in product(range(3,13),repeat=2):
        if 2*l<=r or 2*r<=l:continue
        for a0,b0,sign in product(range(1,l),range(1,r),(-1,1)):
            populations=(l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign)
            if min(populations)<=0:continue
            counters['positive_integer_profiles']+=1
            realization=independent_cp(l,r,a0,b0,sign)
            if realization is None:continue
            counters['CP_profiles']+=1;profile=[l,r,a0,b0,sign];point=F(a0,l),F(b0,r),F(1,l),F(1,r)
            for index in (114,115):
                counters['CP_profile_cases']+=1
                if not margin_feasible(layers[index,sign],point):
                    counters[f'marginally_empty_{index}_{sign}']+=1
                    seen.append({'profile':profile,'index':index,'status':'marginally_empty'})
                    continue
                counters['marginally_feasible_cases']+=1
                angular=fixed(models[index,sign]['angular'],point);radial=fixed(models[index,sign]['radial'],point)
                E=primitive(resultant(angular,radial,1));assert E
                row=rows[tuple(profile),index]
                recorded={(i,):F(value) for i,value in enumerate(row['resultant']) if F(value)}
                assert E==recorded
                n=max(key[0] for key in E);coefficients={(i,):F(value) for i,value in enumerate(row['bernstein'])}
                assert len(coefficients)==n+1 and all(value>0 for value in coefficients.values())
                assert inverse_tensor_bernstein(coefficients,(n,))==affine(E,((F(1,2),F(1)),))
                assert any(key[1]==1 for key in angular) and any(key[1]==1 for key in radial)
                seen.append({'profile':profile,'index':index,'status':'all_resultant_roots_classified','resultant_degree':n,'roots':0})
                certificate_rows.append({'profile':profile,'index':index,'CP_realization':realization,'resultant_degree':n,'minimum_bernstein':str(min(coefficients.values())),'strict_positive':True})
    assert seen==scan['completed_profile_cases']
    counters['isolated_roots']=0
    assert dict(counters)==scan['counters']
    p,q,a,t=map(variable,(2,3,4,5));general=[];diagonal_report=None
    assert [(row['index'],row['sign']) for row in factors['rows']]==[(114,-1),(114,1),(115,-1),(115,1)]
    for row in factors['rows']:
        index,sign=row['index'],row['sign'];data=models[index,sign]
        E=resultant(data['angular'].terms,data['radial'].terms,5)
        E={key+(0,):value for key,value in E.items()}
        quotient=dict_from_records(row['quotient'])
        assert row['positive_primitive_scalar']=='1/36' and row['monomial_factor']==[0]*6
        C=p*(variable(1)+sign*q)*(3*(1-variable(1))-sign*q)
        assert not(C-data['c_scale']).terms
        assert [(item['factor'],item['exponent']) for item in row['divisions']]==[('C',1),('S',1)]
        assert dict_from_records(row['divisions'][0]['polynomial'])==C.terms
        assert dict_from_records(row['divisions'][1]['polynomial'])==(p+q).terms
        assert E==scalar(times(times(C.terms,(p+q).terms),quotient),F(36))
        general.append({'index':index,'sign':sign,'identity':'E=36*C*(p+q)*Q','quotient_terms':len(quotient),'verified':True})
        if (index,sign)!=(114,-1):continue
        family=row['diagonal'];assert family['monomial_factor']==[0,0,6,0,0,0] and family['positive_primitive_scalar']=='27/64'
        E_diagonal=resultant(diagonal(data['angular']),diagonal(data['radial']),2)
        Q={ (key[2],key[4]):value for key,value in dict_from_records(family['quotient']).items()}
        assert all(not key[i] for key in dict_from_records(family['quotient']) for i in (0,1,3,5))
        assert scalar(E_diagonal,F(27,64))=={(key[0]+6,key[1]):value for key,value in Q.items()}
        coefficients={tuple(item['indices']):F(item['value']) for item in family['bernstein']}
        assert len(coefficients)==35 and family['bernstein_degrees']==[6,4]
        assert all(value>0 for value in coefficients.values())
        assert inverse_tensor_bernstein(coefficients,(6,4))==affine(Q,((F(0),F(1,4)),(F(1,2),F(1))))
        assert min(coefficients.values())==F(1701,64)
        # Congruence right sides are exactly 3*l=3*r for all integer n>=1.
        # Linear pairs below are coefficients (constant,n).
        L=(1,3);a0=(0,1);b0=(1,2)
        first_rhs=tuple(2*x+3*y+z for x,y,z in zip(L,a0,(1,0)))
        second_rhs=tuple(x+3*y-z for x,y,z in zip(L,b0,(1,0)))
        assert first_rhs==second_rhs==tuple(3*x for x in L)
        populations=((1,2),(0,1),(0,1),(1,2),(0,2),(1,1),(1,1),(0,2))
        assert all(constant+slope>=1 and slope>=0 for constant,slope in populations)
        diagonal_report={'parameters':'l=r=3n+1,a0=n,b0=2n+1,s=-1,n integer>=1','populations_positive':True,'CP_class':'Q_IG congruent 0 mod3','a_interval':['1/2','1'],'p_interval':['0','1/4'],'p_physical_strictly_positive':True,'identity':'E=(64/27)*p^6*Q','bernstein_slots':35,'minimum_bernstein':'1701/64','strict_positive':True,'no_stationary_a_for_any_t':True}
    assert diagonal_report
    dependencies={'experiments/round51/soft_orders.json','proofs/pure_line_asymmetric_reduction.md'}
    for module in tuple(sys.modules.values()):
        filename=getattr(module,'__file__',None)
        if filename:
            path=Path(filename).resolve()
            if path.suffix=='.py' and path.is_relative_to(ROOT/'experiments'):
                dependencies.add(str(path.relative_to(ROOT)))
    source_hashes={}
    for recorded in (scan['dependencies_sha256'],factors['dependencies_sha256']):
        for name,expected in recorded.items():
            actual=hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
            assert actual==expected
            source_hashes[name]=actual
            dependencies.add(name)
    dependencies=sorted(dependencies)
    out={'status':'PASS_EXACT_BOUNDED_SCAN_AND_DIAGONAL_EXCLUSION','counters':dict(counters),'bounded_profile_resultant_certificates':certificate_rows,'general_resultant_identities':general,'diagonal':diagonal_report,'scope':'No CP stationary candidate in the bounded scan; uniform exclusion is proved only for the specified diagonal family. No assertion of a global saddle or general exclusion.','data_sha256':{name:hashlib.sha256((HERE/name).read_bytes()).hexdigest() for name in ('search12.json','structure12.json','resultants.json')},'verified_discovery_source_sha256':source_hashes,'read_dependencies_sha256':{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in dependencies},'elapsed_seconds':time.monotonic()-started}
    args.output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({key:out[key] for key in ('status','counters','general_resultant_identities','diagonal','elapsed_seconds')}),flush=True)


if __name__=='__main__':main()
