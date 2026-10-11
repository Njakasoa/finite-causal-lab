"""p01 critical equation and eight signed quadratic hard-mass constraints."""
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'experiments/round46'))
from reverse_projection import reverse,full_model,plus,times,scaled
from polynomial_exact import variable,constant

def source(s,triangle):
 m=full_model(s,triangle,'A<B','p01');r=reverse(m);al,rho,p,q,nu=[variable(i) for i in range(5)]
 v0=plus(scaled(al,6),scaled(rho,3),scaled(p,-2*s),scaled(q,s),constant(-3));als=plus(al,scaled(p,-s));rs=plus(rho,scaled(q,s));one=constant(1)
 den=times(m['hardfactor'],r['NX']);theta=r['R'][1];eta=scaled(plus(theta,r['R'][4]),-1)
 masses={'cube100':plus(times(plus(constant(2),scaled(rho,-2),scaled(als,-2)),den),theta),'cube010':plus(times(scaled(rho,2),den),scaled(theta,-1)),'cube001':plus(times(scaled(als,2),den),scaled(theta,-1)),'cube011':theta,'line10':plus(times(plus(one,scaled(rs,-1)),den),scaled(eta,-1)),'line20':eta,'line01':plus(times(plus(rs,scaled(v0,-1)),den),theta,eta),'line11':plus(times(v0,den),scaled(theta,-1),scaled(eta,-1))}
 critical=scaled(plus(times(r['NZ'],r['R'][1]),scaled(times(r['NX'],r['R'][3]),-1)),2)
 return dict(model=m,**r,critical=critical,mass_numerators=masses,correctors={name:scaled(times(r['NX'],poly),-1) for name,poly in masses.items()})
