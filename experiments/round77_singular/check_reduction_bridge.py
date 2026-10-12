"""Primary reconstruction of the 153 archived IC76 pencils at their boundaries.

This finite bridge illustrates the analytical SG77 theorem. It does not turn
bounded CP search records into support exclusions. No historical Python model
is imported, and the source JSON files remain untouched.
"""
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
from .exact import dot,transpose,solve,rank,determinant,matmul
from .graph import (column,target,hard_cells,actual_transport,check_margins,
                    components,physical_system,cp_necessary,projection)
from .cli import run

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[1]


def evaluate(coefficients,x):
    value=F(0)
    for coefficient in reversed(coefficients): value=value*x+F(coefficient)
    return value


def family(profile,context):
    cells=hard_cells(context)
    A=transpose([column(1,cell) for cell in cells])
    anchor=[F(cell==('cube',(0,1,1))) for cell in cells]
    base,base_directions=solve(A+[anchor],list(target(profile,1))+[F(0)])
    direction,direction_directions=solve(A+[anchor],[F(0)]*6+[F(1)])
    assert not base_directions and not direction_directions
    assert direction==[F(v) for v in (1,-1,-1,1,1,-1,0)]
    lower=[-b/d for b,d in zip(base,direction) if d>0]
    upper=[-b/d for b,d in zip(base,direction) if d<0]
    assert all(b>=0 for b,d in zip(base,direction) if not d)
    return cells,base,direction,(max(lower),min(upper))


def verify():
    search_path=ROOT/'experiments/round76_independent/cp_search.json'
    catalogue_path=ROOT/'experiments/round51/soft_orders.json'
    search=json.loads(search_path.read_text()); catalogue=json.loads(catalogue_path.read_text())['supports']
    assert search['status']=='BOUNDED_EXACT_DIAGNOSTIC' and len(search['records'])==153
    records=[]; endpoint_checks=0; polynomial_value_checks=0
    for old in search['records']:
        profile=tuple(old['profile']); context=tuple(old['context']); source_index=old['source_index']
        assert cp_necessary(profile,old['CP_class']['residue'])
        assert cp_necessary(profile,old['CP_class']['seed'])
        cells=tuple((kind,tuple(ix)) for kind,ix in catalogue[source_index]['cells'])
        A=transpose([column(2,cell) for cell in cells])
        sb,directions=solve(A,target(profile,2))
        assert not directions and min(sb)>=0 and sb==list(map(F,old['soft_masses']))
        hc,hb,hd,interval=family(profile,context)
        lo,hi=interval
        assert interval==tuple(map(F,old['mass_interval'])) and lo<hi
        endpoints=[]; systems=[]
        l,r,a,b,s=profile; scale=9*F(1,l)*F(1,r)*(F(1,l)+F(1,r))
        soft=actual_transport(profile,cells,sb,2)
        for theta in interval:
            hm=[b+theta*d for b,d in zip(hb,hd)]
            hard=actual_transport(profile,hc,hm,1)
            margins=check_margins(profile,(hard,soft))
            groups=components((hard,soft)); assert len(groups)==1
            matrix,rhs,raw,p=physical_system(profile,(hard,soft))
            assert rank(raw)==7 and rank(matrix)==5
            matrix=[[scale*x for x in row] for row in matrix]
            rhs=[scale*x for x in rhs]
            minors=[determinant([row[:k] for row in matrix[:k]]) for k in range(1,6)]
            assert min(minors)>0
            assert determinant(matrix)==evaluate(old['determinant'],theta)
            endpoint_point,free=solve(matrix,rhs); assert not free
            endpoints.append(dict(theta=theta,hard_masses=hm,zero_hard_cells=[cell for cell,m in zip(hc,hm) if not m],
                                  raw8_rank=7,physical5_rank=5,sylvester_minors=minors,
                                  rational_stationary_potential=endpoint_point))
            systems.append((matrix,rhs))
            endpoint_checks+=1
        (left,rhs),(right,rhs_right)=systems; assert rhs==rhs_right
        D=[[(y-x)/(hi-lo) for x,y in zip(left_row,right_row)] for left_row,right_row in zip(left,right)]
        assert rank(D)==4
        H=3*(F(1,l)+F(1,r))*(F(2,r)-F(1,l))
        assert D[1]==[-H,F(0),F(0),F(0),F(0)]
        assert len(old['determinant'])<=5 and len(old['critical_polynomial'])<=7
        # Degree bounds rankD=4 imply determinant<=4 and the derivative
        # numerator<=6. Seven distinct exact evaluations verify agreement
        # with the archived critical polynomial without importing its model.
        for j in range(7):
            theta=lo+(hi-lo)*F(j,6)
            matrix=[[x+(theta-lo)*d for x,d in zip(row,drow)] for row,drow in zip(left,D)]
            det=determinant(matrix)
            assert det>0 and det==evaluate(old['determinant'],theta)
            point,free=solve(matrix,rhs); assert not free
            critical=-dot(point,[dot(row,point) for row in D])*det*det
            assert critical==evaluate(old['critical_polynomial'],theta)
            polynomial_value_checks+=1
        records.append(dict(source_index=source_index,profile=profile,context=context,soft_rank=rank(A),
                            soft_masses=sb,hard_interval=interval,endpoints=endpoints,hard_variation_rank=4,
                            archived_determinant_and_critical_polynomial_match=True,
                            endpoint_branch_or_dual_feasibility_claimed=False))
    assert {row['source_index'] for row in records}=={row['source_index'] for row in search['records']}
    return dict(status='PASS',scope='Primary exact bridge for all153 bounded IC76 records; endpoint PD, not endpoint dual feasibility or a support exclusion',
                source_sha256={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in (search_path,catalogue_path)},
                pencil_count=153,source_index_count=len({row['source_index'] for row in records}),
                endpoint_checks=endpoint_checks,critical_polynomial_value_checks=polynomial_value_checks,
                records=records,no_earlier_executable_model_imported=True)


if __name__=='__main__': run(verify,'reduction_bridge_verification.json')
