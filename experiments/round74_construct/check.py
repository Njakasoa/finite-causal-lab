"""Exact replay with direct Bernstein sums, inverse expansion and own coverage.

This verifier imports local model74 and Poly62 only. Domain vertices,
pulling coverage, affine expansion, Bernstein conversion and inverse
conversion are implemented here, independently of discovery primitives.
No floating arithmetic, no root solver and no energy-matrix inverse.
"""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations,product
from math import comb,factorial,lcm
from pathlib import Path
import argparse,hashlib,json,signal,time
from .model import reconstruct,projected_rows

HERE=Path(__file__).resolve().parent


def encoded_hash(items):
    return hashlib.sha256(json.dumps(items,separators=(',',':')).encode()).hexdigest()


def digest(poly):
    return encoded_hash([[list(k),str(v)] for k,v in sorted(poly.terms.items())])


def solve_square(rows,rhs):
    table=[list(map(F,r))+[F(v)] for r,v in zip(rows,rhs)]
    for axis in range(len(rows)):
        pivot=next((i for i in range(axis,len(rows)) if table[i][axis]),None)
        if pivot is None:return None
        table[axis],table[pivot]=table[pivot],table[axis]
        pivot_value=table[axis][axis]
        table[axis]=[v/pivot_value for v in table[axis]]
        for i in range(len(rows)):
            if i==axis:continue
            factor=table[i][axis]
            if factor:table[i]=[x-factor*y for x,y in zip(table[i],table[axis])]
    return tuple(row[-1] for row in table)


def rank(rows):
    table=[list(map(F,row)) for row in rows]
    if not table:return 0
    pivot_row=0
    for axis in range(len(table[0])):
        pivot=next((i for i in range(pivot_row,len(table)) if table[i][axis]),None)
        if pivot is None:continue
        table[pivot_row],table[pivot]=table[pivot],table[pivot_row]
        pivot_value=table[pivot_row][axis]
        table[pivot_row]=[v/pivot_value for v in table[pivot_row]]
        for i in range(pivot_row+1,len(table)):
            factor=table[i][axis]
            if factor:table[i]=[x-factor*y for x,y in zip(table[i],table[pivot_row])]
        pivot_row+=1
        if pivot_row==len(table):break
    return pivot_row


def reconstruct_domain(rows):
    """All vertices of a bounded 4-dimensional H-polytope, then pulling.

    Boundedness follows from the eight population inequalities: each of
    alpha,rho,p,q lies in [0,1]. The complete affine intersection list tests
    every set of four defining hyperplanes. Facets are all zero sets of
    defining inequalities having affine dimension3. Coning from the least
    vertex to facets that omit it gives recursive exact coverage.
    """
    vertices=set()
    for selected in combinations(rows,4):
        candidate=solve_square([r[1:] for r in selected],[-r[0] for r in selected])
        if candidate is not None and all(r[0]+sum(x*y for x,y in zip(r[1:],candidate))>=0 for r in rows):
            vertices.add(candidate)
    vertices=tuple(sorted(vertices));assert vertices
    @lru_cache(None)
    def dimension(face):
        base=vertices[face[0]]
        return rank([[x-y for x,y in zip(vertices[i],base)] for i in face[1:]])
    complete=tuple(range(len(vertices)));assert dimension(complete)==4
    facets=set()
    for r in rows:
        face=tuple(i for i,v in enumerate(vertices) if r[0]+sum(x*y for x,y in zip(r[1:],v))==0)
        if face and dimension(face)==3:facets.add(face)
    @lru_cache(None)
    def cells(face):
        dim=dimension(face)
        if dim==0:return (face,)
        apex=min(face);out=set()
        boundaries=set()
        for facet in facets:
            intersection=tuple(sorted(set(face)&set(facet)))
            if intersection and dimension(intersection)==dim-1:boundaries.add(intersection)
        for boundary in boundaries:
            if apex not in boundary:
                for simplex in cells(boundary):out.add(tuple(sorted((apex,)+simplex)))
        assert out and all(len(s)==dim+1 and dimension(s)==dim for s in out)
        return tuple(sorted(out))
    return {'inequalities':tuple(rows),'vertices':vertices,'dimension':4,
            'facets':tuple(sorted(facets)),'simplices':cells(complete)}


def affine_expand(poly,vertices,degree):
    """Direct cached products of four affine linear forms, in integer units."""
    unit=lcm(*(v.denominator for vertex in vertices for v in vertex))
    source_unit=lcm(*(v.denominator for v in poly.terms.values()))
    forms=[]
    for axis in range(4):
        forms.append((int(vertices[0][axis]*unit),)+tuple(int((vertices[j][axis]-vertices[0][axis])*unit) for j in range(1,5)))
    @lru_cache(None)
    def powers(key):
        if not any(key):return {(0,0,0,0):1}
        axis=next(i for i,v in enumerate(key) if v)
        previous=list(key);previous[axis]-=1
        out={};form=forms[axis]
        for exponent,value in powers(tuple(previous)).items():
            if form[0]:out[exponent]=out.get(exponent,0)+value*form[0]
            for i in range(4):
                if form[i+1]:
                    shifted=list(exponent);shifted[i]+=1;shifted=tuple(shifted)
                    out[shifted]=out.get(shifted,0)+value*form[i+1]
        return {k:v for k,v in out.items() if v}
    out={}
    for key,value in poly.terms.items():
        factor=int(value*source_unit)*unit**(degree-sum(key[:4]))
        for target,coefficient in powers(key[:4]).items():
            exponent=target+key[4:];out[exponent]=out.get(exponent,0)+factor*coefficient
    return {k:v for k,v in out.items() if v},source_unit*unit**degree


@lru_cache(None)
def indices_up_to(degree,length):
    if length==1:return tuple((i,) for i in range(degree+1))
    return tuple((i,)+tail for i in range(degree+1) for tail in indices_up_to(degree-i,length-1))


@lru_cache(None)
def profile_weights(key,degree):
    remaining=degree-sum(key);base=factorial(remaining)
    for n in key:base*=factorial(n)
    out=[]
    for delta in indices_up_to(remaining,4):
        target=tuple(k+d for k,d in zip(key,delta))
        factor=base
        for n,k in zip(target,key):factor*=comb(n,k)
        out.append((target,factor))
    return tuple(out)


@lru_cache(None)
def angular_weights(key,degrees):
    units=tuple(lcm(*(comb(n,k) for k in range(n+1))) for n in degrees)
    out=[]
    for i in range(key[0],degrees[0]+1):
        for j in range(key[1],degrees[1]+1):
            value=comb(i,key[0])*(units[0]//comb(degrees[0],key[0]))
            value*=comb(j,key[1])*(units[1]//comb(degrees[1],key[1]))
            out.append(((i,j),value))
    return tuple(out)


def to_bernstein(power,degree,angles):
    """Direct falling-factorial formula, no staged binomial transform."""
    out={}
    for key,value in power.items():
        for profile,factor in profile_weights(key[:4],degree):
            for angular,afactor in angular_weights(key[4:],angles):
                target=profile+angular
                out[target]=out.get(target,0)+value*factor*afactor
    units=[lcm(*(comb(n,k) for k in range(n+1))) for n in angles]
    return {k:v for k,v in out.items() if v},factorial(degree)*units[0]*units[1]


@lru_cache(None)
def profile_basis(key,degree):
    remaining=degree-sum(key);out=[]
    for delta in indices_up_to(remaining,4):
        denominator=factorial(remaining-sum(delta))
        for v in key:denominator*=factorial(v)
        for v in delta:denominator*=factorial(v)
        factor=factorial(degree)//denominator
        if sum(delta)%2:factor=-factor
        out.append((tuple(k+d for k,d in zip(key,delta)),factor))
    return tuple(out)


@lru_cache(None)
def angular_basis(key,degrees):
    out=[]
    for i in range(degrees[0]-key[0]+1):
        for j in range(degrees[1]-key[1]+1):
            factor=comb(degrees[0],key[0])*comb(degrees[0]-key[0],i)
            factor*=comb(degrees[1],key[1])*comb(degrees[1]-key[1],j)
            if (i+j)%2:factor=-factor
            out.append(((key[0]+i,key[1]+j),factor))
    return tuple(out)


def inverse_bernstein(coefficients,degree,angles):
    out={}
    for key,value in coefficients.items():
        for profile,pfactor in profile_basis(key[:4],degree):
            for angular,afactor in angular_basis(key[4:],angles):
                target=profile+angular
                out[target]=out.get(target,0)+value*pfactor*afactor
    return {k:v for k,v in out.items() if v}


def strict_zero_faces(coefficients,vertices,degree):
    supports=set()
    for key,value in coefficients.items():
        assert value>=0
        if value:
            exponents=(degree-sum(key[:4]),)+key[:4]
            supports.add(frozenset(i for i,n in enumerate(exponents) if n))
    zeros=[]
    for mask in range(1,32):
        face=frozenset(i for i in range(5) if mask>>i&1)
        if any(support<=face for support in supports):continue
        excluded=[]
        for name,test in (('p',lambda v:v[2]),('q',lambda v:v[3]),('c',lambda v:2*v[3]-v[2]),('h',lambda v:2*v[2]-v[3])):
            if all(test(vertices[i])==0 for i in face):excluded.append(name)
        assert excluded,('physical zero face',face)
        zeros.append({'face':sorted(face),'zero_constraints':excluded})
    return zeros


def plain(value):
    return json.loads(json.dumps(value,default=str))


def verify(certificate):
    assert [(r['index'],r['sign']) for r in certificate['cases']]==[(144,-1),(144,1),(145,1)]
    cases=[]
    for case in certificate['cases']:
        index,sign=case['index'],case['sign'];data=reconstruct(index,sign)
        assert data['context']==(0,1,1) and data['circuit']==(1,0,0,0)
        domain=reconstruct_domain(projected_rows(data))
        archived=case['domain']
        for field in ('inequalities','vertices','dimension','simplices'):
            assert plain(domain[field])==archived[field],('domain mismatch',field,index,sign)
        assert sorted(map(tuple,archived['facets']))==list(domain['facets'])
        assert [tuple(r['simplex']) for r in case['cells']]==list(domain['simplices'])
        mass=-next(m['numerator'] for m in data['masses'] if m['name']=='2_line_00')
        sources={'mass':mass,'Ga':data['Ga'],'Gb':data['Gb']}
        assert {name:digest(p) for name,p in sources.items()}==case['source_sha256']
        degree=case['profile_degree'];angles=tuple(case['angular_degrees']);rows=[]
        for number,cell in enumerate(case['cells']):
            c,d=F(cell['c']),F(cell['d']);poly=mass+c*data['Ga']+d*data['Gb']
            assert all(sum(k[:4])<=degree and all(k[i]<=angles[i-4] for i in (4,5)) for k in poly.terms)
            assert digest(poly)==cell['polynomial_sha256']
            vertices=[domain['vertices'][i] for i in cell['simplex']]
            transformed,scale=affine_expand(poly,vertices,degree)
            coefficients,extra=to_bernstein(transformed,degree,angles)
            assert all(value>=0 for value in coefficients.values())
            inverse=inverse_bernstein(coefficients,degree,angles)
            assert inverse=={key:extra*value for key,value in transformed.items()},('inverse failure',index,sign,number)
            zeros=strict_zero_faces(coefficients,vertices,degree);assert zeros==cell['zero_faces']
            encoded=[[list(k),str(F(value,scale*extra))] for k,value in sorted(coefficients.items())]
            assert encoded_hash(encoded)==cell['coefficient_sha256']
            assert len(encoded)==cell['positive_coefficients']
            slots=comb(degree+4,4)*(angles[0]+1)*(angles[1]+1);assert slots==cell['coefficient_slots']
            rows.append({'simplex':cell['simplex'],'c':str(c),'d':str(d),'coefficient_slots':slots,
                         'positive_coefficients':len(encoded),'excluded_zero_faces':len(zeros),
                         'coefficient_sha256':cell['coefficient_sha256'],'inverse_to_power_basis':True})
            print(json.dumps({'event':'verified_cell','index':index,'sign':sign,'cell':number}),flush=True)
        cases.append({'index':index,'sign':sign,'vertices':len(domain['vertices']),
                      'profile_degree':degree,'angular_degrees':angles,'cells':rows})
    for field in ('cells','coefficient_slots','positive_coefficients','excluded_zero_faces'):
        if field=='cells':actual=sum(len(c['cells']) for c in cases)
        else:actual=sum(r[field] for c in cases for r in c['cells'])
        assert certificate[field]==actual
    return cases


def main():
    signal.alarm(540);start=time.monotonic();ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE/'verification.json');a=ap.parse_args()
    certificate=json.loads((HERE/'certificate.json').read_text());cases=verify(certificate)
    out={'status':'PASS_EXACT_UNIFORM_MASS_GRADIENT_REPLAY','cases':cases,
         'cells':certificate['cells'],'coefficient_slots':certificate['coefficient_slots'],
         'positive_coefficients':certificate['positive_coefficients'],'excluded_zero_faces':certificate['excluded_zero_faces'],
         'independent_vertex_enumeration_and_pulling':True,'independent_affine_direct_bernstein_and_inverse':True,
         'shared_local_energy_model':'round74_construct/model.py; Poly62 representation only',
         'independent_external_counterreview_done':False,'elapsed_seconds':time.monotonic()-start,
         'scope':'Necessary-condition exclusion for144-/144+/145+, subject to scientific counterreview. No compiled formalisation or global H0/H1 coverage.'}
    a.output.write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='cases'}),flush=True)

if __name__=='__main__':main()
