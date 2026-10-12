"""Independent SG77 audit: component balances, CP obstruction and energy.

Only our own eight-category incidence reconstruction and the small historical
rational polynomial container are used. No SG77 constructor code is imported.
Finite profile checks supplement the universal polynomial identities and the
component proof; they are not a substitute for that proof.
"""
from fractions import Fraction as F
from itertools import product
from math import comb, gcd, lcm
from pathlib import Path
import argparse, hashlib, json, signal, time
from .model import Poly, variable, incidence, reduce_rows, affine_masses

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
NAMES = ('AL0','AL1','AH0','AH1','SL0','SL1','SH0','SH1')
BLOCKS = ((0,1),(2,3),(4,5),(6,7))
CELLS = tuple(('cube',c) for c in product((0,1),repeat=3))+tuple(
    ('line',c) for c in product(range(3),(0,1)))
RAW = ((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
       (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))


def dot(a,b):
    return sum((x*y for x,y in zip(a,b)),F(0))


def transpose(a):
    return list(map(list,zip(*a)))


def matmul(a,b):
    return [[dot(row,col) for col in transpose(b)] for row in a]


def rank(matrix):
    return len(reduce_rows([[F(v) for v in row] for row in matrix],len(matrix[0]))[1])


def nullspace(matrix):
    width=len(matrix[0]); table,pivots=reduce_rows([[F(v) for v in row] for row in matrix],width)
    out=[]
    for free in range(width):
        if free in pivots:continue
        v=[F(0)]*width;v[free]=F(1)
        for i,j in enumerate(pivots):v[j]=-table[i][free]
        assert all(dot(row,v)==0 for row in matrix)
        out.append(v)
    return out


def populations(profile):
    l,r,a,b,s=profile
    return (l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)


def margins(profile,layer):
    l,r,_,_,_=profile;c,h=2*l-r,2*r-l
    low,high=(F(2*c,3*l),F(c,3*r)) if layer==1 else (F(h,3*l),F(2*h,3*r))
    return [n*(2 if i<4 else 1)*(low if i%4<2 else high) for i,n in enumerate(populations(profile))]


def check_transport(profile,transports):
    assert min(populations(profile))>0
    for layer,transport in enumerate(transports,1):
        assert set(transport)<=set(CELLS)
        assert all(m>=0 for m in transport.values())
        observed=[sum((m*incidence(layer,*cell)[i] for cell,m in transport.items()),F(0)) for i in range(8)]
        assert observed==margins(profile,layer)


def graph(transports):
    neighbors=[set() for _ in NAMES]
    for layer,transport in enumerate(transports,1):
        for cell,mass in transport.items():
            assert mass>=0
            if mass==0:continue
            nodes=[i for i,n in enumerate(incidence(layer,*cell)) if n]
            for i in nodes:neighbors[i].update(nodes)
    pending=set(range(8));out=[]
    while pending:
        seed=min(pending);component={seed};front=[seed]
        while front:
            for i in neighbors[front.pop()]-component:
                component.add(i);front.append(i)
        pending-=component;out.append(sorted(component))
    return out


def raw_energy(transports):
    result=[[F(0)]*8 for _ in NAMES]
    for layer,transport in enumerate(transports,1):
        for cell,mass in transport.items():
            counts=incidence(layer,*cell)
            # Q(v)=3 sum_i counts_i v_i^2 - (sum_i counts_i v_i)^2.
            for i,j in product(range(8),repeat=2):
                result[i][j]+=mass*(3*counts[i]*(i==j)-counts[i]*counts[j])
    return result


def projection(profile):
    l,r,_,_,_=profile;n=populations(profile)
    weights=[F(v)*(2 if i<4 else 1) for i,v in enumerate(n)]
    gauges=([F(i<4) for i in range(8)],[F(i>=4) for i in range(8)],
            list(map(F,(-r,-r,l,l,-r,-r,l,l))))
    norms=[dot(weights,[x*x for x in g]) for g in gauges]
    assert norms==[2*(l+r),l+r,3*l*r*(l+r)]
    for i,j in product(range(3),repeat=2):
        if i!=j:assert dot(weights,[a*b for a,b in zip(gauges[i],gauges[j])])==0
    cols=[]
    for raw in transpose(RAW):
        image=list(map(F,raw))
        for gauge,norm in zip(gauges,norms):
            amount=dot(weights,[x*y for x,y in zip(raw,gauge)])/norm
            image=[x-amount*y for x,y in zip(image,gauge)]
        assert all(dot(weights,[x*y for x,y in zip(image,gauge)])==0 for gauge in gauges)
        cols.append(image)
    result=transpose(cols)
    assert rank(result)==5
    return result


def charge_vector(profile):
    l,r,a,b,s=profile
    fL,fH=F(3*a-s,3*l),F(3*b+s,3*r)
    return [F(n)*(2 if i<4 else 1)*(F(i%2)-(fL if i%4<2 else fH))
            for i,n in enumerate(populations(profile))]


def solve_system(matrix,rhs):
    width=len(matrix[0]);table,pivots=reduce_rows([[F(v) for v in row]+[F(b)] for row,b in zip(matrix,rhs)],width)
    if any(not any(row[:width]) and row[width] for row in table):return None
    point=[F(0)]*width
    for i,j in enumerate(pivots):point[j]=table[i][width]
    assert all(dot(row,point)==b for row,b in zip(matrix,rhs))
    return point,nullspace(matrix)


def cp_residues(profile):
    l,r,a,b,s=profile;c=2*l-r
    period=lcm(3*l//gcd(2*c,3*l),3*r//gcd(c,3*r))
    return period,[Q for Q in range(period) if (2*c*Q-2*r-3*a+s)%(3*l)==0
                   and (c*Q-r-3*b-s)%(3*r)==0]


def polynomial_identities():
    l,r,a,b,s,Q=map(variable,range(6));c,h,m=2*l-r,2*r-l,l+r
    n=populations((l,r,a,b,s));xi=(-r,-r,l,l,-r,-r,l,l)
    weights=tuple(v*(2 if i<4 else 1) for i,v in enumerate(n))
    identities=[]
    def zero(name,expression):
        assert not Poly.cast(expression).terms,name
        identities.append(name)
    zero('two_layer_balance_determinant', (2*c*r)*(2*h*l)-(c*l)*(h*r)-3*c*h*l*r)
    nums=[]
    for layer in (1,2):
        low,high=(2*c*r,c*l) if layer==1 else (h*r,2*h*l)
        nums.append([v*(low if i%4<2 else high) for i,v in enumerate(weights)])
    for i in range(8):
        zero('total_margin_'+str(i),nums[0][i]+nums[1][i]-3*l*r*weights[i])
        modal=1 if i<4 else -2
        LA=9*l*r*weights[i]*(i<4)-2*(nums[0][i]+nums[1][i])
        zero('modal_contrast_eigenvector_'+str(i),3*LA-9*l*r*weights[i]*modal)
        # Every cube/line has 2 A vertices, 1 S, and fixed layer-type sum.
        Lxi=9*l*r*weights[i]*xi[i]+h*nums[0][i]-c*nums[1][i]
        zero('common_type_eigenvector_'+str(i),Lxi-2*m*m*weights[i]*xi[i])
    zero('A_population_total',sum(n[:4],Poly(0))-m)
    zero('S_population_total',sum(n[4:],Poly(0))-m)
    zero('A_type_center',sum((n[i]*xi[i] for i in range(4)),Poly(0)))
    zero('S_type_center',sum((n[i]*xi[i] for i in range(4,8)),Poly(0)))
    zero('type_norm',sum((weights[i]*xi[i]**2 for i in range(8)),Poly(0))-3*l*r*m)
    # Exact coordinates entering the two subtractions in the physical form.
    uA=[sum((n[i]*RAW[i][j] for i in range(4)),Poly(0)) for j in range(5)]
    uS=[sum((n[i]*RAW[i][j] for i in range(4,8)),Poly(0)) for j in range(5)]
    v=[sum((weights[i]*xi[i]*RAW[i][j] for i in range(8)),Poly(0)) for j in range(5)]
    expected_difference=(a,r,b,-a+s,-b-s)
    expected_type=(-2*r*a,2*l*r,2*l*b,-r*(a-s),l*(b+s))
    for j in range(5):
        zero('raw_modal_difference_'+str(j),uA[j]-uS[j]-expected_difference[j])
        zero('raw_type_moment_'+str(j),v[j]-expected_type[j])
    # The primary charge is in H5. Therefore projected stationarity is
    # equivalent to the full invariant eight-category equation.
    delta=[]
    for i in range(8):
        mark=i%2
        delta.append(r*(3*l*mark-3*a+s) if i%4<2 else l*(3*r*mark-3*b-s))
    zero('charge_A_center',sum((n[i]*delta[i] for i in range(4)),Poly(0)))
    zero('charge_S_center',sum((n[i]*delta[i] for i in range(4,8)),Poly(0)))
    zero('charge_type_center',sum((weights[i]*xi[i]*delta[i] for i in range(8)),Poly(0)))
    expected_charge=(2*a*r*(3*l-3*a+s),-2*s*l*r,2*b*l*(3*r-3*b-s),
                     (a-s)*r*(3*l-3*a+s),(b+s)*l*(3*r-3*b-s))
    for j in range(5):
        actual=sum((weights[i]*delta[i]*RAW[i][j] for i in range(8)),Poly(0))
        zero('primary_charge_coordinate_'+str(j),actual-expected_charge[j])
    # Reconstruct the entire change in the Gram form under projection.
    # The gauge Gram matrix has modal block 2m[[1,-1],[-1,1]] and
    # type entry 2m^3. Clear its cross-term denominator 3lr, then
    # compare to the independently stated two rank-one corrections.
    zero('type_eigenvalue_numerator',9*l*r-c*h-2*m*m)
    denominator=3*l*r*m
    shifts=[(3*l*r*uA[j],3*l*r*uS[j],v[j]) for j in range(5)]
    pnums=[[denominator*RAW[i][j]-shifts[j][0]*(i<4)-shifts[j][1]*(i>=4)-xi[i]*shifts[j][2]
            for j in range(5)] for i in range(8)]
    for j in range(5):
        for label,actual,coordinate in (
            ('A_low',pnums[1][j]-pnums[0][j],0),('A_high',pnums[3][j]-pnums[2][j],2),
            ('S_low',pnums[5][j]-pnums[4][j],3),('S_high',pnums[7][j]-pnums[6][j],4),
            ('relative_type',pnums[2][j]-pnums[0][j]-pnums[6][j]+pnums[4][j],1)):
            zero('projection_injective_'+label+'_'+str(j),actual-denominator*(j==coordinate))
    for i,j in product(range(5),repeat=2):
        gi,gj=shifts[i],shifts[j];di,dj=expected_difference[i],expected_difference[j]
        cross=3*l*r*(2*(gi[0]-gi[1])*dj+2*(gj[0]-gj[1])*di)
        cross+=2*m*m*(gi[2]*v[j]+gj[2]*v[i])
        gauge=2*m*(gi[0]-gi[1])*(gj[0]-gj[1])+2*m**3*gi[2]*gj[2]
        projected=-denominator*cross+3*l*r*gauge
        required=3*l*r*(-18*l*l*r*r*m*di*dj-2*m**3*v[i]*v[j])
        zero('projected_energy_correction_'+str(i)+'_'+str(j),projected-required)
    # Eliminate the two category balances from the two possible oppositions.
    Ea,Eb=2*a-l-s,2*b-r+s
    zero('same_mark_proportion',2*(r*a-l*b)-r*Ea+l*Eb-s*(r+l))
    zero('checkerboard_proportion',2*(r*a-l*(r-b))-r*Ea-l*Eb-s*(r-l))
    residual=2*c*Q-2*r-3*a+s
    zero('CP_checkerboard_divisibility',2*residual+3*Ea-(4*Q-7)*l-4*(l-r)*(Q+1)+s)
    return identities


def partition_classification():
    l,r,a,b,s,_=map(variable,range(6));n=populations((l,r,a,b,s))
    cuts=[];candidates=[]
    for mask in range(1,256):
        if not mask&2 or mask==255:continue
        nodes={i for i in range(8) if mask&(1<<i)}
        both_blocks=all(len(nodes&set(block))==1 for block in BLOCKS)
        cuts.append(dict(nodes=sorted(nodes),both_components_meet_all_blocks=both_blocks))
        if not both_blocks:continue
        AL,AH,SL,SH=[sum((n[i] for i in block if i in nodes),Poly(0)) for block in BLOCKS]
        low=AL-SL;high=AH-SH
        if 5 in nodes:
            assert not (low-s).terms;reason='low_component_balance_would_force_s_zero'
        elif (3 in nodes)==(7 in nodes):
            expected=-s if 3 in nodes else s
            assert not (high-expected).terms;reason='high_component_balance_would_force_s_zero'
        elif 3 in nodes:
            reason='proportion_would_force_s_times_l_plus_r_zero'
        else:
            assert nodes=={1,2,4,7}
            reason='checkerboard_requires_l_equal_r_then_CP_forces_l_divides_s'
        candidates.append(dict(nodes=sorted(nodes),reason=reason))
    assert len(cuts)==127 and len(candidates)==8
    counts={reason:sum(row['reason']==reason for row in candidates) for reason in {row['reason'] for row in candidates}}
    assert sorted(counts.values())==[1,1,2,4]
    return cuts,candidates


def product_transport(profile,layer):
    l,r,a,b,s=profile;c,h=2*l-r,2*r-l
    alpha,rho,alpha_s,rho_s=F(a,l),F(b,r),F(a-s,l),F(b+s,r)
    out={}
    for kind,cell in CELLS:
        if kind=='cube':
            x,y,z=cell
            fractions=(alpha,rho,alpha_s) if layer==1 else (rho,alpha,rho_s)
            out[(kind,cell)]=F(2*(c if layer==1 else h),3)*product_fraction(fractions,cell)
        else:
            mark,other=cell
            repeat,single=(alpha,rho_s) if layer==1 else (rho,alpha_s)
            out[(kind,cell)]=F(c if layer==1 else h,3)*comb(2,mark)*repeat**mark*(1-repeat)**(2-mark)*(single if other else 1-single)
    return out


def product_fraction(fractions,marks):
    value=F(1)
    for fraction,mark in zip(fractions,marks):value*=fraction if mark else 1-fraction
    return value


def exact_controls():
    # All omitted cells are represented with explicit zero mass.
    nonCP=(3,3,2,1,1)
    hard={('cube',(1,0,0)):F(4,3),('line',(2,1)):F(2,3),
          ('cube',(0,1,1)):F(2,3),('line',(0,0)):F(1,3)}
    soft={('cube',(0,1,1)):F(4,3),('line',(0,0)):F(2,3),
          ('cube',(1,0,0)):F(2,3),('line',(2,1)):F(1,3)}
    transports=[{cell:transport.get(cell,F(0)) for cell in CELLS} for transport in (hard,soft)]
    check_transport(nonCP,transports)
    components=graph(transports);assert components==[[0,3,5,6],[1,2,4,7]]
    raw=raw_energy(transports);P=projection(nonCP);physical=matmul(matmul(transpose(P),raw),P)
    kernel=nullspace(physical)
    assert rank(raw)==6 and rank(physical)==4 and len(kernel)==1
    rhs=matmul(transpose(P),[[v] for v in charge_vector(nonCP)])
    rhs=[row[0] for row in rhs]
    assert all(dot(rhs,k)==0 for k in kernel)
    stationary=solve_system(physical,rhs);assert stationary is not None
    point,directions=stationary
    assert directions==kernel
    primary=matmul(P,[[v] for v in point]);primary=[row[0] for row in primary]
    assert [dot(row,primary) for row in raw]==charge_vector(nonCP)
    period,residues=cp_residues(nonCP);assert not residues
    # A CP profile can have a disconnected one-layer graph: the second layer
    # is genuinely required by the universal component proof.
    CP=(5,5,3,2,-1)
    first={('line',(0,0)):F(4,3),('line',(2,1)):F(1,3),
           ('cube',(1,0,0)):F(2,3),('cube',(1,0,1)):F(4,3),('cube',(1,1,1)):F(4,3)}
    first={cell:first.get(cell,F(0)) for cell in CELLS}
    second=product_transport(CP,2)
    check_transport(CP,(first,second))
    first_components=graph((first,));both_components=graph((first,second))
    assert len(first_components)==2 and both_components==[list(range(8))]
    cp_period,cp_values=cp_residues(CP);assert cp_values==[2] and cp_period==3
    M=raw_energy((first,second));R=projection(CP)
    assert rank(M)==7 and rank(matmul(matmul(transpose(R),M),R))==5
    # A true CP profile with a degenerate hard interval, two zero masses,
    # and an exact rational full stationary solution.
    singleton=(4,3,1,2,-1)
    cells=tuple(('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1)))+(
        ('line',(1,0)),('line',(2,0)),('line',(1,1)))
    base,variation=affine_masses(1,cells,-1,('cube',(0,1,1)))
    values=(F(1,4),F(2,3),F(1,4),F(1,3),F(0),F(0))
    base=[v.evaluate(values) for v in base]
    lo=max(-v/d for v,d in zip(base,variation) if d>0)
    hi=min(-v/d for v,d in zip(base,variation) if d<0)
    assert lo==hi==F(1,3)
    hard_masses=[v+lo*d for v,d in zip(base,variation)]
    assert hard_masses==[0,1,F(2,3),F(1,3),F(2,3),0,F(1,3)]
    transport=({cell:F(5,3)*mass for cell,mass in zip(cells,hard_masses)},product_transport(singleton,2))
    check_transport(singleton,transport)
    assert graph(transport)==[list(range(8))]
    single_raw=raw_energy(transport);single_P=projection(singleton)
    single_M=matmul(matmul(transpose(single_P),single_raw),single_P)
    single_rhs=[dot(row,charge_vector(singleton)) for row in transpose(single_P)]
    single_point,free=solve_system(single_M,single_rhs);assert not free
    single_primary=[dot(row,single_point) for row in single_P]
    assert [dot(row,single_primary) for row in single_raw]==charge_vector(singleton)
    assert rank(single_raw)==7 and rank(single_M)==5
    single_period,single_values=cp_residues(singleton)
    assert single_period==18 and single_values==[7]
    return dict(nonCP=dict(profile=nonCP,transports=[[[kind,list(cell),str(value)] for (kind,cell),value in transport.items()] for transport in transports],
                         components=components,raw_rank=6,physical_rank=4,physical_nullspace=kernel,
                         affine_stationarity_particular=point,affine_stationarity_directions=directions,
                         CP_period=period,CP_residues=residues,zero_masses=20),
                one_layer_CP=dict(profile=CP,CP_period=cp_period,CP_residues=cp_values,
                                  first_transport=[[kind,list(cell),str(value)] for (kind,cell),value in first.items()],
                                  first_layer_components=first_components,both_layer_components=both_components,
                                  full_raw_rank=7,full_physical_rank=5),
                singleton_CP=dict(profile=singleton,context=(1,0,-1),CP_period=single_period,CP_residues=single_values,
                                  hard_interval=(lo,hi),hard_cells=cells,hard_masses=hard_masses,
                                  raw_rank=7,physical_rank=5,rational_stationary_point=single_point,
                                  primary_eight_category_equations_exact=True,
                                  dual_or_branch_feasibility_claimed=False))


def bounded_profiles(bound):
    checked=cp_count=abstract_checkerboards=0
    for l,r in product(range(3,bound+1),repeat=2):
        if 2*l-r<=0 or 2*r-l<=0:continue
        for a,b,s in product(range(1,l),range(1,r),(-1,1)):
            profile=l,r,a,b,s
            if min(populations(profile))<=0:continue
            checked+=1;period,values=cp_residues(profile)
            checkerboard=(l==r and 2*a==l+s and 2*b==r-s)
            if checkerboard:abstract_checkerboards+=1;assert not values
            if values:
                cp_count+=1;assert not checkerboard
    return dict(max_l_r=bound,positive_profiles=checked,CP_profiles=cp_count,
                abstract_checkerboards=abstract_checkerboards,CP_checkerboards=0,
                scope='Finite implementation control; universality comes from component balances and the divisibility proof.')


def hard_pattern_controls():
    """Resolve the apparent fixed-zero-mass concern using primary margins."""
    out=[]
    for eh,lh,order in ((0,0,0),(0,1,-1),(0,1,1),(1,0,-1),(1,0,1),(1,1,0)):
        other=2*eh if eh==lh else (1 if order<0 else 2*lh)
        cells=tuple(('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1)))+(
            ('line',(eh,lh)),('line',(eh+1,lh)),('line',(other,1-lh)))
        lines={ix for kind,ix in cells if kind=='line'}
        assert not {(0,0),(2,1)}<=lines
        for sign in (-1,1):
            base,direction=affine_masses(1,cells,sign,('cube',(0,1,1)))
            expected=variable(1)+sign*variable(3)
            if lh==1:expected=1-expected
            assert direction[-1]==0 and not (base[-1]-expected).terms
            assert tuple(direction)==(1,-1,-1,1,1,-1,0)
            out.append(dict(context=(eh,lh,order),sign=sign,cells=cells,
                            fixed_mass_polynomial=[[list(k),str(v)] for k,v in sorted(base[-1].terms.items())],
                            fixed_mass='rhoS' if lh==0 else '1-rhoS',
                            fixed_mass_strict_by_eight_positive_populations=True,
                            hard_circuit_uses_only_six_varying_masses=True,
                            checkerboard_requires_absent_hard_line=True))
    return out


def run(bound):
    counts=[]
    for layer,cell in product((1,2),CELLS):
        vector=incidence(layer,*cell)
        assert sum(vector[:4])==2 and sum(vector[4:])==1
        assert sum(vector[i] for i in (0,1,4,5))==3-layer
        assert sum(vector[i] for i in (2,3,6,7))==layer
        counts.append(dict(layer=layer,cell=cell,category_counts=vector))
    cuts,candidates=partition_classification();identities=polynomial_identities()
    controls=exact_controls()
    return dict(status='PASS_INDEPENDENT_UNIVERSAL_CONNECTIVITY_REVIEW',
                scope='CP/AR52, T=3, k=1, canonical A2/S1 profile, eight strictly positive integer populations, c,h>0. Any nonnegative invariant categorical transport satisfying BOTH layer margins. No hardface, dual optimality or stationarity assumptions. PD concerns the invariant physical projected five-dimensional form, not the full unaveraged operator.',
                universal_cell_count_identities=counts,nontrivial_unoriented_cuts=cuts,
                surviving_four_block_partitions=candidates,polynomial_identities=identities,
                exact_negative_and_layer_controls=controls,bounded_profile_control=bounded_profiles(bound),
                hard_pattern_controls=hard_pattern_controls(),
                zero_individual_masses_allowed=True,only_positive_edges_define_components=True,
                universal_PD_at_admissible_boundary_transports=True,
                uniform_positive_eigenvalue_bound_over_varying_profiles=False,
                abstract_nonCP_transport_can_be_singular=True,
                global_degree_bound_32_changed=False,compiled_formalization=False,
                external_priority_or_major_breakthrough_established=False)


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'connectivity')
    ap.add_argument('--profile-bound',type=int,default=10);args=ap.parse_args()
    signal.alarm(540);started=time.monotonic();document=run(args.profile_bound)
    document['elapsed_seconds']=time.monotonic()-started
    dependencies=[Path(__file__),HERE/'model.py',ROOT/'proofs/canonical_profile_congruences.md',
                  ROOT/'experiments/round62_pure_cube/universal_polynomial.py']
    document['read_dependencies_sha256']={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in dependencies}
    args.output.mkdir(parents=True,exist_ok=True)
    (args.output/'connectivity_verification.json').write_text(json.dumps(document,indent=2,default=str)+'\n')
    print(json.dumps(dict(status=document['status'],cell_count_identities=len(document['universal_cell_count_identities']),
                         cuts=len(document['nontrivial_unoriented_cuts']),candidates=len(document['surviving_four_block_partitions']),
                         polynomial_identities=len(document['polynomial_identities']),
                         bounded_profile_control=document['bounded_profile_control'],elapsed_seconds=document['elapsed_seconds']),sort_keys=True))


if __name__=='__main__':main()
