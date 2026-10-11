# Independent mathematical investigation: hard00 with two soft line pairs

You are reviewing a difficult finite exact algebraic problem. Work from the
definitions below only. No tools, internet, repository access or other files
are provided. Give a concise, rigorous report in French, with derivations
that can be checked algebraically. Keep the final report below 6000 words.
You have up to one hour. Prioritize a new obstruction or an exact adversarial
example; avoid repeating the already failed constant-multiplier ansatz.
Do not claim novelty, impossibility from failed search, or numerical proof.

We want to decide whether any of the three cases (56,-1),(56,+1),(57,+1)
below can satisfy the full stationary saddle equations with nonnegative
masses. Allow zero masses and singular matrices. This is a local necessary
system; an example satisfying it is not automatically a globally exposed
optimum of the larger transport problem.

## Parameters and quantifiers

Let l,r be arbitrary positive integers with c=2l-r>0,h=2r-l>0.
Let s in{-1,+1},a0,b0 integers, with all eight populations
(l-a0,a0,r-b0,b0,l-a0+s,a0-s,r-b0-s,b0+s) strictly positive.
Define p=1/l,q=1/r,alpha=a0/l,rho=b0/r,
alphaS=alpha-s*p,rhoS=rho+s*q,S=p+q.
Continuous relaxations can be used only if identified as such.
The closed necessary bounds are p,q>=0,2p-q>=0,2q-p>=0 and
(la,ha,lb,hb)=(2,1,1,2) for s=+1,(1,2,2,1) for s=-1, with
alpha>=la*p,1-alpha>=ha*p,rho>=lb*q,1-rho>=hb*q.
Physical points have p,q,2p-q,2q-p>0.

Let 1/2<=a<1,t>0,X>0,V=(1,-a^2,a,a,t).
The five raw coordinates are (x,y,z,u,w)=X*V. The two tangent vectors
are Va=(0,-2a,1,1,0),Vt=(0,0,0,0,1).
Necessary conditional bounds are X<=1/2,w=tX<=1/2 and
X*[2a(2-f)+f]>=1, f=2(2q-p)/(3q) in(0,1).
Consequently 1/2<=t<=[2a(p+q)+2q-p]/(3q)<=2a.
Weak exposure also requires t>=a(1-a), already implied by t>=1/2.

## Quadratic energy and charges

For a general vector v=(x,y,z,u,w), put
U=q*alpha*x+p*y+p*rho*z-q*alphaS*u-p*rhoS*w,
W=-2*alpha*x+2*y+2*rho*z-alphaS*u+rhoS*w.
The normalized symmetric matrix M(mu) is defined by its quadratic form

Q(v)=27S*[2q*alpha*x^2+2p*(1-rho)*y^2+2p*rho*(y+z)^2
             +q*alphaS*u^2+p*rhoS*w^2]
 -3S*[(2q-p)*sum_hard(mu_cell*L_cell(v)^2)
       +(2p-q)*sum_soft(mu_cell*L_cell(v)^2)]
 -18*U^2-2S^2*W^2.

For a hard cube(i,j,k), L=y+i*x+j*z+k*u; hard line(n,L) has n*x+L*w.
For a soft cube(i,j,k), L=y+i*z+j*x+k*w; soft line(n,L) has2y+n*z+L*u.
The normalized charge vector is
cvec=(6q*alpha*(1-alpha)+2s*p*q*alpha,
      -2s*p*q,
      6p*rho*(1-rho)-2s*p*q*rho,
      q*alphaS*(3*(1-alpha)+s*p),
      p*rhoS*(3*(1-rho)-s*q)).
Its last component cw is strictly positive on the physical domain.
The full stationary equations are X*M(mu)*V=3S*cvec.

## Mass tables

Both layers contain exactly the seven cells listed below; all masses must
be nonnegative. theta is the ACTUAL hard cube011 mass and phi the ACTUAL
soft line20 mass. A base entry is the mass at theta=phi=0. The two parameters
are independent before the stationary equations are imposed.

### Case (56,-1)

|Layer|Cell|Base mass|Free coefficient|
|---|---|---|---|
|1|cube100|2 + -2*p + -2*rho + -2*alpha|1*theta|
|1|cube010|2*rho|-1*theta|
|1|cube001|2*p + 2*alpha|-1*theta|
|1|cube011|0|1*theta|
|1|line00|3 + 1*q + -2*p + -3*rho + -6*alpha|1*theta|
|1|line10|-2 + 2*p + 2*rho + 6*alpha|-1*theta|
|1|line01|-1*q + 1*rho|0*theta|
|2|cube001|-2*q + 2*rho|0*phi|
|2|cube010|2*alpha|0*phi|
|2|cube100|2 + 2*q + -2*rho + -2*alpha|0*phi|
|2|line01|3 + 2*q + -6*rho + -2*alpha|1*phi|
|2|line10|1 + -1*p + -1*alpha|-1*phi|
|2|line11|-3 + -2*q + 1*p + 6*rho + 3*alpha|-1*phi|
|2|line20|0|1*phi|

### Case (56,+1)

|Layer|Cell|Base mass|Free coefficient|
|---|---|---|---|
|1|cube100|2 + 2*p + -2*rho + -2*alpha|1*theta|
|1|cube010|2*rho|-1*theta|
|1|cube001|-2*p + 2*alpha|-1*theta|
|1|cube011|0|1*theta|
|1|line00|3 + -1*q + 2*p + -3*rho + -6*alpha|1*theta|
|1|line10|-2 + -2*p + 2*rho + 6*alpha|-1*theta|
|1|line01|1*q + 1*rho|0*theta|
|2|cube001|2*q + 2*rho|0*phi|
|2|cube010|2*alpha|0*phi|
|2|cube100|2 + -2*q + -2*rho + -2*alpha|0*phi|
|2|line01|3 + -2*q + -6*rho + -2*alpha|1*phi|
|2|line10|1 + 1*p + -1*alpha|-1*phi|
|2|line11|-3 + 2*q + -1*p + 6*rho + 3*alpha|-1*phi|
|2|line20|0|1*phi|

### Case (57,+1)

|Layer|Cell|Base mass|Free coefficient|
|---|---|---|---|
|1|cube100|2 + 2*p + -2*rho + -2*alpha|1*theta|
|1|cube010|2*rho|-1*theta|
|1|cube001|-2*p + 2*alpha|-1*theta|
|1|cube011|0|1*theta|
|1|line00|3 + -1*q + 2*p + -3*rho + -6*alpha|1*theta|
|1|line10|-2 + -2*p + 2*rho + 6*alpha|-1*theta|
|1|line01|1*q + 1*rho|0*theta|
|2|cube001|2 + -2*alpha|0*phi|
|2|cube010|2 + -2*q + -2*rho|0*phi|
|2|cube011|-2 + 2*q + 2*rho + 2*alpha|0*phi|
|2|line01|1 + -4*rho|1*phi|
|2|line10|1 + 1*p + -1*alpha|-1*phi|
|2|line11|-1 + -1*p + 4*rho + 1*alpha|-1*phi|
|2|line20|0|1*phi|

## Verified structural reductions

Let M0 be M at theta=phi=0, rvec=M0*V, A=V^T*M0*V,B=cvec^T*V.
Set H=3S(2q-p)>0,J=3S(2p-q)>0. The two mass variations obey
Dh*V=H*(a^2,-1,-a,-a,0), Ds*V=J*(0,0,-a,a,0).
Their common annihilator is exactly span(V,Va,Vt). Thus eliminating masses
without their signs yields no more equalities than radial and tangent ones.

The w equation gives X=3S*cw/rw, with rw=(rvec)_w>0 necessary.
Then theta=(cw*ry-cy*rw)/(H*cw),
phi=[rw*(cu-cz)-cw*(ru-rz)]/(2aJ*cw).
All denominator factors here are strictly positive on the physical domain.
Substitute these into ALL14 nonnegative masses. Additional scale constraints
are rw-6S*cw>=0 and rw-6S*t*cw>=0, corresponding to X,w<=1/2.
All five stationarity equations then reduce to the two compatibilities
radial=rw*B-cw*A=0, angular=rw*(Va^T*cvec)-cw*(Va^T*rvec)=0.
No inverse or determinant of the full M is used. Check these reductions.

Writing A=A0(a)+A1(a)*t+A2*t^2, B=B0(a)+B1*t, A2_a=B1_a=0, define
C=2B1*A0-B0*A1,D=2B0*A2-B1*A1,Delta=4A0*A2-A1^2,
K=B0^2*A2-B0*B1*A1+B1^2*A0.
Gt=2B_t*A-B*A_t=C-D*t is affine in t.
Ga=2B_a*A-B*A_a is at most quadratic in t.
E=B0_a*Delta-A0_a*D-A1_a*C obeys
Ga(C/D)*D^2=2K*E,
D^2+B1^2*Delta=4A2*K, A1*D+2A2*C=B1*Delta.
E=0 is necessary at physical stationary points even with singular M:
when D!=0, PSD compression implies K>0; when D=0,Gt=0 gives C=0,
and B1=cw>0 then impliesDelta=0, henceE=0.
Current exact coefficient diagnostics find D>0 on all closed necessary
profile polytopes for1/2<=a<1; that observation is awaiting independent audit.
No uniform sign of E was found.

## What has and has not worked

Merely imposing Ga=Gt=0 and theta>=0 has not produced an exclusion with
local constant rational sign multipliers, even after retaining the full CO
upper bound on t. A failed sign certificate is not feasibility. We now want
to use all masses, angular/radial directly, integer population distinctions,
or a different analytic argument. We have not certified any physical saddle
in these three cases. A previous analogous family required retaining a0=1
versus a0>=2 and r-b0=1 versus>=2; continuous relaxations can be misleading.

## Requested deliverables

1. Check the formulas and identify any invalid inference or omitted boundary.
2. Seek an analytic contradiction valid for all integer profiles in one or
all of these cases, preserving zero masses and singular matrices. A useful
lemma with explicit scope and proof is acceptable if full exclusion fails.
3. Alternatively, construct an exact rational or rigorously isolated
algebraic example satisfying these equations, signs and bounds. Distinguish
a continuous profile from integer populations and a necessary-system
solution from a globally exposed optimum. Supply all parameters and checks.
4. Propose a focused next certificate ansatz only if the mathematics above
does not settle the question. Explain which new constraint it uses.

Return only the mathematical review, with explicit proven/conditional/open
labels. Do not assume access to code, cite unavailable sources, or invent
computation. A concise derivation is preferable to an enormous response.
