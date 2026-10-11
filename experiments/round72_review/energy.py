"""Mixed-card symbolic reconstruction directly from category moments.

The old Poly container is reused; all cells, margins, anchors and matrix
moments are reconstructed locally. Variables alpha,rho,p,q,a,b; t is forced
by the exposed mixed circuit. No new root72 calculation is imported.
"""
from fractions import Fraction as F
from .model import margin_family,rhs,forced_t
from experiments.round62_pure_cube.universal_polynomial import Poly,variable


def dot(left,right):
    return sum((x*y for x,y in zip(left,right)),Poly(0))


def anchored_family(layer,cells,anchor,sign):
    alpha,rho,p,q,a,b=map(variable,range(6))
    family=margin_family(layer,cells)
    target=rhs(layer,alpha,rho,p,q,sign)
    base=[dot(row,target) for row in family['base_map']]
    direction=family['direction']
    position=cells.index(anchor)
    divisor=direction[position]
    assert divisor
    d=tuple(value/divisor for value in direction)
    adjusted=tuple(value-slope*base[position] for value,slope in zip(base,d))
    assert not adjusted[position].terms and d[position]==1
    return adjusted,d


def raw_row(layer,kind,ix):
    if kind=='cube':
        i,j,k=ix
        return (i,1,j,k,0) if layer==1 else (j,1,i,0,k)
    n,mark=ix
    return (n,0,0,0,mark) if layer==1 else (0,2,n,mark,0)


def construct(row,context,sign):
    alpha,rho,p,q,a,b=map(variable,range(6))
    eh,lh,to=context
    j,k=row['fiber'];epsilon,mark=row['pair']
    # forced_t performs exact division only by the integer +/-1. Poly has no
    # generic division, so this expression explicitly multiplies that sign.
    t=(2*lh-1)*(j-eh+a*b-epsilon*a-mark*b)
    y=eh+lh*t-a*b
    assert not (y+epsilon*a+mark*b-j-k*t).terms
    V=(Poly(1),y,a,b,t)
    Va=tuple(v.derivative(4) for v in V)
    Vb=tuple(v.derivative(5) for v in V)
    nh=(eh+a*b,Poly(-1),-b,-a,Poly(lh))
    ns=tuple(map(Poly,(-j,1,epsilon,mark,-k)))
    for tangent in (V,Va,Vb):
        assert not dot(tangent,nh).terms and not dot(tangent,ns).terms
    assert not(nh[1]*ns[4]-nh[4]*ns[1]-(k-lh)).terms
    assert k-lh in (-1,1)
    S=p+q;H=3*S*(2*q-p);Js=3*S*(2*p-q)
    alpha_s,rho_s=alpha-sign*p,rho+sign*q
    hard=context_to_cells(context)
    soft=row['cells']
    hb,hd=anchored_family(1,hard,('cube',(0,1,1)),sign)
    sb,sd=anchored_family(2,soft,('line',(epsilon+1,mark)),sign)
    layers=((hard,hb,hd,rhs(1,alpha,rho,p,q,sign)),
            (soft,sb,sd,rhs(2,alpha,rho,p,q,sign)))
    r=[Poly(0) for _ in range(5)]
    category_rows=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
                   (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
    populations=(q*(1-alpha),q*alpha,p*(1-rho),p*rho,
                 q*(1-alpha_s),q*alpha_s,p*(1-rho_s),p*rho_s)
    for number,(category,population) in enumerate(zip(category_rows,populations)):
        value=27*S*population*(2 if number<4 else 1)*dot(category,V)
        for i in range(5):r[i]+=value*category[i]
    changes=[]
    for layer,(cells,base,direction,target) in enumerate(layers,1):
        slope=2*q-p if layer==1 else 2*p-q
        change=[Poly(0) for _ in range(5)]
        for (kind,ix),mass,direction_value in zip(cells,base,direction):
            category=raw_row(layer,kind,ix)
            value=-3*S*slope*dot(category,V)
            for i in range(5):
                r[i]+=value*mass*category[i]
                change[i]+=value*direction_value*category[i]
        changes.append(tuple(change))
    for category,scale in (((q*alpha,p,p*rho,-q*alpha_s,-p*rho_s),-18),
                           ((-2*alpha,Poly(2),2*rho,-alpha_s,rho_s),-2*S*S)):
        value=scale*dot(category,V)
        for i in range(5):r[i]+=value*category[i]
    assert all(not(actual-H*expected).terms for actual,expected in zip(changes[0],nh))
    assert all(not(actual+a*Js*expected).terms for actual,expected in zip(changes[1],ns))
    charge=(6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,
            6*p*rho*(1-rho)-2*sign*p*q*rho,
            q*alpha_s*(3*(1-alpha)+sign*p),p*rho_s*(3*(1-rho)-sign*q))
    A=dot(V,r);B=dot(V,charge)
    assert not(A.derivative(4)-2*dot(Va,r)).terms
    assert not(A.derivative(5)-2*dot(Vb,r)).terms
    Ga=2*B.derivative(4)*A-B*A.derivative(4)
    Gb=2*B.derivative(5)*A-B*A.derivative(5)
    residual=tuple(A*ci-B*ri for ci,ri in zip(charge,r))
    assert not dot(V,residual).terms
    d=2*lh-1
    Nh=d*(residual[4]+k*residual[1])
    Ns=-d*(residual[4]+lh*residual[1])
    actual=tuple(2*(re-Nh*hn+Ns*sn) for re,hn,sn in zip(residual,nh,ns))
    expected=(-a*Ga-b*Gb,Poly(0),Ga,Gb,Poly(0))
    assert all(not(x-z).terms for x,z in zip(actual,expected))
    mass_rows=[]
    from .model import column
    for layer,(cells,base,direction,target) in enumerate(layers,1):
        den=H*B if layer==1 else a*Js*B
        numerator=Nh if layer==1 else Ns
        nums=tuple(den*mass+slope*numerator for mass,slope in zip(base,direction))
        for i in range(6):
            assert not(sum((column(layer,kind,ix)[i]*num for (kind,ix),num in zip(cells,nums)),Poly(0))-den*target[i]).terms
        mass_rows.extend({'layer':layer,'kind':kind,'cell':ix,'numerator':num}
                         for (kind,ix),num in zip(cells,nums))
    Ct=charge[4]+lh*charge[1]
    expected_Ct=(p*rho_s*(3*(1-rho)-sign*q) if lh==0 else p*(1-rho_s)*(3*rho+sign*q))
    assert not(Ct-expected_Ct).terms
    return {'A':A,'B':B,'Ga':Ga,'Gb':Gb,'Nh':Nh,'Ns':Ns,'H':H,'Js':Js,
            'Ct':Ct,'V':V,'normals':(nh,ns),'changes':changes,'charge':charge,
            'r':r,'layers':layers,'mass_rows':mass_rows,
            'scale_bounds':(A-6*S*B,A-6*S*t*B),'t':t,'y':y}


def context_to_cells(context):
    from .model import hard_cells
    return hard_cells(*context)
