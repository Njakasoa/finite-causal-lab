"""General exact CH model, reconstructed without importing prior experiments."""
from fractions import Fraction as F
from itertools import product


def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0:p.pop()
    return p


def add(*ps):
    result=[F(0)]*max(map(len,ps))
    for p in ps:
        for i,x in enumerate(p):result[i]+=x
    return trim(result)


def scale(p,k):return trim([x*k for x in p])


def mul(*ps):
    result=[F(1)]
    for p in ps:
        value=[F(0)]*(len(result)+len(p)-1)
        for i,x in enumerate(result):
            for j,y in enumerate(p):value[i+j]+=x*y
        result=trim(value)
    return result


def derivative(p):return trim([i*p[i] for i in range(1,len(p))] or [F(0)])


def evaluate(p,x):
    value=F(0)
    for k in reversed(p):value=value*x+k
    return value


def divmod_poly(a,b):
    a=trim(a);b=trim(b)
    if b==[0]:raise ZeroDivisionError
    quotient=[F(0)]*max(1,len(a)-len(b)+1)
    while a!=[0] and len(a)>=len(b):
        n=len(a)-len(b);k=a[-1]/b[-1];quotient[n]=k
        for j,value in enumerate(b):a[n+j]-=k*value
        a=trim(a)
    return trim(quotient),a


def sturm(p):
    p=trim(p)
    if p==[0]:return []
    result=[p,derivative(p)]
    if result[-1]==[0]:return result[:1]
    while True:
        rem=divmod_poly(result[-2],result[-1])[1]
        if rem==[0]:break
        result.append(scale(rem,-1))
    return result


def changes(sequence,x):
    signs=[1 if y>0 else -1 for p in sequence if (y:=evaluate(p,x))]
    return sum(a!=b for a,b in zip(signs,signs[1:]))


def isolate(p,bits=48):
    sequence=sturm(p)
    if not sequence:return None
    result=[];stack=[(F(0),F(1),changes(sequence,F(0))-changes(sequence,F(1)))]
    while stack:
        lo,hi,count=stack.pop()
        if not count:continue
        if count==1 and hi-lo<=F(1,2**bits):
            result.append((lo,hi));continue
        mid=(lo+hi)/2
        if evaluate(p,mid)==0:
            # Keep a tiny symmetric isolating box, avoiding a lost rational root.
            epsilon=F(1,2**(bits+2))
            left,right=mid-epsilon,mid+epsilon
            while changes(sequence,left)-changes(sequence,right)!=1:epsilon/=2;left,right=mid-epsilon,mid+epsilon
            result.append((left,right))
            stack.append((right,hi,changes(sequence,right)-changes(sequence,hi)))
            stack.append((lo,left,changes(sequence,lo)-changes(sequence,left)))
        else:
            left_count=changes(sequence,lo)-changes(sequence,mid)
            stack.append((mid,hi,count-left_count));stack.append((lo,mid,left_count))
    return sorted(result)


def restrict(l,r,a,b,s):
    l,r,a,b,s=map(F,(l,r,a,b,s));m=l+r
    f,g=(a-s/3)/l,(b+s/3)/r
    alpha,rho,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
    t1,t2=(2*l-r)/3,(2*r-l)/3
    nu1=4*alpha-2+2*rho+2*als;nu2=4*rho-4+2*alpha+2*rhs
    # Norm and pair products for x=1,z=u=lambda,w=1,y=1-lambda^2.
    one,z,y=[F(1)],[F(0),F(1)],[F(1),F(0),F(-1)]
    norm=add([2*a+b+s],scale(mul(y,y),2*r),scale(mul(y,z),4*b),scale(mul(z,z),2*b+a-s))
    pair1=scale(add(scale(y,4*alpha-nu1),[nu1+rhs-1],scale(mul(y,z),2*als)),t1)
    pair2=scale(add(mul(y,y),scale(y,2*alpha+2*rhs),scale(z,4-2*alpha-2*rhs),[2*alpha+2*rhs-2],scale(mul(y,z),nu2+2*als),scale(mul(z,z),nu2+als-1)),t2)
    group=add([a-b-s],scale(y,r),scale(z,b-a+s))
    typ=add([l*(b+s)-2*r*a],scale(y,2*r*l),scale(z,2*l*b-r*(a-s)))
    A=add(scale(norm,2),scale(pair1,-2),scale(pair2,-2),scale(mul(group,group),-2/m),scale(mul(typ,typ),-2*m/(9*l*l*r*r)))
    B=add([2*a*(1-f)+(b+s)*(1-g)],scale(y,-2*s/3),scale(z,2*b*(1-g)+(a-s)*(1-f)))
    C=add(scale(mul(derivative(B),A),2),scale(mul(B,derivative(A)),-1))
    if len(C)>5:raise ValueError('critical degree exceeds four')
    return {'parameters':(l,r,a,b,s),'fractions':(f,g),'means':(2*f+g,f+2*g),'A':A,'B':B,'C':C,'t1':t1,'t2':t2,
            'alpha':alpha,'rho':rho,'alpha_s':als,'rho_s':rhs}


def matrices(l,r,a,b,s,theta=F(0),eta=F(0),kappa=F(0)):
    l,r,a,b,s,theta,eta,kappa=map(F,(l,r,a,b,s,theta,eta,kappa));m=l+r
    f,g=(a-s/3)/l,(b+s/3)/r
    alpha,rho,als,rhs=a/l,b/r,(a-s)/l,(b+s)/r
    t1,t2=(2*l-r)/3,(2*r-l)/3
    v1=4*alpha+2*rho+2*als+rhs-3-theta
    v2=2*alpha+4*rho+als+2*rhs-5
    raw=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),(0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
    populations=(l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)
    cells=[]
    def append(layer,aa,ss,weight):
        counts=[F(0)]*8
        for index in aa:counts[index]+=1
        counts[4+ss]+=1
        row=[sum(counts[k]*raw[k][j] for k in range(8)) for j in range(5)]
        cells.append((layer,counts,weight*(t1 if layer==1 else t2),row))
    for i,j,k,q in ((1,0,0,2-2*rho-2*als+theta),(0,1,0,2*rho-theta),(0,0,1,2*als-theta),(0,1,1,theta)):
        append(1,(i,2+j),k,q)
    for n,k,q in ((1,0,1-rhs-eta),(2,0,eta),(0,1,rhs-v1+eta),(1,1,v1-eta)):
        append(1,(1,)*n+(0,)*(2-n),2+k,q)
    for i,j,k,q in ((1,1,0,2-2*rhs),(1,0,1,2-2*alpha),(0,1,1,2*alpha+2*rhs-2)):
        append(2,(j,2+i),2+k,q)
    for n,k,q in ((1,0,1-als-kappa),(2,0,kappa),(0,1,als-v2+kappa),(1,1,v2-kappa)):
        append(2,(3,)*n+(2,)*(2-n),k,q)
    M=[[F(0)]*5 for _ in range(5)]
    def outer(row,weight):
        for i,j in product(range(5),repeat=2):M[i][j]+=weight*row[i]*row[j]
    for k,pop in enumerate(populations):outer(raw[k],3*pop*(2 if k<4 else 1))
    for layer,counts,weight,row in cells:outer(row,-weight)
    U=(a,r,b,-(a-s),-(b+s));V=(-2*r*a,2*r*l,2*l*b,-r*(a-s),l*(b+s))
    outer(U,-2/m);outer(V,-2*m/(9*l*l*r*r))
    linear=(2*a*(1-f),-2*s/3,2*b*(1-g),(a-s)*(1-f),(b+s)*(1-g))
    return M,linear,cells


def candidate(doc,lam):
    pars=doc['parameters'];M,b,_=matrices(*pars)
    x=evaluate(doc['B'],lam)/evaluate(doc['A'],lam)
    v=[x,x*(1-lam*lam),x*lam,x*lam,x]
    theta=(sum(M[1][j]*v[j] for j in range(5))-b[1])/(doc['t1']*x)
    Mt,_,_=matrices(*pars,theta)
    residual=[b[i]-sum(Mt[i][j]*v[j] for j in range(5)) for i in range(5)]
    eta=residual[4]/(doc['t1']*x);kappa=residual[3]/(doc['t2']*x*lam)
    Mc,bc,cells=matrices(*pars,theta,eta,kappa)
    remainder=[sum(Mc[i][j]*v[j] for j in range(5))-bc[i] for i in range(5)]
    return {'lambda':lam,'x':x,'theta':theta,'eta':eta,'kappa':kappa,'masses':[cell[2] for cell in cells],
            'residual':remainder}


def support_possible(doc):
    al,ro,als,rhs=(doc[key] for key in ('alpha','rho','alpha_s','rho_s'))
    mu1,mu2=doc['means']
    return (al+rhs>=1 and F(5,3)<=mu2<=2
            and max(F(0),2*ro+2*als-2,3*mu1-4)<=min(2*ro,2*als,3*mu1-3))
