"""Finite rational controls of Claude35 EE/EY and covariance residuals.
Not a proof of their universal validity, and no optimality assertion.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
import json,signal


def control(l,r,a,b,s,shift,coordinates):
    l,r,a,b,s=map(F,(l,r,a,b,s));m=l+r;c=2*l-r;h=2*r-l
    al=a/l;rh=b/r;als=(a-s)/l;rhs=(b+s)/r
    f=(3*a-s)/(3*l);g=(3*b+s)/(3*r)
    x,y,z,u,w=map(F,coordinates)
    Y=y-al*x+rh*z+als*u-rhs*w;P=r*l*Y/(3*m)
    av=(-(P+a*x)/l,(P-b*z)/r)
    sv=((2*P-(a-s)*u)/l,(-2*P-(b+s)*w)/r)
    p=[av[0],av[0]+x,av[1],av[1]+z,sv[0],sv[0]+u,sv[1],sv[1]+w]
    pop=[2*(l-a),2*a,2*(r-b),2*b,l-a+s,a-s,r-b-s,b+s]
    delta=[-f,1-f,-g,1-g,-f,1-f,-g,1-g]
    assert sum(pop[i]*p[i]for i in range(4))==0
    assert sum(pop[i]*p[i]for i in range(4,8))==0
    assert sum(pop[i]*p[i]for i in (2,3,6,7))==0
    tau=2*al+shift;taup=2*rh-shift
    nu=4*al-tau;nup=4*rh-taup
    assert all(0<t<2 for t in (tau,taup,nu,nup))
    orbits=[];pairs=[{} for _ in range(2)]
    for layer in (0,1):
        scale=(c if layer==0 else h)/3
        probs=(tau/2,rh,als)if layer==0 else(al,taup/2,rhs)
        mass={bits:2*product_mass(probs,bits) for bits in product(range(2),repeat=3)}
        # Margin-preserving rectangle moves make all pair covariances nonzero.
        for first,second in ((0,1),(0,2),(1,2)):
            eps=min(mass.values())/7
            for i,j in product(range(2),repeat=2):
                bits=[0,0,0];bits[first]=i;bits[second]=j
                mass[tuple(bits)]+=eps*(1 if i==j else -1)
        for (I,J,K),v in mass.items():
            counts=[0]*8;counts[I]+=1;counts[2+J]+=1;counts[(4 if layer==0 else 6)+K]+=1
            orbits.append((scale*v,counts))
        pair=pairs[layer]
        pair['ij']=sum(v*I*J for(I,J,K),v in mass.items())
        pair['ik']=sum(v*I*K for(I,J,K),v in mass.items())
        pair['jk']=sum(v*J*K for(I,J,K),v in mass.items())
        line={}
        prob=(nu if layer==0 else nup)/2;mark=rhs if layer==0 else als
        for n,L in product(range(3),range(2)):
            v=comb(2,n)*prob**n*(1-prob)**(2-n)*(mark if L else 1-mark)
            line[n,L]=v
        eps=min(line.values())/7
        for n,L in product(range(2),repeat=2):line[n,L]+=eps*(1 if n==L else -1)
        for (n,L),v in line.items():
            counts=[0]*8;offset=0 if layer==0 else 2
            counts[offset]+=2-n;counts[offset+1]+=n;counts[(6 if layer==0 else 4)+L]+=1
            orbits.append((scale*v,counts))
        pair['two']=sum(v for(n,L),v in line.items()if n==2)
        pair['cross']=sum(n*L*v for(n,L),v in line.items())
    assert all(v>0 for v,counts in orbits)
    assert [sum(v*counts[i]for v,counts in orbits)for i in range(8)]==pop
    # Full grouped Laplacian residual, before imposing any stationarity.
    residual=[3*pop[i]*p[i]-sum(v*counts[i]*sum(counts[j]*p[j]for j in range(8))for v,counts in orbits)-pop[i]*delta[i]for i in range(8)]
    energy=sum(pop[i]*delta[i]*p[i]for i in range(8))
    ee=2*l*al*(1-al)*x+2*r*rh*(1-rh)*z+l*als*(1-als)*u+r*rhs*(1-rhs)*w-2*s*Y/3
    assert energy==ee
    omega=9*r*l-m*m
    ey=omega*Y-3*m*(c*x*(tau-2*al)-h*z*(taup-2*rh))/2+3*m*s
    assert ey==F(9,2)*sum(residual[i]*(-r if i<2 else l)for i in range(4))
    d,e=pairs
    pi_x=c/3*((tau-2*al)*y+z*(d['ij']-2*al*rh)+u*(d['ik']-2*al*als)+x*(2*d['two']-al*nu)+w*(d['cross']-2*al*rhs))+h/3*(z*(e['ij']-al*taup)+w*(e['ik']-2*al*rhs))
    pi_z=c/3*(x*(d['ij']-rh*tau)+u*(d['jk']-2*rh*als))+h/3*(-(taup-2*rh)*y+x*(e['ij']-2*rh*al)+w*(e['jk']-2*rh*rhs)+z*(2*e['two']-rh*nup)+u*(e['cross']-2*rh*als))
    pi_u=c/3*(x*(d['ik']-als*tau)+z*(d['jk']-2*rh*als))+h/3*z*(e['cross']-als*nup)
    pi_w=c/3*x*(d['cross']-rhs*nu)+h/3*(x*(e['ik']-2*al*rhs)+z*(e['jk']-rhs*taup))
    for offset,frac,var,gap,pi in [(0,al,2*l*al*(1-al),x,pi_x),(2,rh,2*r*rh*(1-rh),z,pi_z),(4,als,l*als*(1-als),u,pi_u),(6,rhs,r*rhs*(1-rhs),w,pi_w)]:
        direct=-frac*residual[offset]+(1-frac)*residual[offset+1]
        assert direct==var*(2*gap-1)-pi
    return 6


def product_mass(probs,bits):
    out=F(1)
    for p,b in zip(probs,bits):out*=p if b else 1-p
    return out


def run():
    checks=0;cases=0
    for l,r,a,b in [(5,4,2,2),(7,5,3,3)]:
        for s in (-1,1):
            for shift in (F(-1,10),F(1,10)):
                for i in range(6):
                    coordinates=[int(i==j)for j in range(5)]
                    checks+=control(l,r,a,b,s,shift,coordinates);cases+=1
    l,r=F(5),F(3);m=l+r;c=2*l-r;h=2*r-l
    alpha,rho,alpha_s,rho_s=1/l,1/r,2/l,F(0)
    omega=9*r*l-m*m;tau_v=max(0,2-2*rho-2*alpha_s)
    bx=-1/l-rho+3*m*c*(tau_v-2*alpha)/(2*omega)-3*m*h*rho/omega
    lower=3*m/omega+min(0,bx)/2
    assert [omega,tau_v,bx,lower]==[F(71),F(8,15),F(-104,213),F(20,213)]
    assert lower>0 and rho_s==0
    return dict(status='PASS',rational_controls=cases,residual_identities=checks,
        outer_example_arithmetic=dict(omega=str(omega),tau_v=str(tau_v),bx=str(bx),y_lower=str(lower)),
        scope='finite controls of formulas; no IG optimality certificate',float_solver=False)

if __name__=='__main__':
    signal.alarm(470)
    print(json.dumps(run(),indent=2,sort_keys=True))
