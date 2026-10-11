"""Independent exact labeled lift, PSD argument, CP seed, and energy review."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
from collections import Counter
from hashlib import sha256
import argparse,json,signal,time
from independent import reconstruct,orbits,counts,POP,PER_MODE,CHARGE
from algebra import add,neg,scale,mul,deriv,value,division,bound,Field
HERE=Path(__file__).resolve().parent

def sturm(poly):
    seq=[list(map(F,poly)),deriv(poly)]
    while any(seq[-1]):
        remainder=division(seq[-2],seq[-1])[1]
        if not any(remainder):break
        seq.append(neg(remainder))
    return seq

def variations(seq,x):
    signs=[1 if value(p,x)>0 else -1 for p in seq if value(p,x)]
    return sum(a!=b for a,b in zip(signs,signs[1:]))

def rank(matrix):
    a=[row[:] for row in matrix];r=0
    for j in range(len(a[0])):
        piv=next((i for i in range(r,len(a)) if a[i][j]),None)
        if piv is None:continue
        a[r],a[piv]=a[piv],a[r];d=a[r][j];a[r]=[x/d for x in a[r]]
        for i in range(len(a)):
            if i!=r:
                d=a[i][j]
                a[i]=[x-d*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==len(a):break
    return r

def solve_dual(rows,rhs,zero):
    a=[[zero+x for x in row]+[v] for row,v in zip(rows,rhs)];pivots=[];r=0
    for j in range(len(rows[0])):
        piv=next((i for i in range(r,len(a)) if a[i][j]),None)
        if piv is None:continue
        a[r],a[piv]=a[piv],a[r];d=a[r][j];a[r]=[x/d for x in a[r]]
        for i in range(len(a)):
            if i!=r:
                d=a[i][j];a[i]=[x-d*y for x,y in zip(a[i],a[r])]
        pivots.append(j);r+=1
        if r==len(a):break
    assert all(not row[-1] for row in a[r:])
    out=[zero]*len(rows[0])
    for j,row in zip(pivots,a):out[j]=row[-1]
    return out,r

def mod_trim(p,prime):
    p=[x%prime for x in p]
    while len(p)>1 and not p[-1]:p.pop()
    return p

def mod_div(p,q,prime):
    p=mod_trim(p,prime);q=mod_trim(q,prime)
    while any(p) and len(p)>=len(q):
        n=len(p)-len(q);c=p[-1]*pow(q[-1],-1,prime)%prime
        for j,v in enumerate(q):p[j+n]=(p[j+n]-c*v)%prime
        p=mod_trim(p,prime)
    return p

def mod_gcd(p,q,prime):
    while any(q):p,q=q,mod_div(p,q,prime)
    return mod_trim([v*pow(p[-1],-1,prime) for v in p],prime)

def mod_mul(a,b,P,prime):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):c[i+j]=(c[i+j]+v*w)%prime
    return mod_div(c,P,prime)

def mod_power(a,n,P,prime):
    out=[1]
    while n:
        if n%2:out=mod_mul(out,a,P,prime)
        n//=2;a=mod_mul(a,a,P,prime)
    return out

def irreducibility(P,prime=53):
    assert P[-1]%prime
    x=[0,1];out=[]
    for k in(2,3,6):
        q=mod_power(x,prime**k,P,prime)
        q+= [0]*max(0,2-len(q));q[1]=(q[1]-1)%prime;q=mod_trim(q,prime)
        if k<6:
            g=mod_gcd(P,q,prime);assert len(g)==1;out.append(dict(power=k,gcd=g))
        else:assert q==[0];out.append(dict(power=k,remainder=q))
    return out

def category_vertices():
    vertices=[]
    for t,pops in enumerate(PER_MODE):
        for c,n in enumerate(pops):vertices.extend((t,c,i) for i in range(n))
    return vertices

def key(cats):
    aa=tuple(sorted(cats[:2]));s=cats[2];return aa,s

def orbit_key(layer,kind,ix):
    c=counts(layer,kind,ix)
    aa=tuple(i for i,n in enumerate(c[:4]) for _ in range(n));s=next(i for i in range(4) if c[4+i])
    return aa,s

def seed_tensor(q,increments=False):
    degrees=[]
    for t,pops in enumerate(PER_MODE):
        rows=[]
        for c,n in enumerate(pops):
            if increments:lower=10 if c<2 else 3;total=45
            else:lower=(2*q-10)//9 if c<2 else(q-5)//15;lower+=c%2;total=q+int(c>=2)
            rows.extend(((t,c,i),lower,total-lower) for i in range(n))
        degrees.append(rows)
    result=[]
    for layer in(1,2):
        special_high=(layer==1)
        totals=[sum(row[layer] for row in rows) for rows in degrees]
        assert len(set(totals))==1
        size=totals[0]
        special=[sum(row[layer] for row in rows if(row[0][1]>=2)==special_high) for rows in degrees]
        assert sum(special)==size
        slot_modes=[t for t,n in enumerate(special) for _ in range(n)]
        assignments=[]
        for t,rows in enumerate(degrees):
            special_labels=[v for v,low,high in rows if(v[1]>=2)==special_high for _ in range(low if layer==1 else high)]
            normal_labels=[v for v,low,high in rows if(v[1]>=2)!=special_high for _ in range(low if layer==1 else high)]
            sp=iter(special_labels);np=iter(normal_labels)
            assignments.append([next(sp) if mode==t else next(np) for mode in slot_modes])
        result.extend((layer,tuple(assignments[t][j] for t in range(3))) for j in range(size))
    observed=Counter((layer,v) for layer,edge in result for v in edge)
    for rows in degrees:
        for v,d1,d2 in rows:assert observed[1,v]==d1 and observed[2,v]==d2
    assert all(sum(v[1]>=2 for v in edge)==layer for layer,edge in result)
    return result

ENERGY_POLYNOMIAL=(73821674313221642562491608268800,-471818937572760788107900984344576,418574427939738130337171260945920,-147840623414847073728108325193408,24231561261935204053996864502853,-1774771675370671945918090770162,47397302270585949821003906173)
MUTATIONS={
    'frequency':dict(frequency_L=F(4,9)+F(1,900)),
    'orbit_mass':dict(mass_shift=F(1,1000)),
    'lift_normalization':dict(lift_factor=2),
    'single_charge':dict(charge_shift=F(1,900)),
    'cp_class':dict(seed_q=98),
    'energy_polynomial':dict(energy_polynomial_shift=1),
}

def check(output=None,overrides=None,quiet=False):
    start=time.monotonic();overrides=overrides or {}
    f=overrides.get('frequency_L',F(4,9));g=F(2,15)
    charges=list((-f,1-f,-g,1-g)*2)
    charges[1]+=overrides.get('charge_shift',F(0))
    orbit_rows=orbits()
    if 'mass_shift' in overrides:
        j,k,ix,(c,t,a)=orbit_rows[0];orbit_rows[0]=(j,k,ix,(c+overrides['mass_shift'],t,a))
    Q,M,b,D,nums,H,N,P,gcd=reconstruct()
    assert P==[4221657305331,-158980023885500,-9071355500975,14100771603000,183178800000,-331003800000,10530000000]
    seq=sturm(P);lo,hi=F(2651617505,10**11),F(2651617507,10**11)
    assert variations(seq,lo)-variations(seq,hi)==1 and value(P,lo)*value(P,hi)<0
    initial=(lo,hi)
    for _ in range(100):
        mid=(lo+hi)/2
        if value(P,lo)*value(P,mid)<0:hi=mid
        else:lo=mid
    assert bound(D,lo,hi)[0]>0
    rabin=irreducibility(P)
    field=Field(P);zero=field.elem(0);one=field.elem(1);theta=field.elem([0,1])
    amplitudes=[field.elem(q)/field.elem(D) for q in nums]
    x,z,u,w=amplitudes;assert z*u==x*w
    phys=[sum((a*q for a,q in zip(row,amplitudes)),zero) for row in Q]
    for t,pops in enumerate(PER_MODE):
        assert sum((n*phys[c if t<2 else 4+c] for c,n in enumerate(pops)),zero)==0
    assert sum((n*(c%4//2-F(5,8))*p for c,(n,p) in enumerate(zip(POP,phys))),zero)==0
    assert sum(n*d for n,d in zip(POP,charges))==0
    assert sum(n*d for c,(n,d) in enumerate(zip(POP,charges)) if c%4>=2)==0
    yd=tuple([F(-5,24)]*2+[F(1,8)]*2+[F(5,12)]*2+[F(-1,4)]*2)
    r0=sum((3*n*a*p for n,a,p in zip(POP,yd,phys)),zero)-F(-2,3);rt=zero
    rows=[]
    for layer,kind,ix,(c,t,tau) in orbit_rows:
        cnt=counts(layer,kind,ix);yp=sum(a*c for a,c in zip(yd,cnt));ps=sum((c*p for c,p in zip(cnt,phys)),zero)
        r0-=(c+t*theta)*yp*ps;rt-=tau*yp*ps
    tau=-r0/rt
    def positive(e):
        q=bound(e.p,lo,hi)
        assert q[0]>0,(e,q)
        return q
    for e in(x,z,u,w,x-z,x-u,x-w,F(1,2)-x,F(1,2)-z,F(1,2)-u,F(1,2)-w):positive(e)
    for layer,kind,ix,(c,t,a) in orbit_rows:
        mass=c+t*theta+a*tau;positive(mass);rows.append((layer,kind,ix,mass,counts(layer,kind,ix)))
    # Category margins and all category stationarity identities, including y.
    for layer in(1,2):
        for i,n in enumerate(POP):
            target=n*(F(2,9) if i%4<2 else F(1,15))
            if layer==2:target=n-target
            assert sum((mass*cnt[i] for j,k,ix,mass,cnt in rows if j==layer),zero)==target
    for i,n in enumerate(POP):
        actual=3*n*phys[i]-sum((mass*cnt[i]*sum((c*p for c,p in zip(cnt,phys)),zero) for j,k,ix,mass,cnt in rows),zero)
        assert actual==n*charges[i]
    # Full squared-cell costs, with an independently solved category dual.
    duals={};ranks={};slacks={};strict=0;zero_count=0
    for layer in(1,2):
        active=[row for row in rows if row[0]==layer]
        costs=[]
        for j,k,ix,mass,cnt in active:
            s=sum((c*p for c,p in zip(cnt,phys)),zero);costs.append(s*s)
        dual,rr=solve_dual([cnt for j,k,ix,mass,cnt in active],costs,zero);duals[layer]=dual;ranks[layer]=rr
        allcells=[('cube',ix) for ix in product((0,1),repeat=3)]+[('line',ix) for ix in product(range(3),range(2))]
        active_keys={orbit_key(j,k,ix) for j,k,ix,mass,cnt in active}
        for kind,ix in allcells:
            cnt=counts(layer,kind,ix);s=sum((c*p for c,p in zip(cnt,phys)),zero)
            slack=s*s-sum((c*p for c,p in zip(cnt,dual)),zero)
            k=orbit_key(layer,kind,ix);slacks[layer,k]=slack
            if k in active_keys:assert not slack;zero_count+=1
            else:positive(slack);strict+=1
    # Uniform lift to all 48 labeled vertices and all 2880 allowed triples.
    vertices=category_vertices();by_mode=[[v for v in vertices if v[0]==t] for t in range(3)]
    mass_by_key={(layer,orbit_key(layer,kind,ix)):mass for layer,kind,ix,mass,cnt in rows}
    normalizers={}
    for layer,k in mass_by_key:
        aa,s=k;p=PER_MODE[0]
        normalizers[layer,k]=p[aa[0]]*p[aa[1]]*PER_MODE[2][s]*(1 if aa[0]==aa[1] else 2)
    margins={(j,v):zero for j in(1,2) for v in vertices};stationarity={v:zero for v in vertices}
    parent={v:v for v in vertices};tree=[];positive_edges=allowed=0
    def find(v):
        while parent[v]!=v:v=parent[v]
        return v
    for edge in product(*by_mode):
        layer=sum(v[1]>=2 for v in edge)
        if layer not in(1,2):continue
        allowed+=1;cats=tuple(v[1] for v in edge);k=key(cats)
        assert (layer,k) in slacks
        dual=duals[layer]
        pp=[phys[c if t<2 else 4+c] for t,c,i in edge];s=sum(pp,zero)
        slack=s*s-sum((dual[c if t<2 else 4+c] for t,c,i in edge),zero)
        assert slack==slacks[layer,k]
        if(layer,k) not in mass_by_key:continue
        mass=mass_by_key[layer,k]/normalizers[layer,k]
        if (layer,k)==(1,orbit_key(1,'cube',(1,0,0))):mass/=overrides.get('lift_factor',1)
        positive_edges+=1
        for v,p in zip(edge,pp):margins[layer,v]+=mass;stationarity[v]+=mass*(3*p-s)
        for a,bb in zip(edge,edge[1:]):
            ra,rb=find(a),find(bb)
            if ra!=rb:parent[ra]=rb;tree.append((a,bb))
    assert allowed==2880 and len({find(v) for v in vertices})==1 and len(tree)==47
    for t,c,i in vertices:
        vtx=(t,c,i);low=F(2,9) if c<2 else F(1,15)
        assert margins[1,vtx]==low and margins[2,vtx]==1-low
        assert stationarity[vtx]==charges[c]
    # Energy has no hidden additive constant and generates the degree-six field.
    E=sum((n*d*p for n,d,p in zip(POP,charges,phys)),zero)
    assert E==sum((a*p for a,p in zip(b,amplitudes)),zero)==field.elem(N)/field.elem(D)
    quad=sum((mass*sum((c*p for c,p in zip(cnt,phys)),zero)*sum((c*p for c,p in zip(cnt,phys)),zero) for j,k,ix,mass,cnt in rows),zero)
    assert 3*sum((n*p*p for n,p in zip(POP,phys)),zero)-quad==E
    powers=[one]
    for _ in range(5):powers.append(powers[-1]*E)
    assert rank([e.p+[F(0)]*(6-len(e.p)) for e in powers])==6
    energy_polynomial=list(ENERGY_POLYNOMIAL)
    energy_polynomial[0]+=overrides.get('energy_polynomial_shift',0)
    ep=zero
    for c in reversed(energy_polynomial):ep=ep*E+c
    assert not ep
    p=F(5,8);beta=F(7,8);g=3*p*(1-p);V=9*p*(1-p)-beta*(1-beta);cIG=g/V
    assert cIG==F(45,128) and cIG*cIG/F(32)==F(2025,524288)
    # A constructive CP seed and a period increment; this is separate from B*.
    seed_q=overrides.get('seed_q',97)
    seed=seed_tensor(seed_q);increment=seed_tensor(0,True)
    assert len(seed)==16*seed_q+10 and len(increment)==16*45
    assert F(2*(2*seed_q-10),18)%1==F(4,9) and F(2*seed_q-10,30)%1==F(2,15)
    def encode(edges):return json.dumps(edges,separators=(',',':')).encode()
    elow,ehigh=bound(E.p,lo,hi);grid=10**18
    lower=F((elow*grid).numerator//(elow*grid).denominator,grid)
    upper=F(-((-ehigh*grid).numerator//(-ehigh*grid).denominator),grid)
    assert lower<=elow<=ehigh<=upper
    doc=dict(status='PASS_INDEPENDENT_LABELED_GLOBAL_REVIEW',scope='Exact candidate of fixed canonical profile; PB transfers the energy to the IG class. No finite-q optimal kernel or historical novelty claimed.',profile=[6,10,3,1,1],ig_parameters=[16,3,10],q_residue=7,q_period=45,
        theta_polynomial=P,theta_initial_interval=list(map(str,initial)),theta_refined_interval=[str(lo),str(hi)],sturm_root_count=1,irreducibility_prime=53,rabin_checks=rabin,
        projected_tau_annihilation=True,physical_mode_centering_identities=3,physical_type_orthogonality=True,positive_orbit_masses=len(rows),category_margin_identities=16,category_stationarity_identities=8,
        full_squared_cost_dual_ranks=ranks,zero_orbit_slacks=zero_count,strict_orbit_slacks=strict,labeled_vertices=48,allowed_labeled_triples=allowed,positive_labeled_triples=positive_edges,
        labeled_margin_identities=96,labeled_stationarity_identities=48,connected_support=True,spanning_tree=tree,
        psd_reason='L_B = sum_e B_e [3 diag(1_e) - 1_e 1_e^T]; each term is the nonnegative sum of three pairwise squared differences. Connected positive support gives only constant kernel, hence positivity on U.',
        physical_potential_field=[list(map(str,e.p)) for e in phys],tau_field=list(map(str,tau.p)),energy_field=list(map(str,E.p)),energy_field_degree=6,energy_minimal_polynomial=energy_polynomial,energy_interval=[str(lower),str(upper)],c_ig=str(cIG),C_over_E=str(F(2025,524288)),
        cp_seed_q=seed_q,cp_seed_cell_multiplicity=Counter(layer for layer,edge in seed),cp_seed_sha256=sha256(encode(seed)).hexdigest(),cp_period_increment=45,cp_increment_cell_multiplicity=Counter(layer for layer,edge in increment),cp_increment_sha256=sha256(encode(increment)).hexdigest(),elapsed_seconds=time.monotonic()-start)
    if output is not None:output.write_text(json.dumps(doc,indent=2)+'\n')
    if not quiet:print(json.dumps({k:v for k,v in doc.items() if k not in('spanning_tree','physical_potential_field','energy_field','tau_field','theta_refined_interval','energy_interval')},indent=2))
    return doc

if __name__=='__main__':
    signal.alarm(540)
    parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    parser.add_argument('--mutation',choices=sorted(MUTATIONS))
    args=parser.parse_args()
    if args.mutation:
        check(args.output,MUTATIONS[args.mutation])
    else:
        start=time.monotonic();doc=check(quiet=True);rejected=[]
        for name,override in MUTATIONS.items():
            try:check(overrides=override,quiet=True)
            except AssertionError:rejected.append(name)
            else:raise AssertionError('Mutation accepted: '+name)
        doc['rejected_mutations']=rejected;doc['elapsed_seconds']=time.monotonic()-start
        args.output.write_text(json.dumps(doc,indent=2)+'\n')
        print(json.dumps({k:v for k,v in doc.items() if k not in('spanning_tree','physical_potential_field','energy_field','tau_field','theta_refined_interval','energy_interval','energy_minimal_polynomial')},indent=2))
