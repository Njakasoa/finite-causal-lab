"""Necessary nonnegative hard theta numerator, without solving the matrix."""
from experiments.round62_pure_cube.universal_polynomial import Poly,variable
from .model import moments,normalized_data,cell_sum


def numerator(sign=-1):
    alpha,rho,p,q,a,_=[variable(i) for i in range(6)];als=alpha-sign*p;rhs=rho+sign*q;size=p+q
    V,hard,soft=normalized_data(196,sign);x,y,z,u,w=V
    U=q*alpha*x+p*y+p*rho*z-q*als*u-p*rhs*w
    W=-2*alpha*x+2*y+2*rho*z-als*u+rhs*w
    row=54*size*q*alpha*x-18*U*q*alpha+4*size*size*W*alpha
    for layer,cells in ((1,hard),(2,soft)):
        factor=-3*size*(2*q-p if layer==1 else 2*p-q)
        for kind,ix,mass,_ in cells:
            coefficient=(ix[0] if layer==1 else ix[1]) if kind=='cube' else (ix[0] if layer==1 else 0)
            row+=factor*mass*cell_sum(layer,kind,ix,V)*coefficient
    charge=6*q*alpha*(1-alpha)+2*sign*p*q*alpha
    m=moments(196,sign)
    return m['A']*charge-m['B']*row
