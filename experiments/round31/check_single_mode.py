"""Direct rational B0 matrix controls for SA; no repository imports."""
from fractions import Fraction as F
from math import comb,lcm
from pathlib import Path
import json,signal


def solve(A,b):
    rows=[list(map(F,row))+[F(v)]for row,v in zip(A,b)];p=0;piv=[];n=len(A[0])
    for j in range(n):
        i=next((i for i in range(p,len(rows))if rows[i][j]),None)
        if i is None:continue
        rows[p],rows[i]=rows[i],rows[p];a=rows[p][j];rows[p]=[v/a for v in rows[p]]
        for i in range(len(rows)):
            if i!=p:
                a=rows[i][j];rows[i]=[v-a*w for v,w in zip(rows[i],rows[p])]
        piv.append(j);p+=1
    assert all(any(row[:n])or not row[-1]for row in rows)
    assert len(piv)==n
    x=[F(0)]*n
    for i,j in enumerate(piv):x[j]=rows[i][-1]
    assert all(sum(v*w for v,w in zip(row,x))==rhs for row,rhs in zip(A,b))
    return x


def control(m,T,r,q):
    l=m-r;k,h=divmod(T*r,m);a=(m-h)*q+r*(k+1-T)
    fL=F((T-k)*a,T*l)%1;fH=F(k*a,T*r)%1
    assert fL==F(1,T*l) and fH==1-F(1,T*r)
    assert 0<h<m and 1<=k<=T-2
    sizes=[(T-1)*l,(T-1)*r,l-1,1,1,r-1]
    delta=[-fL,1-fH,-fL,1-fL,-fH,1-fH]
    s_pops=sizes[2:];orbits=[]
    for j,mass in ((k,m-h),(k+1,h)):
        for cat,n in enumerate(s_pops):
            high=int(cat>=2);ah=j-high;al=T-1-ah
            c=[al,ah]+[int(i==cat)for i in range(4)]
            cardinality=comb(T-1,ah)*l**al*r**ah*n
            beta=F(mass*cardinality,comb(T,j)*l**(T-j)*r**j)
            expected=F(n*mass*(j if high else T-j),T*(r if high else l))
            assert beta==expected>0
            orbits.append((j,c,beta))
    assert all(sum(beta*c[i]for _,c,beta in orbits)==sizes[i]for i in range(6))
    M=[[F(T*sizes[i]if i==j else 0)-sum(beta*c[i]*c[j]for _,c,beta in orbits)for j in range(6)]for i in range(6)]
    gauges=[[l,r,0,0,0,0],[0,0,*s_pops]]
    rhs=[n*d for n,d in zip(sizes,delta)]
    p=solve(M+gauges,rhs+[0,0])
    energy=sum(v*x for v,x in zip(rhs,p))
    D=T*T*(T-2)*l*r+h*(m-h)
    claimed=F(2-F(m,l*r),T-1)+F((T-1)**2*m,D)
    assert energy==claimed
    sigma=F(l*r,m*m);beta=F(h,m)
    cIG=T*sigma/(T*T*sigma-beta*(1-beta))
    coefficient=cIG*cIG*energy/(2*m)
    means=[(T-j)*fL+j*fH for j in (k,k+1)]
    assert all(k<mu<k+1 for mu in means)
    forced=[]
    for layer,cat,mark in ((k,2,k-1),(k+1,1,k+2)):
        row=next((c,b)for j,c,b in orbits if j==layer and c[cat+2])
        c,b=row;assert c[1]+c[3]+c[5]==mark
        forced.append(str(b))
    period=lcm(F((T-k)*(m-h),T*l).denominator,F(k*(m-h),T*r).denominator)
    return dict(parameters=[m,T,r,q],period=period,energy=str(energy),coefficient=str(coefficient),potential=list(map(str,p)),orbits=len(orbits),means=list(map(str,means)),forced_masses=forced)

if __name__=='__main__':
    signal.alarm(470)
    print(json.dumps(dict(status='PASS',cases=[control(8,3,5,19),control(8,5,3,53),control(16,3,9,88)]),indent=2))
