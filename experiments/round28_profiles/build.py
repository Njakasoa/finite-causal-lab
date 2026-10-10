"""Exact mode-variance certificates; no continuous optimization.

Read two frozen exchangeable primals, derive global duals for every minimal
profile in the same classes. No asymmetric profile is optimized.
One process, standard library and Fraction, alarm 470 seconds.
"""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import lcm
from pathlib import Path
import hashlib, json, signal, sys, time

ROOT = Path(__file__).resolve().parents[2]


def solve3(A, b):
    tab = [[F(v) for v in row] + [F(rhs)] for row, rhs in zip(A, b)]
    for col in range(3):
        pivot = next(i for i in range(col, 3) if tab[i][col])
        tab[col], tab[pivot] = tab[pivot], tab[col]
        scale = tab[col][col]
        tab[col] = [x / scale for x in tab[col]]
        for i in range(3):
            if i != col:
                scale = tab[i][col]
                tab[i] = [x - scale * y for x, y in zip(tab[i], tab[col])]
    return [row[-1] for row in tab]


def categories(m, r, fL, fH, counts, potential):
    K = int((m-r)*fL+r*fH)
    x, y = potential
    modes = []
    for a in counts:
        b = K-a
        offset = (x-y)*(a-r*fH)/m
        mode = []
        for high, marked, size, frac in [(0,0,m-r-b,fL), (0,1,b,fL),
                                        (1,0,r-a,fH), (1,1,a,fH)]:
            if size:
                delta = marked-frac
                value = (x if high else y)*delta-offset
                mode.append(dict(high=high, marked=marked, size=size,
                                 delta=delta, potential=value))
        modes.append(mode)
    return modes


def cells(modes, layers):
    flat = [(t,c) for t,mode in enumerate(modes) for c in mode]
    index = {(t,c['high'],c['marked']):i for i,(t,c) in enumerate(flat)}
    out = []
    for choice in product(*modes):
        layer = sum(c['high'] for c in choice)
        if layer not in layers:
            continue
        high_marked = sum(c['high']*c['marked'] for c in choice)
        low_marked = sum((1-c['high'])*c['marked'] for c in choice)
        counts = [0]*len(flat)
        for t,c in enumerate(choice):
            counts[index[t,c['high'],c['marked']]] = 1
        out.append(dict(layer=layer, point=[high_marked,low_marked],
                        counts=counts,
                        sum=sum(c['potential'] for c in choice)))
    return flat,out


def build():
    source = ROOT/'experiments/round27/exchangeable_certificate.json'
    frozen = json.loads(source.read_text())
    cases = []
    for old in frozen['cases'][:2]:
        m,T,r = old['parameters'];l=m-r;k,h=divmod(T*r,m)
        fH,fL = F(old['marked'][0],r),F(old['marked'][1],l)
        x,y = map(F,old['potential']);E=F(old['energy'])
        NH,NL = T*r*fH*(1-fH),T*l*fL*(1-fL)
        N0=NH+NL
        layers=[]
        for row in old['layers']:
            j=row['layer'];mu=[j*fH,(T-j)*fL]
            points=row['points'];weights=list(map(F,row['weights']))
            ids=[i for i,w in enumerate(weights) if w]
            assert len(ids)==3
            A=[[1,*points[i]] for i in ids]
            cost=[(x*(points[i][0]-mu[0])+y*(points[i][1]-mu[1]))**2 for i in ids]
            plane=solve3(A,cost)
            assert all(plane[0]+plane[1]*i+plane[2]*v <=
                       (x*(i-mu[0])+y*(v-mu[1]))**2 for i,v in points)
            layers.append(dict(layer=j,mass=row['mass'],points=points,
                               weights=weights,dual_plane=plane))
        D=sum(F(row['mass'])*((row['layer']*fH+(T-row['layer'])*fL)%1)*
              (1-(row['layer']*fH+(T-row['layer'])*fL)%1) for row in layers)
        p=F(r,m);beta=F(h,m);sigma=p*(1-p)
        c=T*sigma/(T*T*sigma-beta*(1-beta))
        K=int(r*fH+l*fL);H=int(T*r*fH)
        low,high=max(0,K-l),min(r,K)
        profiles=[]
        coefficient=F(T,m)*(x-y)**2
        for counts in combinations_with_replacement(range(low,high+1),T):
            if sum(counts)!=H:continue
            Z=sum((a-r*fH)**2 for a in counts)
            penalty=coefficient*Z
            assert E>penalty
            modes=categories(m,r,fL,fH,counts,[x,y])
            _,all_cells=cells(modes,{row['layer'] for row in layers})
            profiles.append(dict(counts=counts,Z=Z,penalty=penalty,
                                 scale=E/(E-penalty),
                                 lower=E*E/(E-penalty),
                                 asymmetric=bool(Z),mode_categories=modes,
                                 cell_count=len(all_cells)))
        rec=dict(parameters=[m,T,r],cp_q=old['cp_q'],
                 period=lcm(F(k*(m-h),T*r).denominator,
                            F((T-k)*(m-h),T*l).denominator),
                 fractions=dict(low=fL,high=fH),potential=[x,y],
                 reference_energy=E,NH=NH,NL=NL,N0=N0,D=D,c=c,
                 layers=layers,penalty_coefficient=coefficient,
                 nonminimal_lower=(N0+2)**2/(T*(N0+2)-D),
                 global_constant=c*c*E/(2*m),profiles=profiles)
        if m==15:
            i,v=21,-22
            j=layers[0]['layer'];plane=layers[0]['dual_plane']
            cost=(x*(i-j*fH)+y*(v-(T-j)*fL))**2
            value=plane[0]+plane[1]*i+plane[2]*v
            assert value>cost
            rec['rejected_unbounded_extension']=dict(layer=j,point=[i,v],
                                                    cost=cost,plane_value=value)
        cases.append(rec)
    dependencies=['experiments/round27/exchangeable_certificate.json',
                  'experiments/round27/verify_exchangeable.py',
                  'proofs/exchangeable_profile_rationality.md',
                  'proofs/global_minimal_profile_question.md',
                  'proofs/uniform_profile_radius.md',
                  'proofs/block_profile_reduction.md','proofs/variance_escape.md']
    return dict(schema='asymmetric-minimal-quantitative-v1',cases=cases,
                source_sha256={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest()
                               for name in dependencies})


if __name__=='__main__':
    signal.alarm(470)
    started=time.monotonic();doc=build()
    Path(sys.argv[1]).write_text(json.dumps(doc,default=str,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status='BUILT',cases=len(doc['cases']),
                         profiles=sum(len(row['profiles']) for row in doc['cases']),
                         asymmetric_profiles=sum(z['asymmetric'] for row in doc['cases'] for z in row['profiles']),
                         seconds=time.monotonic()-started),sort_keys=True))
