"""Finite exact partition audit and primary singular counterexamples, SG77.

The all-profile theorem is the analytical argument in classification.md.
Enumeration here is exhaustive over eight-vertex partitions, not a grid over
populations, transports, or parameters. No old executable model is imported.
"""
from fractions import Fraction as F
from itertools import product
from .exact import (dot,rank,nullspace,solve,determinant,matmul,transpose,
                    const,var,add,scale,mul,polynomial_record)
from .graph import (NAMES,BLOCKS,CELLS,CONTEXTS,category_vertices,category_counts,
                    column,target,populations,slopes,hard_cells,actual_transport,
                    check_margins,components,primary_matrix,physical_system,
                    constraints,projection,charge,cp_necessary)
from .cli import run


def partitions(n):
    def rec(i,blocks):
        if i==n:
            yield tuple(tuple(block) for block in blocks); return
        for k in range(len(blocks)):
            blocks[k].append(i); yield from rec(i+1,blocks); blocks[k].pop()
        blocks.append([i]); yield from rec(i+1,blocks); blocks.pop()
    yield from rec(0,[])


def population_polynomials():
    l,r,a,b,s=[var(x) for x in ('l','r','a','b','s')]
    return (add(l,scale(a,-1)),a,add(r,scale(b,-1)),b,
            add(l,scale(a,-1),s),add(a,scale(s,-1)),
            add(r,scale(b,-1),scale(s,-1)),add(b,s))


def partition_audit():
    all_partitions=list(partitions(8)); assert len(all_partitions)==4140
    # Positive margins plus the two-layer component lemma imply every
    # component meets all four two-vertex blocks.
    surviving=[p for p in all_partitions if all(all(set(block)&set(group) for group in BLOCKS) for block in p)]
    assert len(surviving)==9
    assert sum(len(p)==1 for p in surviving)==1 and sum(len(p)==2 for p in surviving)==8
    l,r,a,b,s,Q,k=[var(x) for x in ('l','r','a','b','s','Q','k')]
    n=population_polynomials(); records=[]; reasons={}
    for partition in surviving:
        if len(partition)==1: continue
        block=next(set(block) for block in partition if 1 in block)
        assert len(block)==4 and all(len(block&set(group))==1 for group in BLOCKS)
        j=next(i-2 for i in block if i in (2,3))
        low_s=next(i-4 for i in block if i in (4,5))
        high_s=next(i-6 for i in block if i in (6,7))
        eL=add(n[1],scale(n[4+low_s],-1))
        eH=add(n[2+j],scale(n[6+high_s],-1))
        ratio=add(mul(l,n[2+j]),scale(mul(r,n[1]),-1))
        record=dict(component=[NAMES[i] for i in sorted(block)],
                    low_balance=polynomial_record(eL),high_balance=polynomial_record(eH),
                    proportionality=polynomial_record(ratio))
        if low_s==1:
            assert eL==s
            reason='low_balance_forces_s_zero'
        elif high_s==j:
            assert eH==scale(s,-1 if j else 1)
            reason='high_balance_forces_s_zero'
        else:
            assert eL==add(scale(a,2),scale(l,-1),scale(s,-1))
            reduced=add(scale(ratio,2),scale(mul(l,eH),-1),mul(r,eL))
            expected=mul(s,add(l,scale(r,-1))) if j==0 else scale(mul(s,add(l,r)),-1)
            assert reduced==expected
            record['reduced_proportionality']=polynomial_record(reduced)
            if j==1: reason='positive_l_plus_r_contradicts_s_nonzero'
            else:
                reason='exceptional_equal_types_violates_CP'
                assert block=={1,2,4,7}
                # Exact divisibility certificate: E=0 is the first CP
                # congruence with its integer quotient k retained.
                c=add(scale(l,2),scale(r,-1))
                E=add(scale(mul(c,Q),2),scale(r,-2),scale(a,-3),s,scale(mul(l,k),-3))
                lhs=add(scale(E,2),scale(eL,3))
                rhs=add(mul(l,add(scale(Q,4),const(-7),scale(k,-6))),scale(s,-1),
                        mul(add(l,scale(r,-1)),add(scale(Q,4),const(4))))
                assert lhs==rhs
                record['CP_divisibility_identity']=polynomial_record(rhs)
                record['forced_profile']='l=r=L, 2a=L+s, 2b=L-s; L divides s'
        record['rejection']=reason; records.append(record)
        reasons[reason]=reasons.get(reason,0)+1
    assert reasons=={'low_balance_forces_s_zero':4,'high_balance_forces_s_zero':2,
                    'positive_l_plus_r_contradicts_s_nonzero':1,
                    'exceptional_equal_types_violates_CP':1}
    # The determinant identity for the two component-balance equations.
    c,h=add(scale(l,2),scale(r,-1)),add(scale(r,2),scale(l,-1))
    clear=[[scale(mul(c,r),2),mul(c,l)],[mul(h,r),scale(mul(h,l),2)]]
    det=add(mul(clear[0][0],clear[1][1]),scale(mul(clear[0][1],clear[1][0]),-1))
    assert det==scale(mul(mul(c,h),mul(l,r)),3)
    return dict(all_partitions=4140,partitions_meeting_all_blocks=9,
                disconnected_candidates=records,rejection_counts=reasons,
                cleared_component_balance_determinant=polynomial_record(det))


def hard_face_audit():
    records=[]
    candidates=[p for p in partitions(8) if len(p)==2 and all(all(set(block)&set(g) for g in BLOCKS) for block in p)]
    for context in CONTEXTS:
        cells=hard_cells(context)
        direction=(1,-1,-1,1,1,-1,0)
        assert [sum(d*column(1,cell)[i] for cell,d in zip(cells,direction)) for i in range(6)]==[0]*6
        raw=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
             (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
        rows=[[sum(raw[k][i] for k in category_vertices(1,cell)) for i in range(5)] for cell in cells]
        variation=[[sum(d*row[i]*row[j] for d,row in zip(direction,rows)) for j in range(5)] for i in range(5)]
        e,L,_=context
        assert variation==[[-2*e,1,0,0,-L],[1,0,0,0,0],[0,0,0,1,0],[0,0,1,0,0],[-L,0,0,0,0]]
        assert rank(variation)==4 and determinant([row[:4] for row in variation[:4]])==1
        passing=[]
        for partition in candidates:
            allowed=[cell for cell in hard_cells(context) if any(set(category_vertices(1,cell))<=set(block) for block in partition)]
            covered={i for cell in allowed for i in category_vertices(1,cell)}
            if covered==set(range(8)):
                passing.append(dict(partition=[[NAMES[i] for i in b] for b in partition],allowed_cells=allowed))
                block=next(set(b) for b in partition if 1 in b)
                assert block=={1,2,4,6}
                # Same-mark high categories differ in population by s.
                assert 2 in block and 6 in block
        expected=1 if context in ((0,1,1),(1,0,1)) else 0
        assert len(passing)==expected
        records.append(dict(context=context,hard_direction=direction,hard_cost_variation=variation,
                            hard_variation_rank=4,disconnected_hard_coverage_candidates=passing,
                            both_required_exceptional_lines_present=(('line',(2,1)) in hard_cells(context) and ('line',(0,0)) in hard_cells(context))))
        assert not records[-1]['both_required_exceptional_lines_present']
    return records


def product_transports(profile):
    l,r,a,b,s=profile
    alpha,rho,alpha_s,rho_s=F(a,l),F(b,r),F(a-s,l),F(b+s,r)
    out=[]
    for layer in (1,2):
        first,second,third=(alpha,rho,alpha_s) if layer==1 else (rho,alpha,rho_s)
        line_p,line_s=(alpha,rho_s) if layer==1 else (rho,alpha_s)
        masses=[]
        for kind,ix in CELLS:
            if kind=='cube':
                masses.append(2*(first if ix[0] else 1-first)*(second if ix[1] else 1-second)*(third if ix[2] else 1-third))
            else:
                n,L=ix
                masses.append((2 if n==1 else 1)*line_p**n*(1-line_p)**(2-n)*(line_s if L else 1-line_s))
        out.append(actual_transport(profile,CELLS,masses,layer))
    return out


def energy_record(profile,transports):
    margins=check_margins(profile,transports)
    matrix,rhs,raw,p=physical_system(profile,transports)
    groups=components(transports)
    assert rank(raw)==8-len(groups)
    kernel=nullspace(matrix)
    compatibility=[dot(rhs,v) for v in kernel]
    solution=solve(matrix,rhs)
    if solution is not None:
        point,directions=solution
        h=[dot(row,point) for row in p]
        assert [dot(row,h) for row in raw]==charge(profile)
    return dict(profile=profile,populations=populations(profile),layer_incidence_margins=margins,
                transports=[[[cell,mass] for cell,mass in sorted(t.items())] for t in transports],
                components=[[NAMES[i] for i in g] for g in groups],raw8_rank=rank(raw),
                physical5_matrix=matrix,physical5_rhs=rhs,physical5_rank=rank(matrix),
                physical5_kernel=kernel,rhs_kernel_pairings=compatibility,
                affine_stationarity_family=solution,
                primary_eight_residuals_zero=(solution is not None))



def universal_projection_audit():
    l,r,a,b,sign=[var(x) for x in ('l','r','a','b','s')]
    n=population_polynomials()
    xi=[scale(r,-1)]*2+[l]*2+[scale(r,-1)]*2+[l]*2
    lr=mul(l,r); den=scale(mul(lr,add(l,r)),3)
    raw=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
         (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
    dA=(a,r,b,{},{}); dS=({},{},{},add(a,scale(sign,-1)),add(b,sign))
    K=(scale(mul(r,a),-2),scale(lr,2),scale(mul(l,b),2),
       scale(mul(r,add(a,scale(sign,-1))),-1),mul(l,add(b,sign)))
    image=[]
    for i in range(8):
        center=dA if i<4 else dS
        image.append([add(scale(den,raw[i][j]),scale(mul(lr,center[j]),-3),
                          scale(mul(xi[i],K[j]),-1)) for j in range(5)])
    for j in range(5):
        assert not add(*(mul(n[i],image[i][j]) for i in range(4)))
        assert not add(*(mul(n[i],image[i][j]) for i in range(4,8)))
        assert not add(*(scale(mul(mul(n[i],xi[i]),image[i][j]),2 if i<4 else 1) for i in range(8)))
    contrast_rows=(
        (-1,1,0,0,0,0,0,0),(0,0,-1,1,0,0,0,0),
        (0,0,0,0,-1,1,0,0),(0,0,0,0,0,0,-1,1),
        (-1,0,1,0,1,0,-1,0))
    coordinate_order=(0,2,3,4,1)
    for row,coordinate in zip(contrast_rows,coordinate_order):
        for j in range(5):
            assert add(*(scale(image[i][j],row[i]) for i in range(8)))==scale(den,j==coordinate)
    norm=add(*(scale(mul(n[i],mul(xi[i],xi[i])),2 if i<4 else 1) for i in range(8)))
    assert norm==den
    # Delta belongs to the physical subspace, with denominator 3lr.
    flow=add(scale(a,3),scale(sign,-1)); fhigh=add(scale(b,3),sign)
    delta=(scale(mul(r,flow),-1),add(scale(lr,3),scale(mul(r,flow),-1)),
           scale(mul(l,fhigh),-1),add(scale(lr,3),scale(mul(l,fhigh),-1)))*2
    assert not add(*(mul(n[i],delta[i]) for i in range(4)))
    assert not add(*(mul(n[i],delta[i]) for i in range(4,8)))
    assert not add(*(scale(mul(mul(n[i],xi[i]),delta[i]),2 if i<4 else 1) for i in range(8)))
    c,h=add(scale(l,2),scale(r,-1)),add(scale(r,2),scale(l,-1))
    S1,S2=add(l,scale(r,-2)),c
    eigen_numerator=add(scale(lr,9),scale(mul(c,h),-1))
    assert eigen_numerator==scale(mul(add(l,r),add(l,r)),2)
    low=add(scale(lr,-9),scale(mul(c,S1),-2),scale(mul(h,S2),-1))
    high=add(scale(lr,9),scale(mul(c,S1),-1),scale(mul(h,S2),-2))
    assert low==scale(eigen_numerator,-1) and high==eigen_numerator
    return dict(common_positive_denominator=polynomial_record(den),centering_identities=15,
                injective_five_contrast_identities=25,type_norm_identity=True,
                charge_physical_subspace_identities=3,
                type_eigenvalue_numerator=polynomial_record(eigen_numerator),
                type_eigenvalue='2(l+r)^2/(3lr)',mode_contrast_eigenvalue=3,
                projection_and_full_stationarity_are_universal_identities=True)

def counterexamples():
    # All margins, s=+1, and positive populations hold. CP does not. The
    # forbidden disconnect is therefore actually attainable outside CP.
    profile=(3,3,2,1,1)
    hard={('cube',(1,0,0)):F(4,3),('cube',(0,1,1)):F(2,3),
          ('line',(2,1)):F(2,3),('line',(0,0)):F(1,3)}
    soft={('cube',(0,1,1)):F(4,3),('cube',(1,0,0)):F(2,3),
          ('line',(0,0)):F(2,3),('line',(2,1)):F(1,3)}
    data=energy_record(profile,(actual_transport(profile,tuple(hard),tuple(hard.values()),1),
                                actual_transport(profile,tuple(soft),tuple(soft.values()),2)))
    assert data['raw8_rank']==6 and data['physical5_rank']==4
    assert data['rhs_kernel_pairings']==[F(0)]
    assert data['physical5_kernel']==[[F(1),F(2),F(-1),F(-1),F(1)]]
    assert all(not cp_necessary(profile,Q) for Q in range(3))
    point=[
        x+y for x,y in zip(data['affine_stationarity_family'][0],data['affine_stationarity_family'][1][0])]
    assert point==[F(17,20),F(13,20),F(1,5),F(7,20),F(1)]
    x,y,z,u,w=point
    assert x>max(z,u)>0 and w>0
    hard_cost_descent=(2*x)**2+w*w-(2*x+w)**2
    assert hard_cost_descent==-4*x*w==F(-17,5)
    positive=(('line',(2,0)),('line',(0,1)))
    negative=(('line',(0,0)),('line',(2,1)))
    assert [sum(column(1,cell)[i] for cell in positive)-sum(column(1,cell)[i] for cell in negative) for i in range(6)]==[0]*6
    h=[dot(row,point) for row in projection(profile)]
    physical_cost_difference=sum(sum(h[i] for i in category_vertices(1,cell))**2 for cell in positive)-sum(
        sum(h[i] for i in category_vertices(1,cell))**2 for cell in negative)
    assert physical_cost_difference==hard_cost_descent
    data['strict_branch_stationary_point']=point
    data['hard_line_dual_descent']=dict(positive_direction_cells=(('line',(2,0)),('line',(0,1))),
                                          negative_direction_cells=(('line',(0,0)),('line',(2,1))),
                                          cost_difference=hard_cost_descent)
    data['strict_branch_affine_parameter_interval']=(F(3,4),F(6,5))
    data['CP_rejected_in_full_period']=3
    data['scope']='Valid abstract two-layer transport; not CP, not a hard1000 exposed saddle'
    # A second example illustrates why kernel compatibility must be tested.
    balanced=(2,2,1,1,0)
    hard={('cube',(1,0,0)):F(1),('cube',(0,1,1)):F(1),
          ('line',(2,0)):F(1,2),('line',(0,1)):F(1,2)}
    soft={('cube',(0,1,0)):F(1),('cube',(1,0,1)):F(1),
          ('line',(0,0)):F(1,2),('line',(2,1)):F(1,2)}
    incompatible=energy_record(balanced,(actual_transport(balanced,tuple(hard),tuple(hard.values()),1),
                                       actual_transport(balanced,tuple(soft),tuple(soft.values()),2)))
    assert incompatible['physical5_rank']==4 and incompatible['affine_stationarity_family'] is None
    assert any(incompatible['rhs_kernel_pairings'])
    incompatible['scope']='Balanced abstract populations outside s=+-1 theorem; stationarity impossible by B perpendicular kernel test'
    # CP and both full layers can hold while the hard layer ALONE disconnects.
    profile=(5,5,3,2,-1)
    assert cp_necessary(profile,2)
    hard={('cube',(1,0,0)):F(6,25),('cube',(1,0,1)):F(24,25),
          ('cube',(1,1,0)):F(4,25),('cube',(1,1,1)):F(16,25),
          ('line',(0,0)):F(4,5),('line',(2,1)):F(1,5)}
    hard=actual_transport(profile,tuple(hard),tuple(hard.values()),1)
    soft=product_transports(profile)[1]
    one_layer=energy_record(profile,(hard,soft))
    hard_groups=components((hard,{}))
    assert hard_groups==[[0,6],[1,2,3,4,5,7]]
    assert len(one_layer['components'])==1 and one_layer['physical5_rank']==5
    one_layer['hard_only_components']=[[NAMES[i] for i in g] for g in hard_groups]
    one_layer['CP_class']=dict(residue=2,period=3)
    one_layer['scope']='CP-compatible two-layer transport; the hard graph alone is disconnected'
    return dict(dropping_CP=data,incompatible_kernel=incompatible,hard_layer_alone=one_layer)


def verify():
    partition=partition_audit(); faces=hard_face_audit()
    for layer in (1,2):
        for cell in CELLS:
            counts=category_counts(layer,cell); col=column(layer,cell)
            assert sum(counts[:4])==2 and sum(counts[4:])==1
            assert sum((1 if i<4 else -2)*counts[i] for i in range(8))==0
            assert sum(counts[i] for i in (2,3,6,7))==layer
            if layer==1:
                reconstructed=(col[0]+2*col[1]-col[2],col[2],col[0]-col[3],col[3],col[0]-col[5],col[5],col[1]-col[4],col[4])
            else:
                reconstructed=(col[0]-col[2],col[2],col[0]+2*col[1]-col[5],col[5],col[1]-col[4],col[4],col[0]-col[3],col[3])
            assert counts==reconstructed
    ordinary=[]
    for profile,Q in (((5,6,2,3,1),4),((5,5,3,2,-1),2),((5,8,3,1,1),6)):
        assert cp_necessary(profile,Q)
        transports=product_transports(profile)
        record=energy_record(profile,transports)
        assert record['physical5_rank']==5 and record['raw8_rank']==7
        # Rational graph-based projection independently compared with the
        # historical closed gauge formula, on every coordinate basis vector.
        l,r,a,b,s=profile; P=projection(profile)
        for j in range(5):
            x,y,z,u,w=[F(j==i) for i in range(5)]
            dA=F(a*x+r*y+b*z,l+r); dS=F((a-s)*u+(b+s)*w,l+r)
            tau=(2*y+2*F(b,r)*z+F(b+s,r)*w-2*dA-dS)/(3*l)
            expected=(-dA+tau*r,x-dA+tau*r,y-dA-tau*l,y+z-dA-tau*l,
                      -dS+tau*r,u-dS+tau*r,-dS-tau*l,w-dS-tau*l)
            assert tuple(row[j] for row in P)==expected
        ordinary.append(dict(profile=profile,CP_residue=Q,raw8_rank=7,physical5_rank=5,
                             determinant=determinant(record['physical5_matrix'])))
    return dict(status='PASS',scope='Exact finite graph classification plus analytical all-profile connection/PD theorem; no new causal optimum or support exclusion',
                partition_audit=partition,one_hard_pair_patterns=faces,orbit_count_identities=28,
                universal_projection=universal_projection_audit(),
                primary_projection_fixtures=ordinary,counterexamples=counterexamples(),
                no_earlier_executable_model_imported=True)


if __name__=='__main__': run(verify,'classification_verification.json')
