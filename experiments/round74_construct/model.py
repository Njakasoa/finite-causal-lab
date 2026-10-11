"""Local MX72 implementation with explicit hard masses and soft margin RREF.

Variables alpha,rho,p=1/l,q=1/r,a=z/X,b=u/X are independent. Only the
historical rational polynomial representation is imported. This model
implements necessary stationarity identities; it asserts no global saddle.
"""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
import json
from experiments.round62_pure_cube.universal_polynomial import Poly, variable

ROOT=Path(__file__).resolve().parents[2]
CO72=frozenset((50,52,53,74,75,76,77,107,108,163,172,173))


def same(left,right):
    assert not (left-right).terms


def dot(left,right):
    return sum((x*y for x,y in zip(left,right)),Poly(0))


@lru_cache(None)
def catalogue():
    cards=json.loads((ROOT/'experiments/round51/soft_orders.json').read_text())['supports']
    inventory=json.loads((ROOT/'experiments/round64_review/inventory.json').read_text())['supports']
    out={}
    for item in inventory:
        if item['family']!='mixed':continue
        index=item['source_index']
        cells=tuple((kind,tuple(ix)) for kind,ix in cards[index]['cells'])
        cube={ix for kind,ix in cells if kind=='cube'}
        line={ix for kind,ix in cells if kind=='line'}
        ((J,K),)=tuple((j,k) for j in (0,1) for k in (0,1)
                      if (0,j,k) in cube and (1,j,k) in cube)
        ((e,L),)=tuple((e,L) for e in (0,1) for L in (0,1)
                      if (e,L) in line and (e+1,L) in line)
        raw=item['contexts_after_t1_second_pair_filter']
        a,b=variable(4),variable(5)
        contexts=[]
        for eh,lh,order,unused in raw:
            assert K==1-lh
            t=(2*lh-1)*(J-eh+a*b-e*a-L*b)
            corners=[t.evaluate((F(0),)*4+(F(x),F(y))) for x in (0,1) for y in (0,1)]
            assert min(corners)>=0 and max(corners)>0
            below=all(v<=1 for v in corners) and any(v<1 for v in corners)
            above=all(v>=1 for v in corners) and any(v>1 for v in corners)
            assert below != above
            forced=-1 if below else 1
            context=(eh,lh,0 if eh==lh else order)
            if context[2] in (0,forced):contexts.append(context)
        contexts=tuple(sorted(set(contexts)))
        assert len(contexts)==1
        out[index]=dict(cells=cells,J=J,K=K,e=e,L=L,context=contexts[0])
    assert len(out)==42 and len(set(out)-CO72)==30
    return out


def column(layer,kind,ix):
    if kind=='cube':
        i,j,k=ix
        return (1,0,i,j,0,k) if layer==1 else (1,0,j,k,0,i)
    n,L=ix
    return (0,1,n,0,L,0) if layer==1 else (0,1,0,0,L,n)


def raw_vector(layer,kind,ix):
    if kind=='cube':
        i,j,k=ix
        return (i,1,j,k,0) if layer==1 else (j,1,i,0,k)
    n,L=ix
    return (n,0,0,0,L) if layer==1 else (0,2,n,L,0)


def soft_margins(cells,rhs,anchor):
    cols=[column(2,kind,ix) for kind,ix in cells]
    table=[[F(c[i]) for c in cols]+[F(i==j) for j in range(6)] for i in range(6)]
    pivots=[]
    for j in range(7):
        selected=next((k for k in range(len(pivots),6) if table[k][j]),None)
        if selected is None:continue
        i=len(pivots);table[i],table[selected]=table[selected],table[i]
        value=table[i][j];table[i]=[v/value for v in table[i]]
        for k in range(6):
            if k!=i:
                value=table[k][j];table[k]=[x-value*y for x,y in zip(table[k],table[i])]
        pivots.append(j)
    assert len(pivots)==6
    (free,)=set(range(7))-set(pivots)
    base=[Poly(0) for _ in range(7)];direction=[F(0)]*7;direction[free]=F(1)
    for i,j in enumerate(pivots):
        base[j]=dot(table[i][7:],rhs);direction[j]=-table[i][free]
    assert direction[anchor]
    direction=[v/direction[anchor] for v in direction]
    anchor_value=base[anchor]
    base=[v-anchor_value*k for v,k in zip(base,direction)]
    same(base[anchor],Poly(0));assert direction[anchor]==1
    for i in range(6):
        same(dot([c[i] for c in cols],base),rhs[i])
        assert sum(c[i]*v for c,v in zip(cols,direction))==0
    return tuple(base),tuple(direction)


@lru_cache(None)
def reconstruct(index,sign):
    item=catalogue()[index];eh,lh,order=item['context'];J,K,e,L=(item[k] for k in ('J','K','e','L'))
    alpha,rho,p,q,a,b=map(variable,range(6));als=alpha-sign*p;rhs=rho+sign*q;S=p+q
    t=(2*lh-1)*(J-eh+a*b-e*a-L*b);y=eh+lh*t-a*b
    V=(Poly(1),y,a,b,t);Va=tuple(v.derivative(4) for v in V);Vb=tuple(v.derivative(5) for v in V)
    same(y+e*a+L*b,J+K*t)
    other=2*eh if eh==lh else 1 if order<0 else 2*lh
    hard=tuple([('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1))]
               +[('line',ix) for ix in ((eh,lh),(eh+1,lh),(other,1-lh))])
    pair=rhs if lh else 1-rhs
    q00=2-2*rho-2*als;nu=4*alpha-q00
    upper=nu-other*(1-pair)-eh*pair
    hb=(q00,2*rho,2*als,Poly(0),pair-upper,upper,1-pair)
    hd=tuple(map(F,(1,-1,-1,1,1,-1,0)))
    hrhs=(Poly(2),Poly(1),4*alpha,2*rho,rhs,2*als)
    hcols=[column(1,kind,ix) for kind,ix in hard]
    for i in range(6):
        same(dot([c[i] for c in hcols],hb),hrhs[i]);assert sum(c[i]*d for c,d in zip(hcols,hd))==0
    soft=item['cells'];anchor=soft.index(('line',(e+1,L)))
    sb,sd=soft_margins(soft,(Poly(2),Poly(1),2*alpha,2*rhs,als,4*rho),anchor)
    M=[[Poly(0) for _ in range(5)] for _ in range(5)]
    def outer(vector,weight):
        for i in range(5):
            for j in range(5):M[i][j]+=weight*vector[i]*vector[j]
    raw=((0,0,0,0,0),(1,0,0,0,0),(0,1,0,0,0),(0,1,1,0,0),
         (0,0,0,0,0),(0,0,0,1,0),(0,0,0,0,0),(0,0,0,0,1))
    population=(q*(1-alpha),q*alpha,p*(1-rho),p*rho,q*(1-als),q*als,p*(1-rhs),p*rhs)
    for i in range(8):outer(raw[i],27*S*population[i]*(2 if i<4 else 1))
    H,Js=3*S*(2*q-p),3*S*(2*p-q)
    nh=(eh+a*b,Poly(-1),-b,-a,Poly(lh));ns=tuple(map(Poly,(-J,1,e,L,-K)))
    sums=[]
    for layer,cells,base,direction,weight,normal in (
        (1,hard,hb,hd,H,tuple(H*v for v in nh)),
        (2,soft,sb,sd,Js,tuple(-a*Js*v for v in ns))):
        scalar=Poly(0);change=[Poly(0) for _ in range(5)]
        for (kind,ix),mass,k in zip(cells,base,direction):
            vec=raw_vector(layer,kind,ix);rv=dot(vec,V)
            scalar+=mass*rv*rv;outer(vec,-weight*mass)
            for i in range(5):change[i]+=-weight*k*vec[i]*rv
        for actual,wanted in zip(change,normal):same(actual,wanted)
        for tangent in (V,Va,Vb):same(dot(tangent,change),Poly(0))
        sums.append(scalar)
    U=(q*alpha,p,p*rho,-q*als,-p*rhs);W=(-2*alpha,Poly(2),2*rho,-als,rhs)
    outer(U,-18);outer(W,-2*S*S)
    r=tuple(dot(row,V) for row in M);A=dot(V,r)
    diagonal=sum((population[i]*(2 if i<4 else 1)*dot(raw[i],V)**2 for i in range(8)),Poly(0))
    scalarA=27*S*diagonal-H*sums[0]-Js*sums[1]-18*dot(U,V)**2-2*S*S*dot(W,V)**2
    same(A,scalarA)
    charge=(6*q*alpha*(1-alpha)+2*sign*p*q*alpha,-2*sign*p*q,
            6*p*rho*(1-rho)-2*sign*p*q*rho,q*als*(3*(1-alpha)+sign*p),p*rhs*(3*(1-rho)-sign*q))
    B=dot(V,charge)
    same(A.derivative(4),2*dot(Va,r));same(A.derivative(5),2*dot(Vb,r))
    Ga=2*B.derivative(4)*A-B*A.derivative(4);Gb=2*B.derivative(5)*A-B*A.derivative(5)
    residual=tuple(A*c-B*rr for c,rr in zip(charge,r));d=2*lh-1
    Nh=d*(residual[4]+K*residual[1]);Ns=-d*(residual[4]+lh*residual[1])
    wanted=(-a*Ga-b*Gb,Poly(0),Ga,Gb,Poly(0))
    for v,h,s,target in zip(residual,nh,ns,wanted):same(2*(v-Nh*h+Ns*s),target)
    masses=[]
    for layer,cells,base,direction,den,num in ((1,hard,hb,hd,H*B,Nh),(2,soft,sb,sd,a*Js*B,Ns)):
        for (kind,ix),mass,k in zip(cells,base,direction):
            name='%d_%s_%s'%(layer,kind,''.join(map(str,ix)))
            masses.append(dict(name=name,layer=layer,kind=kind,cell=ix,base=mass,direction=k,
                               denominator=den,numerator=den*mass+k*num))
    return dict(index=index,sign=sign,context=item['context'],circuit=(J,K,e,L),
                hard_cells=hard,soft_cells=soft,hard_base=hb,hard_direction=hd,
                soft_base=sb,soft_direction=sd,A=A,B=B,Ga=Ga,Gb=Gb,V=V,t=t,y=y,
                Nh=Nh,Ns=Ns,H=H,Js=Js,masses=masses,
                scale_X=A-6*S*B,scale_w=A-6*S*t*B)


def affine_row(poly):
    assert all(sum(k)<=1 and not any(k[4:]) for k in poly.terms)
    return (poly.terms.get((0,)*6,F(0)),)+tuple(poly.terms.get(tuple(int(i==j) for i in range(6)),F(0)) for j in range(4))


def projected_rows(data):
    sign=data['sign'];la,ha,lb,hb=(2,1,1,2) if sign==1 else (1,2,2,1)
    rows=[(0,0,0,1,0),(0,0,0,0,1),(0,0,0,2,-1),(0,0,0,-1,2),
          (0,1,0,-la,0),(1,-1,0,-ha,0),(0,0,1,0,-lb),(1,0,-1,0,-hb)]
    for base,direction in ((data['hard_base'],data['hard_direction']),(data['soft_base'],data['soft_direction'])):
        rows.extend(affine_row(v) for v,k in zip(base,direction) if k==0)
        for lower,ld in zip(base,direction):
            if ld<=0:continue
            for upper,ud in zip(base,direction):
                if ud<0:rows.append(affine_row(-ud*lower+ld*upper))
    normalized=set()
    for row in rows:
        row=tuple(map(F,row));first=next((abs(v) for v in row if v),None)
        if first:normalized.add(tuple(v/first for v in row))
    return tuple(sorted(normalized))
