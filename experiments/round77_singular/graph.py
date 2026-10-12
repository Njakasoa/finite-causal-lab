"""Primary eight-category graph and physical five-coordinate energy, SG77.

No executable model from earlier rounds is imported. The graph merges the
exchangeable A modes. All energy statements here concern invariant potentials.
"""
from fractions import Fraction as F
from itertools import product
from .exact import dot,matmul,transpose,rank

NAMES=('AL0','AL1','AH0','AH1','SL0','SL1','SH0','SH1')
BLOCKS=((0,1),(2,3),(4,5),(6,7))
CELLS=tuple(('cube',ix) for ix in product((0,1),repeat=3))+tuple(
    ('line',ix) for ix in product(range(3),(0,1)))
CONTEXTS=((0,0,0),(0,1,-1),(0,1,1),(1,0,-1),(1,0,1),(1,1,0))


def populations(profile):
    l,r,a,b,s=profile
    return (l-a,a,r-b,b,l-a+s,a-s,r-b-s,b+s)


def slopes(profile,layer):
    l,r,_,_,_=profile; c,h=2*l-r,2*r-l
    assert l>0 and r>0 and c>0 and h>0
    return (F(2*c,3*l),F(c,3*r)) if layer==1 else (F(h,3*l),F(2*h,3*r))


def category_vertices(layer,cell):
    kind,ix=cell
    if kind=='cube':
        i,j,k=ix
        return (i,2+j,4+k) if layer==1 else (2+i,j,6+k)
    n,L=ix; start=0 if layer==1 else 2
    return tuple([start]*(2-n)+[start+1]*n+[6+L if layer==1 else 4+L])


def category_counts(layer,cell):
    vertices=category_vertices(layer,cell)
    return tuple(vertices.count(i) for i in range(8))


def column(layer,cell):
    kind,ix=cell
    if kind=='cube':
        i,j,k=ix
        return (1,0,i,j,0,k) if layer==1 else (1,0,j,k,0,i)
    n,L=ix
    return (0,1,n,0,L,0) if layer==1 else (0,1,0,0,L,n)


def target(profile,layer):
    l,r,a,b,s=profile
    alpha,rho,alpha_s,rho_s=F(a,l),F(b,r),F(a-s,l),F(b+s,r)
    return (F(2),F(1),4*alpha,2*rho,rho_s,2*alpha_s) if layer==1 else (
        F(2),F(1),2*alpha,2*rho_s,alpha_s,4*rho)


def hard_cells(context):
    e,L,order=context
    other=2*e if e==L else 1 if order<0 else 2*L
    return tuple(('cube',ix) for ix in ((1,0,0),(0,1,0),(0,0,1),(0,1,1)))+(
        ('line',(e,L)),('line',(e+1,L)),('line',(other,1-L)))


def actual_transport(profile,cells,masses,layer):
    l,r,_,_,_=profile
    weight=F(2*l-r if layer==1 else 2*r-l,3)
    assert all(m>=0 for m in masses)
    return {cell:weight*F(mass) for cell,mass in zip(cells,masses)}


def check_margins(profile,transports):
    counts=populations(profile)
    assert min(counts)>0
    out=[]
    for layer,transport in enumerate(transports,1):
        assert all(mass>=0 for mass in transport.values())
        low,high=slopes(profile,layer)
        required=[F(n)*(2 if i<4 else 1)*(low if i%4<2 else high) for i,n in enumerate(counts)]
        observed=[sum((mass*category_counts(layer,cell)[i] for cell,mass in transport.items()),F(0)) for i in range(8)]
        assert observed==required,(profile,layer,observed,required)
        out.append(observed)
    return out


def components(transports):
    parent=list(range(8))
    def root(i):
        while parent[i]!=i:
            parent[i]=parent[parent[i]]; i=parent[i]
        return i
    for layer,transport in enumerate(transports,1):
        for cell,mass in transport.items():
            if not mass: continue
            assert mass>0
            vertices=category_vertices(layer,cell)
            for i in vertices[1:]: parent[root(i)]=root(vertices[0])
    groups={}
    for i in range(8): groups.setdefault(root(i),[]).append(i)
    return sorted(groups.values())


def primary_matrix(transports):
    matrix=[[F(0)]*8 for i in range(8)]
    for layer,transport in enumerate(transports,1):
        for cell,mass in transport.items():
            vertices=category_vertices(layer,cell)
            for i in range(3):
                for j in range(i):
                    row=[F(k==vertices[i])-F(k==vertices[j]) for k in range(8)]
                    for a in range(8):
                        for b in range(8): matrix[a][b]+=mass*row[a]*row[b]
    return matrix


def constraints(profile):
    l,r,_,_,_=profile; n=populations(profile)
    xi=(-r,-r,l,l,-r,-r,l,l)
    return ([F(v) if i<4 else F(0) for i,v in enumerate(n)],
            [F(v) if i>=4 else F(0) for i,v in enumerate(n)],
            [F(v)*(2 if i<4 else 1)*x for i,(v,x) in enumerate(zip(n,xi))])


def projection(profile):
    l,r,_,_,_=profile; n=populations(profile)
    xi=(-r,-r,l,l,-r,-r,l,l)
    weighted=[F(v)*(2 if i<4 else 1) for i,v in enumerate(n)]
    xi_norm=dot(weighted,[v*v for v in xi])
    assert xi_norm==3*l*r*(l+r)
    images=[]
    for k in range(5):
        x,y,z,u,w=[F(k==j) for j in range(5)]
        raw=(F(0),x,y,y+z,F(0),u,F(0),w)
        dA=dot(n[:4],raw[:4])/F(l+r)
        dS=dot(n[4:],raw[4:])/F(l+r)
        centered=[v-(dA if i<4 else dS) for i,v in enumerate(raw)]
        t=dot(weighted,[x*v for x,v in zip(xi,centered)])/xi_norm
        image=[v-t*x for v,x in zip(centered,xi)]
        assert all(dot(row,image)==0 for row in constraints(profile))
        images.append(image)
    out=transpose(images)
    assert rank(out)==5 and rank(constraints(profile))==3
    return out


def charge(profile):
    l,r,a,b,s=profile; n=populations(profile)
    f,g=F(3*a-s,3*l),F(3*b+s,3*r)
    delta=(-f,1-f,-g,1-g)*2
    return [F(v)*d*(2 if i<4 else 1) for i,(v,d) in enumerate(zip(n,delta))]


def physical_system(profile,transports):
    p=projection(profile); raw=primary_matrix(transports)
    matrix=matmul(matmul(transpose(p),raw),p)
    rhs=[dot(row,charge(profile)) for row in transpose(p)]
    return matrix,rhs,raw,p


def cp_necessary(profile,Q):
    l,r,a,b,s=profile; c=2*l-r
    return ((2*c*Q-2*r-3*a+s)%(3*l)==0 and
            (c*Q-r-3*b-s)%(3*r)==0)
