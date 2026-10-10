"""Independent exact checker for CP certificates. Imports no constructor or optimizer."""
from collections import Counter
from fractions import Fraction
from math import comb,gcd,lcm
from pathlib import Path
import hashlib,json,signal,sys,time


def coeff(m,T,r):
    assert type(m) is type(T) is type(r) is int and m>=2 and T>=2 and 0<r<m
    l=m-r;k=(T*r)//m;h=T*r-k*m
    uL=Fraction((T-k)*(m-h),T*l);uH=Fraction(k*(m-h),T*r)
    vL=Fraction((T-k)*r*(k+1-T),T*l);vH=Fraction(k*r*(k+1-T),T*r)
    assert 0<=uL<=1 and 0<=uH<=1
    assert 1-uL==Fraction((T-k-1)*h,T*l) and 1-uH==Fraction((k+1)*h,T*r)
    return l,k,h,[uL]*l+[uH]*r,[vL]*l+[vH]*r,lcm(uL.denominator,uH.denominator)


def read_delta(record):
    m,T,r=record['m'],record['T'],record['r'];d=[[Fraction(v) for v in row] for row in record['delta']]
    assert len(d)==T and all(len(row)==m for row in d)
    return d


def reasons(m,T,r,delta,q=None,residue=None):
    l,k,h,u,v,P=coeff(m,T,r);result=[]
    if any(sum(row)!=0 for row in delta):result.append('mode_centering')
    if sum(row[i] for row in delta for i in range(l,m))!=0:result.append('high_centering')
    s=q if q is not None else residue
    values=[[u[i]*s+v[i]+row[i] for i in range(m)] for row in delta]
    if any(x.denominator!=1 for row in values for x in row):result.append('integrality')
    if q is not None:
        a=(m-h)*q+r*(k+1-T);b=h*q+r*(T-k)
        if q<0 or a<0 or b<0:result.append('layer_mass')
        if any(x<0 for row in values for x in row):result.append('lower_degree')
        if any(x>q+(i>=l) for row in values for i,x in enumerate(row)):result.append('upper_degree')
    else:
        if any(u[i]==0 and v[i]+row[i]<0 for row in delta for i in range(m)):result.append('zero_slope_lower')
        if any(u[i]==1 and v[i]+row[i]>(i>=l) for row in delta for i in range(m)):result.append('unit_slope_upper')
    return result


def recount(cells,m,T,r):
    l=m-r;margin=[[0]*m for _ in range(T)];degrees={};mass=Counter();seen=set();total=0
    for cell,weight in cells:
        assert type(weight) is int and weight>0
        assert len(cell)==T and all(type(i) is int and 0<=i<m for i in cell)
        key=tuple(cell);assert key not in seen;seen.add(key)
        j=sum(i>=l for i in cell);mass[j]+=weight;total+=weight
        if j not in degrees:degrees[j]=[[0]*m for _ in range(T)]
        for t,i in enumerate(cell):margin[t][i]+=weight;degrees[j][t][i]+=weight
    return margin,degrees,mass,total


def verify_layer(record):
    m,T,r,j,A=(record[k] for k in ('m','T','r','layer','mass'));l,_,_,_,_,_=coeff(m,T,r)
    assert type(j) is type(A) is int and 0<=j<=T and A>=0
    g=record['degrees'];assert len(g)==T and all(len(row)==m for row in g)
    assert all(type(x) is int and x>=0 for row in g for x in row)
    assert all(sum(row)==A for row in g)
    assert sum(row[i] for row in g for i in range(l,m))==j*A
    margin,degrees,masses,total=recount(record['cells'],m,T,r)
    assert total==A and all(layer==j for layer in masses)
    assert margin==g
    return len(record['cells'])


def verify_profile(record):
    m,T,r=(record[k] for k in ('m','T','r'));delta=read_delta(record)
    l,k,h,u,v,P=coeff(m,T,r);s=record['residue']
    assert record['period']==P and type(s) is int and 0<=s<P
    assert not reasons(m,T,r,delta,residue=s)
    bounds=[Fraction(2*m*T)]
    for row in delta:
        for i in range(m):
            if u[i]>0:bounds.append((-v[i]-row[i])/u[i])
            if u[i]<1:bounds.append((v[i]+row[i]-(i>=l))/(1-u[i]))
    largest=max(bounds);Q=-((-largest.numerator)//largest.denominator)
    assert record['threshold']==Q
    count=0;qs=[];largest_mass=0
    for realization in record['realizations']:
        q=realization['q'];assert type(q) is int and q>=0 and q%P==s
        assert not reasons(m,T,r,delta,q=q)
        a=(m-h)*q+r*(k+1-T);b=h*q+r*(T-k)
        assert realization['layer_masses']==[a,b]
        wanted_low=[[int(u[i]*q+v[i]+row[i]) for i in range(m)] for row in delta]
        wanted_upper=[[q+(i>=l)-row[i] for i in range(m)] for row in wanted_low]
        assert wanted_low==realization['lower_degrees'] and wanted_upper==realization['upper_degrees']
        margin,degrees,masses,total=recount(realization['cells'],m,T,r)
        assert total==m*q+r
        assert all(layer in (k,k+1) for layer in masses)
        assert masses[k]==a and masses[k+1]==b
        assert margin==[[q+(i>=l) for i in range(m)] for _ in range(T)]
        assert degrees.get(k,[[0]*m for _ in range(T)])==wanted_low
        assert degrees.get(k+1,[[0]*m for _ in range(T)])==wanted_upper
        # Reconstruct the centered profile from the actual cells, not target fields.
        assert [[Fraction(wanted_low[t][i])-u[i]*q-v[i] for i in range(m)] for t in range(T)]==delta
        count+=len(realization['cells']);qs.append(q);largest_mass=max(largest_mass,total)
    assert len(qs)>=2 and all(y-x==P for x,y in zip(qs,qs[1:]))
    return count,max(qs),largest_mass


def verify_object(data):
    assert data['kind']=='central_profile_feasibility_v1'
    cells=0;max_q=0;max_mass=0
    for layer in data['generic_layers']:cells+=verify_layer(layer)
    for record in data['profiles']:
        n,q,a=verify_profile(record);cells+=n;max_q=max(max_q,q);max_mass=max(max_mass,a)
    for record in data['rejections']:
        m,T,r,q=(record[k] for k in ('m','T','r','q'));delta=read_delta(record)
        finite=reasons(m,T,r,delta,q=q);eventual=reasons(m,T,r,delta,residue=record['residue'])
        assert finite and finite==record['finite_reasons'] and eventual==record['eventual_reasons']
    strict=0
    for record in data['period_examples']:
        m,T,r=record['m'],record['T'],record['r'];l,k,h,u,v,P=coeff(m,T,r)
        Mk=comb(T,k)*r**k*l**(T-k);Mkp=comb(T,k+1)*r**(k+1)*l**(T-k-1)
        P0=lcm(Mk//gcd(Mk,m-h),Mkp//gcd(Mkp,h))
        assert P==record['P_deg'] and P0==record['P0'] and P0%P==0
        assert Fraction(record['uL'])==u[0] and Fraction(record['uH'])==u[-1]
        assert record['strict']==(P<P0)
        assert all((P*x).denominator==1 for x in u)
        assert all((P0*x).denominator==1 for x in u)
        strict+=P<P0
    return dict(profiles=len(data['profiles']),realizations=sum(len(x['realizations']) for x in data['profiles']),
                generic_layers=len(data['generic_layers']),rejections=len(data['rejections']),
                period_examples=len(data['period_examples']),strict_period_reductions=strict,
                total_cells=cells,max_q=max_q,max_mass=max_mass)


def main():
    started=time.monotonic();path=Path(sys.argv[1]);raw=path.read_bytes();result=verify_object(json.loads(raw))
    print(json.dumps(dict(verified=True,sha256=hashlib.sha256(raw).hexdigest(),seconds=time.monotonic()-started,**result),sort_keys=True))

if __name__=='__main__':
    signal.signal(signal.SIGALRM,lambda *_: (_ for _ in ()).throw(TimeoutError('590seconds')));signal.alarm(590);main()
