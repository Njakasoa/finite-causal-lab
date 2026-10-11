"""Exact two-amplitude reduction from category counts and phase margins.

No historical/root experiment is imported. Polynomial coefficients are ascending.
The reduction is defined only off the collision lambda=nu.
"""
from fractions import Fraction as F
from itertools import product
from phase_tables import supports, solve_affine


def trim(p):
    p=list(map(F,p))
    while len(p)>1 and not p[-1]:p.pop()
    return p or [F(0)]


def add(*ps):
    out=[F(0)]*max(map(len,ps))
    for p in ps:
        for i,v in enumerate(p):out[i]+=v
    return trim(out)


def scale(p,k):return trim([v*k for v in p])


def mul(*ps):
    out=[F(1)]
    for p in ps:
        tmp=[F(0)]*(len(out)+len(p)-1)
        for i,a in enumerate(out):
            for j,b in enumerate(p):tmp[i+j]+=a*b
        out=trim(tmp)
    return out


def derivative(p):return trim([i*p[i] for i in range(1,len(p))])


def evaluate(p,x):
    out=F(0)
    for v in reversed(p):out=out*x+v
    return out


RAW=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
     (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))


def orbit(layer,kind,indices,weight):
    if kind=='cube':
        I,J,K=indices
        aa=(I,2+J) if layer==1 else (J,2+I)
        ss=4+K if layer==1 else 6+K
    else:
        n,L=indices
        aa=(1,)*n+(0,)*(2-n) if layer==1 else (3,)*n+(2,)*(2-n)
        ss=6+L if layer==1 else 4+L
    counts=[F(0)]*8
    for index in aa:counts[index]+=1
    counts[ss]+=1
    row=[sum(counts[k]*RAW[k][j] for k in range(8)) for j in range(5)]
    return {'layer':layer,'kind':kind,'indices':list(indices),'weight':weight,'counts':counts,'row':row}


def parameters(l,r,a,b,s):
    l,r,a,b,s=map(F,(l,r,a,b,s));m=l+r
    alpha,rho,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
    t1,t2=(2*l-r)/3,(2*r-l)/3
    f,g=(a-s/3)/l,(b+s/3)/r
    return {'l':l,'r':r,'a':a,'b':b,'s':s,'m':m,'alpha':alpha,'rho':rho,'alpha_s':als,'rho_s':rhs,'t1':t1,'t2':t2,'f':f,'g':g}


def soft_masses(pars,motif,ordering,triangle,phase):
    events,cells=supports(motif,ordering,triangle,phase)
    rank,particular,kernel,consistency=solve_affine(cells)
    point=[F(1),pars['alpha'],pars['rho'],pars['alpha_s'],pars['rho_s']]
    weights=[sum(a*b for a,b in zip(row,point)) for row in particular]
    residual=[sum(a*b for a,b in zip(row,point)) for row in consistency]
    return {'events':events,'cells':cells,'rank':rank,'weights':weights,'kernel':kernel,'consistency':residual}


def matrix(pars,motif,soft,theta=F(0),eta=F(0),xi=F(0)):
    l,r,a,b,s,m=(pars[k] for k in ('l','r','a','b','s','m'))
    alpha,rho,als,rhs=(pars[k] for k in ('alpha','rho','alpha_s','rho_s'))
    t1,t2=pars['t1'],pars['t2']
    jk=[(0,0),(1,0),(0,1),(1,1)]
    q=[2-2*rho-2*als+theta,2*rho-theta,2*als-theta,theta]
    cells=[]
    for (J,K),weight in zip(jk,q):
        I=int(J==K==0) if motif=='1000' else int(not (J==K==1))
        cells.append(orbit(1,'cube',(I,J,K),t1*weight))
    cube_I=sum(qj*cell['indices'][0] for qj,cell in zip(q,cells))
    line_n=4*alpha-cube_I
    v=line_n+rhs-1
    for indices,weight in [((1,0),1-rhs-eta),((2,0),eta),((0,1),rhs-v+eta),((1,1),v-eta)]:
        cells.append(orbit(1,'line',indices,t1*weight))
    kernel=soft['kernel'][0] if soft['kernel'] else [F(0)]*len(soft['cells'])
    for (kind,indices),weight,direction in zip(soft['cells'],soft['weights'],kernel):
        cells.append(orbit(2,kind,indices,t2*(weight+xi*direction)))
    pop=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
    M=[[F(0)]*5 for _ in range(5)]
    def outer(row,k):
        for i,j in product(range(5),repeat=2):M[i][j]+=k*row[i]*row[j]
    for i,count in enumerate(pop):outer(RAW[i],3*count*(2 if i<4 else 1))
    for cell in cells:outer(cell['row'],-cell['weight'])
    outer((a,r,b,-(a-s),-(b+s)),-2/m)
    outer((-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s)),-2*m/(9*l*l*r*r))
    f,g=pars['f'],pars['g']
    linear=[2*a*(1-f),-2*s/3,2*b*(1-g),(a-s)*(1-f),(b+s)*(1-g)]
    return M,linear,cells


def plane(motif):
    # v=X p(lambda)+U q(lambda), with x=w=X, z=lambda X.
    if motif=='1000':return [([1],[0]),([1],[0,-1]),([0,1],[0]),([0],[1]),([1],[0])]
    return [([1],[0]),([1,-1],[-1,1]),([0,1],[0]),([0],[1]),([1],[0])]


def restricted(M,P):
    return [[add(*[scale(mul(P[i][a],P[j][b]),M[i][j]) for i,j in product(range(5),repeat=2)]) for b in range(2)] for a in range(2)]


def reduction(pars,motif,ordering,triangle,phase):
    soft=soft_masses(pars,motif,ordering,triangle,phase)
    M,b,cells=matrix(pars,motif,soft)
    P=plane(motif);K=restricted(M,P)
    for theta,eta,xi in [(1,0,0),(0,1,0)]+([(0,0,1)] if soft['kernel'] else []):
        other,_,_=matrix(pars,motif,soft,F(theta),F(eta),F(xi))
        assert restricted(other,P)==K,'face freedom changes the reduced quadratic form'
    d=[add(*[scale(P[i][a],b[i]) for i in range(5)]) for a in range(2)]
    D=add(mul(K[0][0],K[1][1]),scale(mul(K[0][1],K[0][1]),-1))
    NX=add(mul(K[1][1],d[0]),scale(mul(K[0][1],d[1]),-1))
    NU=add(mul(K[0][0],d[1]),scale(mul(K[0][1],d[0]),-1))
    N=add(mul(d[0],NX),mul(d[1],NU))
    critical=add(mul(derivative(N),D),scale(mul(N,derivative(D)),-1))
    assert len(N)<=5 and len(D)<=5 and len(NX)<=4 and len(NU)<=4 and len(critical)<=7
    c,h,l,r=(2*pars['l']-pars['r'],2*pars['r']-pars['l'],pars['l'],pars['r'])
    checks={'D_positive':D,'X_positive':NX,'U_positive':NU,'X_minus_U_positive':add(NX,scale(NU,-1)),
            'X_half':add(D,scale(NX,-2)),'U_half':add(D,scale(NU,-2)),
            'ST_u':add(scale(NU,2),scale(mul([c/(3*l),1-c/(3*l)],NX),2),scale(D,-1)),
            'ST_w':add(scale(mul([2-h/(3*r),h/(3*r)],NX),2),scale(D,-1)),
            'nu_minus_lambda':add(NU,scale(mul([0,1],NX),-1))}
    return {'parameters':pars,'motif':motif,'ordering':ordering,'triangle':triangle,'phase':phase,'soft':soft,
            'M':M,'linear':b,'cells':cells,'K':K,'d':d,'D':D,'NX':NX,'NU':NU,'N':N,'critical':critical,'checks':checks}


def threshold_polynomials(doc):
    # Thresholds multiplied by NX>0: A=lambda, B=NU/NX, Y is imposed by the hard face.
    NX,NU=doc['NX'],doc['NU'];lam=[0,1]
    Y=add(NX,scale(mul(lam,NU),-1)) if doc['motif']=='1000' else mul([1,-1],add(NX,scale(NU,-1)))
    p00=mul(lam,Y);p10=add(p00,mul(lam,lam,NX));p01=add(p00,mul(lam,NU));p11=add(p10,mul(lam,NU))
    return {'zero':[F(0)],'A':mul(lam,NX),'twoA':scale(mul(lam,NX),2),'p00':p00,'p10':p10,'p01':p01,'p11':p11}


def full_candidate(doc,lam,xi=F(0)):
    D=evaluate(doc['D'],lam);X=evaluate(doc['NX'],lam)/D;U=evaluate(doc['NU'],lam)/D
    P=plane(doc['motif']);v=[X*evaluate(p,lam)+U*evaluate(q,lam) for p,q in P]
    M0,b,_=matrix(doc['parameters'],doc['motif'],doc['soft'],xi=xi)
    residual=[sum(row[j]*v[j] for j in range(5))-b[i] for i,row in enumerate(M0)]
    sign=1 if doc['motif']=='1000' else -1
    theta=sign*residual[1]/(doc['parameters']['t1']*X)
    Mt,_,_=matrix(doc['parameters'],doc['motif'],doc['soft'],theta=theta,xi=xi)
    residual=[b[i]-sum(row[j]*v[j] for j in range(5)) for i,row in enumerate(Mt)]
    eta=residual[4]/(doc['parameters']['t1']*X)
    Mf,_,cells=matrix(doc['parameters'],doc['motif'],doc['soft'],theta,eta,xi)
    error=[sum(row[j]*v[j] for j in range(5))-b[i] for i,row in enumerate(Mf)]
    return {'lambda':lam,'X':X,'U':U,'nu':U/X,'v':v,'theta':theta,'eta':eta,'xi':xi,'cells':cells,'residual':error}


def reconstruction_polynomials(doc):
    """Mass numerators affine in xi, with positive denominator (t1 NX)^2.

    Under D>0 and NX>0 this denominator is positive. Identities here do
    not assume the critical equation, and retain the residual explicitly.
    """
    P=plane(doc['motif']);NX,NU,D=doc['NX'],doc['NU'],doc['D']
    Vn=[add(mul(p,NX),mul(q,NU)) for p,q in P]
    pars,soft,motif=doc['parameters'],doc['soft'],doc['motif']
    M,b,cells=matrix(pars,motif,soft)
    Mt,_,_=matrix(pars,motif,soft,theta=F(1))
    Me,_,_=matrix(pars,motif,soft,eta=F(1))
    Mx,_,_=matrix(pars,motif,soft,xi=F(1))
    qtheta=[add(*[scale(Vn[j],Mt[i][j]-M[i][j]) for j in range(5)]) for i in range(5)]
    qeta=[add(*[scale(Vn[j],Me[i][j]-M[i][j]) for j in range(5)]) for i in range(5)]
    qxi=[add(*[scale(Vn[j],Mx[i][j]-M[i][j]) for j in range(5)]) for i in range(5)]
    R0=[add(*[scale(Vn[j],M[i][j]) for j in range(5)],scale(D,-b[i])) for i in range(5)]
    dtheta=scale(NX,pars['t1']);common=mul(dtheta,dtheta)
    sign=1 if motif=='1000' else -1
    theta0,theta1=scale(R0[1],sign),scale(qxi[1],sign)
    eta0=scale(add(mul(R0[4],dtheta),mul(qtheta[4],theta0)),-1)
    eta1=scale(add(mul(qxi[4],dtheta),mul(qtheta[4],theta1)),-1)
    masses=[]
    # Actual (not normalized) masses are affine in theta, eta and xi.
    _,_,ct=matrix(pars,motif,soft,theta=F(1))
    _,_,ce=matrix(pars,motif,soft,eta=F(1))
    _,_,cx=matrix(pars,motif,soft,xi=F(1))
    for cell,tcell,ecell,xcell in zip(cells,ct,ce,cx):
        wt,we,wx=(z['weight']-cell['weight'] for z in (tcell,ecell,xcell))
        p0=add(scale(common,cell['weight']),scale(mul(theta0,dtheta),wt),scale(eta0,we))
        p1=add(scale(common,wx),scale(mul(theta1,dtheta),wt),scale(eta1,we))
        masses.append({'layer':cell['layer'],'kind':cell['kind'],'indices':cell['indices'],'constant':p0,'xi_coefficient':p1})
    residual0=[add(mul(R0[i],common),mul(qtheta[i],theta0,dtheta),mul(qeta[i],eta0)) for i in range(5)]
    residual1=[add(mul(qxi[i],common),mul(qtheta[i],theta1,dtheta),mul(qeta[i],eta1)) for i in range(5)]
    assert residual0[1]==[0] and residual0[4]==[0]
    assert all(p==[0] for p in residual1),'free primal mass changes full stationarity after compensating eta'
    return {'Vn':Vn,'mass_denominator':common,'theta_denominator':dtheta,'theta':[theta0,theta1],
            'eta_denominator':common,'eta':[eta0,eta1],'masses':masses,'residual_numerators':residual0}
