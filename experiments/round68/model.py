"""Full stationarity reconstructed from scalar energy for remaining pure lines."""
from fractions import Fraction as F
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from experiments.round66_line.model import normalized_data,moments

CONTEXTS={54:((0,1,-1),),55:((0,1,-1),),
          114:((0,1,-1),(0,1,1),(1,0,-1),(1,0,1),(1,1,-1)),
          115:((0,1,-1),(0,1,1),(1,0,-1),(1,0,1))}

def dot(left,right):return sum((x*y for x,y in zip(left,right)),Poly(0))

def raw_row(layer,kind,cell):
 if kind=='cube':
  i,j,k=cell
  return(i,1,j,k,0)if layer==1 else(j,1,i,0,k)
 n,L=cell
 return(n,0,0,0,L)if layer==1 else(0,2,n,L,0)

def reconstruct(index,sign,eh,lh,order):
 assert index in CONTEXTS and(eh,lh,order)in CONTEXTS[index]and sign in(-1,1)
 alpha,rho,p,q,a,t=map(variable,range(6));als=alpha-sign*p;rhs=rho+sign*q;S=p+q
 V,hard,soft=normalized_data(index,sign,eh,lh,order);x,y,z,u,w=V
 anchor=next(m for kind,ix,m,d in soft if kind=='line'and ix==(2,0))
 soft=[(kind,ix,m-anchor*d,d)for kind,ix,m,d in soft]
 assert not next(m for kind,ix,m,d in hard if kind=='cube'and ix==(0,1,1)).terms
 assert not next(m for kind,ix,m,d in soft if kind=='line'and ix==(2,0)).terms
 assert next(d for kind,ix,m,d in hard if kind=='cube'and ix==(0,1,1))==1
 assert next(d for kind,ix,m,d in soft if kind=='line'and ix==(2,0))==1
 U=q*alpha*x+p*y+p*rho*z-q*als*u-p*rhs*w
 W=-2*alpha*x+2*y+2*rho*z-als*u+rhs*w
 r=[54*S*q*alpha*x,54*S*p*(y+rho*z),54*S*p*rho*(y+z),27*S*q*als*u,27*S*p*rhs*w]
 r=[value-18*U*du-2*S*S*W*dw for value,du,dw in zip(r,(q*alpha,p,p*rho,-q*als,-p*rhs),(-2*alpha,2,2*rho,-als,rhs))]
 changes=[]
 for layer,cells,slope in((1,hard,2*q-p),(2,soft,2*p-q)):
  change=[Poly(0)for _ in range(5)]
  for kind,ix,m,d in cells:
   row=raw_row(layer,kind,ix);value=dot(row,V)
   for i in range(5):
    r[i]-=3*S*slope*m*value*row[i];change[i]-=3*S*slope*d*value*row[i]
  changes.append(change)
 H,J=3*S*(2*q-p),3*S*(2*p-q)
 for left,right in zip(changes[0],(H*(eh+a*a),-H,-H*a,-H*a,lh*H)):
  assert not(left-right).terms
 for left,right in zip(changes[1],(Poly(0),Poly(0),-J*a,J*a,Poly(0))):
  assert not(left-right).terms
 frozen=moments(index,sign,eh,lh,order);charge=frozen['charge'];A=dot(V,r);B=dot(V,charge)
 assert not(A-frozen['A']).terms and not(B-frozen['B']).terms
 Ct=charge[4]+lh*charge[1];Rt=r[4]+lh*r[1]
 if lh:assert not(Ct-p*(1-rho-sign*q)*(3*rho+sign*q)).terms
 Nh=Ct*r[1]-charge[1]*Rt;Ns=Rt*(charge[3]-charge[2])-Ct*(r[3]-r[2])
 Va=(Poly(0),-2*a,Poly(1),Poly(1),Poly(0))
 angular=Rt*dot(Va,charge)-Ct*dot(Va,r);radial=Rt*B-Ct*A
 assert not(frozen['Gt']+2*radial).terms
 assert not(Ct*frozen['Ga']-B.derivative(4)*frozen['Gt']-2*B*angular).terms
 masses=[]
 for layer,cells in((1,hard),(2,soft)):
  denominator=H*Ct if layer==1 else 2*a*J*Ct
  numerator=Nh if layer==1 else Ns
  for kind,ix,base,d in cells:
   masses.append({'layer':layer,'kind':kind,'cell':ix,'base':base,'coefficient':d,
                  'denominator':denominator,'reduced_numerator':denominator*base+d*numerator})
 return dict(index=index,sign=sign,eh=eh,lh=lh,order=order,V=V,r=r,charge=charge,
             A=A,B=B,Ga=frozen['Ga'],Gt=frozen['Gt'],angular=angular,radial=radial,
             N_h=Nh,N_s=Ns,C_t=Ct,R_t=Rt,H=H,J=J,mass_numerators=masses,
             scale_bounds={'X':Rt-6*S*Ct,'w':Rt-6*S*t*Ct},
             co_upper=2*a*(p+q)+2*q-p-3*q*t)
