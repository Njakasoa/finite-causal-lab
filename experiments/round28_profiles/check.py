"""Independent exact checker of mode-variance and global class certificates.

No import of builder, LP, optimizer, or previous verification code.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import factorial, lcm
from pathlib import Path
import json, signal, sys, time


def make_modes(m,T,r,fL,fH,counts,x,y):
    K=(m-r)*fL+r*fH
    assert K.denominator==1
    modes=[]
    for a in counts:
        b=int(K)-a
        z=F(a)-r*fH
        mode=[]
        for high in (0,1):
            size=r if high else m-r
            marked_count=a if high else b
            frac=fH if high else fL
            coefficient=x if high else y
            for marked in (0,1):
                number=marked_count if marked else size-marked_count
                assert number>=0
                if number:
                    delta=F(marked)-frac
                    mode.append(dict(high=high,marked=marked,size=number,
                                     delta=delta,
                                     potential=coefficient*delta-(x-y)*z/m))
        assert sum(c['size']*c['delta'] for c in mode)==0
        assert sum(c['size']*c['potential'] for c in mode)==0
        modes.append(mode)
    return modes


def parsed_modes(archived):
    return [[dict(high=c['high'],marked=c['marked'],size=c['size'],
                  delta=F(c['delta']),potential=F(c['potential']))
             for c in mode] for mode in archived]


def verify(doc):
    assert doc['schema']=='asymmetric-minimal-quantitative-v1'
    assert [row['parameters'] for row in doc['cases']]==[[15,3,6],[33,3,12]]
    total_cells=reference_cells=asymmetric=profile_count=0
    summaries=[]
    for rec in doc['cases']:
        m,T,r=rec['parameters'];l=m-r;k,h=divmod(T*r,m)
        q=rec['cp_q'];a=(m-h)*q+r*(k+1-T)
        period=lcm(F(k*(m-h),T*r).denominator,
                   F((T-k)*(m-h),T*l).denominator)
        assert rec['period']==period
        dL=F((T-k)*a,T*l);dH=F(k*a,T*r)
        fL,fH=dL%1,dH%1
        assert F(rec['fractions']['low'])==fL
        assert F(rec['fractions']['high'])==fH
        assert (r*fH).denominator==(l*fL).denominator==1
        x,y=map(F,rec['potential']);E=F(rec['reference_energy'])
        NH,NL=T*r*fH*(1-fH),T*l*fL*(1-fL)
        N=NH+NL
        assert F(rec['NH'])==NH and F(rec['NL'])==NL and F(rec['N0'])==N
        assert E==x*NH+y*NL>0 and x!=y
        layers=rec['layers']
        expected_layers=[j for j,mass in [(k,m-h),(k+1,h)] if mass]
        assert [row['layer'] for row in layers]==expected_layers
        reference_variance=F(0);D=F(0);layer_map={}
        for row in layers:
            j=row['layer'];mass=m-h if j==k else h
            assert row['mass']==mass
            points=list(product(range(j+1),range(T-j+1)))
            assert row['points']==[list(p) for p in points]
            weights=list(map(F,row['weights']))
            assert len(weights)==len(points) and min(weights)>=0 and sum(weights)==1
            muH,muL=j*fH,(T-j)*fL
            assert sum(w*i for w,(i,v) in zip(weights,points))==muH
            assert sum(w*v for w,(i,v) in zip(weights,points))==muL
            plane=list(map(F,row['dual_plane']))
            assert len(plane)==3
            values=[(x*(i-muH)+y*(v-muL))**2 for i,v in points]
            affine=[plane[0]+plane[1]*i+plane[2]*v for i,v in points]
            assert all(p<=cost for p,cost in zip(affine,values))
            value=sum(w*cost for w,cost in zip(weights,values))
            assert value==sum(w*p for w,p in zip(weights,affine))
            reference_variance+=mass*value
            frac=(muH+muL)%1
            D+=mass*frac*(1-frac)
            layer_map[j]=dict(mass=mass,plane=plane,
                              weights=dict(zip(points,weights)))
        assert F(rec['D'])==D
        assert T*(NH*x*x+NL*y*y)-reference_variance==E

        # Explicit lift of the reference primal to every mode/category cell.
        counts=[int(r*fH)]*T
        modes=make_modes(m,T,r,fL,fH,counts,x,y)
        degrees={(j,t,c['high'],c['marked']):F(0)
                 for j in expected_layers for t,mode in enumerate(modes) for c in mode}
        image={(t,c['high'],c['marked']):F(0)
               for t,mode in enumerate(modes) for c in mode}
        for choice in product(*modes):
            j=sum(c['high'] for c in choice)
            if j not in layer_map:continue
            i=sum(c['high']*c['marked'] for c in choice)
            v=sum((1-c['high'])*c['marked'] for c in choice)
            number=factorial(T)//(factorial(i)*factorial(j-i)*
                                  factorial(v)*factorial(T-j-v))
            weight=layer_map[j]['mass']*layer_map[j]['weights'][i,v]/number
            S=sum(c['potential'] for c in choice)
            for t,c in enumerate(choice):
                degrees[j,t,c['high'],c['marked']]+=weight
                image[t,c['high'],c['marked']]+=weight*S
            reference_cells+=1
        for t,mode in enumerate(modes):
            for c in mode:
                key=(t,c['high'],c['marked'])
                for j in expected_layers:
                    degree=F(layer_map[j]['mass']*(j if c['high'] else T-j),
                             T*(r if c['high'] else l))
                    assert degrees[(j,)+key]==c['size']*degree
                assert T*c['size']*c['potential']-image[key]==c['size']*c['delta']

        coefficient=F(T,m)*(x-y)**2
        assert coefficient==F(rec['penalty_coefficient'])>0
        K=int(l*fL+r*fH);H=int(T*r*fH)
        expected=[z for z in combinations_with_replacement(
            range(max(0,K-l),min(r,K)+1),T) if sum(z)==H]
        assert [tuple(row['counts']) for row in rec['profiles']]==expected
        for profile in rec['profiles']:
            counts=profile['counts']
            Z=sum((F(a)-r*fH)**2 for a in counts)
            penalty=coefficient*Z
            assert Z==F(profile['Z']) and penalty==F(profile['penalty'])
            assert E>penalty
            scale=E/(E-penalty);lower=E*E/(E-penalty)
            assert scale==F(profile['scale']) and lower==F(profile['lower'])
            assert bool(Z)==profile['asymmetric']
            modes=make_modes(m,T,r,fL,fH,counts,x,y)
            assert modes==parsed_modes(profile['mode_categories'])
            assert sum(c['size']*c['delta']**2 for mode in modes for c in mode)==N
            assert sum(c['size']*c['delta']*c['potential'] for mode in modes for c in mode)==E
            assert sum(c['size']*c['potential']**2 for mode in modes for c in mode)==\
                   NH*x*x+NL*y*y-(x-y)**2*Z/m
            # A global LP upper certificate for h'L_Bh, checked cell by cell.
            dual_rhs=F(0)
            for j,row in layer_map.items():
                plane=row['plane']
                for mode in modes:
                    for c in mode:
                        hp=scale*c['potential']
                        dual=T*hp*hp-scale*scale*(plane[0]/T+
                              plane[1]*c['high']*c['marked']+
                              plane[2]*(1-c['high'])*c['marked'])
                        degree=F(row['mass']*(j if c['high'] else T-j),
                                 T*(r if c['high'] else l))
                        dual_rhs+=c['size']*degree*dual
            checked_cells=0
            for choice in product(*modes):
                j=sum(c['high'] for c in choice)
                if j not in layer_map:continue
                plane=layer_map[j]['plane']
                values=[scale*c['potential'] for c in choice]
                quad=T*sum(z*z for z in values)-sum(values)**2
                dual=sum(T*z*z-scale*scale*(plane[0]/T+
                         plane[1]*c['high']*c['marked']+
                         plane[2]*(1-c['high'])*c['marked'])
                         for z,c in zip(values,choice))
                assert dual>=quad
                checked_cells+=1
            assert checked_cells==profile['cell_count']
            assert dual_rhs==scale*scale*(E-penalty)
            assert 2*scale*E-dual_rhs==lower
            assert lower>E if Z else lower==E
            total_cells+=checked_cells;profile_count+=1;asymmetric+=bool(Z)

        # GN excludes the infinite set of nonminimal profiles simultaneously.
        assert T>=3 and N>0 and D<=N and T*N>2*D
        nonminimal=(N+2)**2/(T*(N+2)-D)
        assert nonminimal==F(rec['nonminimal_lower'])>E
        p=F(r,m);beta=F(h,m);sigma=p*(1-p)
        c=T*sigma/(T*T*sigma-beta*(1-beta))
        assert c==F(rec['c'])
        constant=c*c*E/(2*m)
        assert constant==F(rec['global_constant'])
        if m==15:
            failure=rec['rejected_unbounded_extension']
            assert failure['layer']==1 and failure['point']==[21,-22]
            i,v=failure['point'];plane=layer_map[1]['plane']
            cost=(x*(i-fH)+y*(v-(T-1)*fL))**2
            value=plane[0]+plane[1]*i+plane[2]*v
            assert cost==F(failure['cost']) and value==F(failure['plane_value'])
            assert value>cost and (i,v) not in layer_map[1]['weights']
        summaries.append(dict(parameters=[m,T,r],global_energy=str(E),
                              residue=q%period,period=period,
                              global_constant=str(constant),
                              penalty_coefficient=str(coefficient),
                              unique_profile_orbit=True,
                              minimal_profiles=len(expected)))
    return dict(status='PASS',cases=summaries,profiles=profile_count,
                asymmetric_profiles=asymmetric,dual_cells=total_cells,
                reference_primal_cells=reference_cells,rejected_unbounded_extension=1)


def mutations(doc):
    bad=[]
    z=deepcopy(doc);z['cases'][0]['reference_energy']='1';bad.append(z)
    z=deepcopy(doc);z['cases'][0]['potential'][0]='1';bad.append(z)
    z=deepcopy(doc);z['cases'][0]['layers'][0]['dual_plane'][0]='999';bad.append(z)
    z=deepcopy(doc);z['cases'][0]['penalty_coefficient']='0';bad.append(z)
    z=deepcopy(doc);z['cases'][0]['profiles'].pop(0);bad.append(z)
    z=deepcopy(doc);z['cases'][0]['profiles'][0]['lower']='0';bad.append(z)
    z=deepcopy(doc);z['cases'][1]['fractions']['high']='1/2';bad.append(z)
    z=deepcopy(doc);z['cases'][1]['global_constant']='0';bad.append(z)
    z=deepcopy(doc);z['cases'][1]['profiles'][0]['mode_categories'][0][0]['potential']='0';bad.append(z)
    z=deepcopy(doc);z['cases'][0]['nonminimal_lower']='0';bad.append(z)
    for corrupted in bad:
        try:verify(corrupted)
        except (AssertionError,ValueError,ZeroDivisionError):continue
        raise AssertionError('invalid mutation accepted')
    return len(bad)


if __name__=='__main__':
    signal.alarm(470);started=time.monotonic()
    doc=json.loads(Path(sys.argv[1]).read_text())
    result=verify(doc);result['invalid_mutations']=mutations(doc)
    result['seconds']=time.monotonic()-started
    print(json.dumps(result,indent=2,sort_keys=True))
