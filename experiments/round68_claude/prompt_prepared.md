# Autonomous analytical problem: remaining four pure-line cards

IMPORTANT OUTPUT RULE: There are NO tools available. Return only a final
mathematical report in French, with proofs or clearly identified gaps.
Do NOT write tool invocations, XML invoke tags, shell commands, code,
fake execution transcripts, sleeps, or statements that you ran a search.
Our previous consultation returned only simulated Bash calls and no usable
mathematical conclusion. Please reason on the supplied formulas directly.
You have at most one hour; keep the final report below 5000 words.

## Research target and scope

We seek a uniform structural mechanism, not another bounded grid search.
Determine whether the local necessary stationary systems below force
H0: y=0 or H1: y=x-u-z+w. In the prescribed coordinates this means:
hard01: t=a^2; hard10: t=2a-a^2; hard11: neither plane is possible.
Either prove an implication using every needed hypothesis, give an exact
adversarial local stationary solution, or supply a concrete new inequality
that reduces the unresolved cases. A local solution is not automatically
an exposed global optimum. Do not claim novelty or a major breakthrough.

The lab contract is IG/CP/PB, T=3, one common encoder/transducer for all
preparations and adaptive policies, action before observation, m persistent
states, external clock, preparation label only at initialization, no free
persistent seed. Fix m,T,r and the CP class before the size limit. These
are limiting couplings, not claims of finite-size optimality. All masses
may vanish and energy matrices may be singular.

## Physical parameters

l,r are positive integers; c=2l-r>0,h=2r-l>0; s=+1 or-1.
a0,b0 are integers and all eight populations are strictly positive:
(l-a0,a0,r-b0,b0,l-a0+s,a0-s,r-b0-s,b0+s).
p=1/l,q=1/r,alpha=a0/l,rho=b0/r,alphaS=alpha-s*p,rhoS=rho+s*q,S=p+q.
Necessary CP congruences for an integer quotient Q are
2cQ=2r+3a0-s (mod3l), cQ=r+3b0+s (mod3r).
A continuous relaxation must be explicitly distinguished from a CP class.

0<p,q,2p-q,2q-p; for s+, 2p<=alpha<=1-p, q<=rho<=1-2q;
for s-, p<=alpha<=1-2p, 2q<=rho<=1-q. In particular q<=1/3.

## Potentials, contexts and weak exposure

V=(1,eh+lh*t-a^2,a,a,t), (x,y,z,u,w)=X*V,
X>0,1/2<=a<1,t>0. Thus u=z=aX. Set d=a(1-a)>0 and
eta=eh+lh*t+d. All SEVEN soft columns of the stated card are tight,
including the four soft lines01,10,11,20, even at zero mass.
The remaining hard contexts (eh,lh,order(t-1)) are:
54/55: (0,1,-1), t<=1-d<1.
114: (0,1,-1),(0,1,+1), both t>=1-d;
     (1,0,-1),(1,0,+1), both t<=1+d;
     (1,1,0), with no additional t bound from weak exposure.
115: (0,1,-1),(0,1,+1), both t>=1-d;
     (1,0,-1),(1,0,+1), both d<=t<=1+d.
The order constraint is strict; t=1 in hard01/10 activates another hard
pair and is outside the exactly-one-pair contract. For hard11 t=1 is allowed.
54/55 have t<=eta<=1;114 eta>=max(1,t);115 max(1,t)<=eta<=1+t.

Conditional bounds: X<=1/2,tX<=1/2, and
X*[2a(2-f)+f]>=1, f=2(2q-p)/(3q) in(0,1).
Hence t<=[2a(p+q)+2q-p]/(3q)<=2a. Let beta1=(2q-p)/(3p),
beta2=2(2p-q)/(3p), beta1+beta2=1.
For54/55, X*[2t+1-beta2*a]>=1, hence t>=1/2+beta2*a/2.
For114/115 with t<1 or hard11, X*(2t+1)>=1, hence t>=1/2.
For114/115 hard01/10 with t>1, X*(2t+1+beta1)>=1.

## All fourteen masses

Two independent free masses are theta=hard cube011 and phi=soft line20.
Hard cube(i,j,k) has raw linear form y+i*x+j*z+k*u;
hard line(n,L) has raw linear form n*x+L*w.
Soft cube(i,j,k) has raw linear form y+i*z+j*x+k*w;
soft line(n,L) has raw linear form 2*y+n*z+L*u.

Let P=rhoS if lh=1, otherwise P=1-rhoS.
Let nu=4alpha-2+2rho+2alphaS and up=nu-other*(1-P)-eh*P.
other=1 for hard01/10,t<1; other=2 for hard01,t>1 or hard11;
other=0 for hard10,t>1.
The hard masses are:
cube100:2-2rho-2alphaS+theta; cube010:2rho-theta;
cube001:2alphaS-theta; cube011:theta;
line(eh,lh):P-up+theta; line(eh+1,lh):up-theta;
line(other,1-lh):1-P.
The soft tables below give base+direction*phi. All14masses must be>=0.
Each table solves its six marginals exactly; there are no other free masses.

### Soft card 54, s=-1
cube(0, 1, 0): (2*alpha) + (0)*phi
cube(1, 0, 0): (2 + 2*q + -2*rho + -2*alpha) + (0)*phi
cube(1, 0, 1): (-2*q + 2*rho) + (0)*phi
line(0, 1): (3 + -4*rho + -2*alpha) + (1)*phi
line(1, 0): (1 + -1*p + -1*alpha) + (-1)*phi
line(1, 1): (-3 + 1*p + 4*rho + 3*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 54, s=+1
cube(0, 1, 0): (2*alpha) + (0)*phi
cube(1, 0, 0): (2 + -2*q + -2*rho + -2*alpha) + (0)*phi
cube(1, 0, 1): (2*q + 2*rho) + (0)*phi
line(0, 1): (3 + -4*rho + -2*alpha) + (1)*phi
line(1, 0): (1 + 1*p + -1*alpha) + (-1)*phi
line(1, 1): (-3 + -1*p + 4*rho + 3*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 55, s=-1
cube(0, 1, 0): (2 + 2*q + -2*rho) + (0)*phi
cube(0, 1, 1): (-2 + -2*q + 2*rho + 2*alpha) + (0)*phi
cube(1, 0, 1): (2 + -2*alpha) + (0)*phi
line(0, 1): (3 + -4*rho + -2*alpha) + (1)*phi
line(1, 0): (1 + -1*p + -1*alpha) + (-1)*phi
line(1, 1): (-3 + 1*p + 4*rho + 3*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 55, s=+1
cube(0, 1, 0): (2 + -2*q + -2*rho) + (0)*phi
cube(0, 1, 1): (-2 + 2*q + 2*rho + 2*alpha) + (0)*phi
cube(1, 0, 1): (2 + -2*alpha) + (0)*phi
line(0, 1): (3 + -4*rho + -2*alpha) + (1)*phi
line(1, 0): (1 + 1*p + -1*alpha) + (-1)*phi
line(1, 1): (-3 + -1*p + 4*rho + 3*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 114, s=-1
cube(1, 0, 0): (2 + 2*q + -2*rho + -2*alpha) + (0)*phi
cube(1, 0, 1): (-2*q + 2*rho) + (0)*phi
cube(1, 1, 0): (2*alpha) + (0)*phi
line(0, 1): (3 + -4*rho) + (1)*phi
line(1, 0): (1 + -1*p + -1*alpha) + (-1)*phi
line(1, 1): (-3 + 1*p + 4*rho + 1*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 114, s=+1
cube(1, 0, 0): (2 + -2*q + -2*rho + -2*alpha) + (0)*phi
cube(1, 0, 1): (2*q + 2*rho) + (0)*phi
cube(1, 1, 0): (2*alpha) + (0)*phi
line(0, 1): (3 + -4*rho) + (1)*phi
line(1, 0): (1 + 1*p + -1*alpha) + (-1)*phi
line(1, 1): (-3 + -1*p + 4*rho + 1*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 115, s=-1
cube(0, 1, 1): (-2 + -2*q + 2*rho + 2*alpha) + (0)*phi
cube(1, 0, 1): (2 + -2*alpha) + (0)*phi
cube(1, 1, 0): (2 + 2*q + -2*rho) + (0)*phi
line(0, 1): (5 + 2*q + -6*rho + -2*alpha) + (1)*phi
line(1, 0): (1 + -1*p + -1*alpha) + (-1)*phi
line(1, 1): (-5 + -2*q + 1*p + 6*rho + 3*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

### Soft card 115, s=+1
cube(0, 1, 1): (-2 + 2*q + 2*rho + 2*alpha) + (0)*phi
cube(1, 0, 1): (2 + -2*alpha) + (0)*phi
cube(1, 1, 0): (2 + -2*q + -2*rho) + (0)*phi
line(0, 1): (5 + -2*q + -6*rho + -2*alpha) + (1)*phi
line(1, 0): (1 + 1*p + -1*alpha) + (-1)*phi
line(1, 1): (-5 + 2*q + -1*p + 6*rho + 3*alpha) + (-1)*phi
line(2, 0): (0) + (1)*phi

## Exact energy and five stationary equations

For a general v=(x,y,z,u,w), define U=q*alpha*x+p*y+p*rho*z-q*alphaS*u-p*rhoS*w,
W=-2alpha*x+2y+2rho*z-alphaS*u+rhoS*w. The quadratic energy is
F(v)=27S*[2q*alpha*x^2+2p(1-rho)*y^2+2p*rho*(y+z)^2+q*alphaS*u^2+p*rhoS*w^2]
     -3S*[(2q-p)*sum_h mass_h*form_h(v)^2+(2p-q)*sum_s mass_s*form_s(v)^2]
     -18U^2-2S^2W^2.
M=Hessian(F)/2, with arbitrary theta,phi in the mass tables.
The charge vector is
cx=6q*alpha(1-alpha)+2s*p*q*alpha, cy=-2s*p*q,
cz=6p*rho(1-rho)-2s*p*q*rho,
cu=q*alphaS[3(1-alpha)+s*p], cw=p*rhoS[3(1-rho)-s*q].
All five equations are X*M*V=3S*cvec. At a physical coupling M is PSD;
singularity is allowed, and no inverse of M should be assumed.

## Uniform exact reduction already checked locally

M=M0+theta*Dh+phi*Ds, H=3S(2q-p)>0,J=3S(2p-q)>0,
Dh*V=H(eh+a^2,-1,-a,-a,lh), Ds*V=J(0,0,-a,a,0).
Let rvec=M0*V, C=cw+lh*cy, R=rw+lh*ry.
C=cw>0 if lh=0; C=p(1-rho-s*q)(3rho+s*q)>0 if lh=1.
The covector (0,lh,0,0,1) annihilates both mass directions and forces
R>0 and X=3S*C/R.
Nh=C*ry-cy*R, Ns=R(cu-cz)-C(ru-rz),
theta=Nh/(H*C), phi=Ns/(2aJ*C), both denominators strictly positive.
For each hard mass m0+e*theta the reduced numerator is H*C*m0+e*Nh;
for each soft mass m0+e*phi it is 2aJ*C*m0+e*Ns. All14 numerators>=0.
Also R-6S*C>=0, R-6S*t*C>=0.

Put A=V^T*M0*V, B=cvec^T*V, Va=(0,-2a,1,1,0).
angular=R*(Va.cvec)-C*(Va.rvec), radial=R*B-C*A.
Stationarity requires angular=radial=0. Conversely these two equations
with the reconstructed masses and R>0 recover the five algebraic
equations, but do NOT prove full dual exposure, CP, or global optimality.
No extra equality is obtained by eliminating masses without their signs.

The conditional bounds with the scale retained give additional necessary
polynomials Nlow=S*C*[4a(p+q)+2(2q-p)]-q*R>=0;
Nhigh=S*C*[6pt+3p-2a(2p-q)]-pR>=0 for54/55;
Nhigh=S*C*[6pt+3p]-pR>=0 for114/115,t<1 orhard11;
Nhigh=S*C*[6pt+2(p+q)]-pR>=0 for114/115,hard01/10,t>1.

## Desired deliverable

Look for a short structural identity, monotonicity, complement symmetry,
or an inequality from the14mass signs that forces the alignment or excludes
the off-plane contexts. Explain exactly where integrality or CP is used.
The completed previous cases56/57 needed the full mass signs, not just
the two tangent equations; repeating a failed ansatz is not the target.
If you cannot prove the target, give a specific useful lemma and precise
remaining obligation. Do not invent computed values or pretend tools ran.
Return final mathematical prose only, with no tool calls or executable code.
