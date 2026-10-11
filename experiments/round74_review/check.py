"""Independent exact audit, bounded to 540 seconds and local review outputs.

The Bernstein conversion homogenizes in all five barycentric variables;
it does not use the affine-Horner conversion employed by the builder.
"""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, lcm
from pathlib import Path
import argparse, hashlib, json, signal, time
from .model import Poly,variable,data,incidence,category_margins,physical_card,reconstruct,domain_rows,reduce_rows,equal,dot,raw_from_categories

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
MARGIN=ROOT/'experiments/round74_analytic/margin_certificate.json'
MASS=ROOT/'experiments/round74_construct/certificate.json'


def digest(poly):
    return hashlib.sha256(json.dumps([[list(k),str(v)] for k,v in sorted(poly.terms.items())],separators=(',',':')).encode()).hexdigest()


def rank(matrix):
    if not matrix:
        return 0
    return len(reduce_rows([[F(x) for x in row] for row in matrix],len(matrix[0]))[1])


def solve4(rows):
    table,pivots=reduce_rows([[F(x) for x in row[1:]]+[-F(row[0])] for row in rows],4)
    if len(pivots)!=4:
        return None
    return tuple(table[i][-1] for i in range(4))


def evaluate_row(row,point):
    return row[0]+sum(x*y for x,y in zip(row[1:],point))


def check_geometry(rows,archived):
    """Re-enumerate all vertices and all recursive faces from H inequalities.

    The eight primitive population inequalities bound alpha,rho,p,q.
    A convex polytope is the union of cones from a vertex over facets not
    containing it; applying that statement recursively proves coverage.
    """
    vertices=set()
    for selected in combinations(rows,4):
        point=solve4(selected)
        if point is not None and all(evaluate_row(row,point)>=0 for row in rows):
            vertices.add(point)
    vertices=tuple(sorted(vertices))
    assert vertices==tuple(tuple(map(F,v)) for v in archived['vertices'])
    assert rows==tuple(tuple(map(F,r)) for r in archived['inequalities'])
    @lru_cache(None)
    def dimension(face):
        apex=vertices[face[0]]
        return rank([[x-y for x,y in zip(vertices[i],apex)] for i in face[1:]])
    complete=tuple(range(len(vertices)))
    assert dimension(complete)==archived['dimension']==4
    all_h_faces=[frozenset(i for i,v in enumerate(vertices) if evaluate_row(row,v)==0) for row in rows]
    visited=set()
    @lru_cache(None)
    def pull(face):
        visited.add(face)
        dimension_here=dimension(face)
        if not dimension_here:
            return (face,)
        facets={tuple(sorted(set(face)&hface)) for hface in all_h_faces}
        facets={f for f in facets if f and dimension(f)==dimension_here-1}
        apex=min(face)
        result=set()
        for facet in facets:
            if apex not in facet:
                for simplex in pull(facet):
                    candidate=tuple(sorted((apex,)+simplex))
                    assert len(candidate)==dimension_here+1 and dimension(candidate)==dimension_here
                    result.add(candidate)
        assert result
        return tuple(sorted(result))
    simplices=pull(complete)
    assert simplices==tuple(tuple(s) for s in archived['simplices'])
    facets={tuple(sorted(hface)) for hface in all_h_faces if hface and dimension(tuple(sorted(hface)))==3}
    assert facets=={tuple(face) for face in archived['facets']}
    return vertices,dict(vertices=len(vertices),facets=len(facets),cells=len(simplices),recursive_faces=len(visited),
                         bounded_by_primitive_population_rows=True,coverage='recursive convex cones over all H facets')


def homogeneous_coefficients(poly,vertices,degree,angular):
    """Expand f(sum lambda_i v_i,a,b)*(sum lambda)^(d-profile degree).

    All expansion arithmetic is integral after one positive common scale.
    Divide by the multinomial basis factors only after angular conversion.
    """
    vertex_scale=lcm(*(x.denominator for v in vertices for x in v))
    source_scale=lcm(*(c.denominator for c in poly.terms.values()))
    forms=[tuple(int(v[j]*vertex_scale) for v in vertices) for j in range(4)]+[(1,)*5]
    zero=(0,)*5
    @lru_cache(None)
    def expansion(exponents):
        if not any(exponents):
            return {zero:1}
        axis=next(i for i,n in enumerate(exponents) if n)
        previous=list(exponents);previous[axis]-=1
        out=defaultdict(int)
        for powers,c in expansion(tuple(previous)).items():
            for i,n in enumerate(forms[axis]):
                if n:
                    key=list(powers);key[i]+=1
                    out[tuple(key)]+=c*n
        return {key:c for key,c in out.items() if c}
    homogeneous=defaultdict(int)
    for powers,c in poly.terms.items():
        profile_degree=sum(powers[:4])
        exponents=powers[:4]+(degree-profile_degree,)
        factor=int(c*source_scale)*vertex_scale**(degree-profile_degree)
        for barycentric,coefficient in expansion(exponents).items():
            homogeneous[barycentric+powers[4:]]+=factor*coefficient
    homogeneous={k:c for k,c in homogeneous.items() if c}
    scale=source_scale*vertex_scale**degree
    by_profile=defaultdict(dict)
    for powers,c in homogeneous.items():
        by_profile[powers[:5]][powers[5:]]=c
    angular_scale=[lcm(*(comb(n,i) for i in range(n+1))) for n in angular]
    coefficients={}
    for barycentric,values in by_profile.items():
        multinomial=factorial(degree)
        for n in barycentric:
            multinomial//=factorial(n)
        # Sequential integer division would not always remain integral for
        # arbitrary partitions, so verify the full factorial quotient too.
        divisor=1
        for n in barycentric:
            divisor*=factorial(n)
        assert multinomial==factorial(degree)//divisor
        denominator=scale*multinomial*angular_scale[0]*angular_scale[1]
        for u,v in product(range(angular[0]+1),range(angular[1]+1)):
            total=0
            for (i,j),c in values.items():
                if i<=u and j<=v:
                    total+=c*comb(u,i)*comb(v,j)*(angular_scale[0]//comb(angular[0],i))*(angular_scale[1]//comb(angular[1],j))
            if total:
                coefficients[barycentric[1:]+(u,v)]=F(total,denominator)
    # Exact inverse: angular Bernstein terms back into the homogeneous
    # power representation, independently of the forward summation.
    inverse=defaultdict(F)
    for powers,c in coefficients.items():
        barycentric=(degree-sum(powers[:4]),)+powers[:4]
        u,v=powers[4:]
        multinomial=factorial(degree)
        for n in barycentric:
            multinomial//=factorial(n)
        factor=c*multinomial*comb(angular[0],u)*comb(angular[1],v)
        for i,j in product(range(angular[0]-u+1),range(angular[1]-v+1)):
            inverse[barycentric+(u+i,v+j)]+=factor*((-1)**(i+j))*comb(angular[0]-u,i)*comb(angular[1]-v,j)
    inverse={k:c for k,c in inverse.items() if c}
    assert inverse=={k:F(c,scale) for k,c in homogeneous.items()}
    return coefficients


def zero_faces(coefficients,vertices,degree):
    supports={frozenset(i for i,n in enumerate((degree-sum(k[:4]),)+k[:4]) if n) for k,c in coefficients.items() if c>0}
    zero=[]
    for mask in range(1,32):
        face=frozenset(i for i in range(5) if mask&(1<<i))
        if any(s<=face for s in supports):
            continue
        constraints=[]
        for name,test in (('p',lambda v:v[2]),('q',lambda v:v[3]),('c',lambda v:2*v[3]-v[2]),('h',lambda v:2*v[2]-v[3])):
            if all(test(vertices[i])==0 for i in face):
                constraints.append(name)
        assert constraints,('unexcluded zero profile face',sorted(face))
        zero.append(dict(face=sorted(face),zero_constraints=constraints))
    return zero


def check_margin(document):
    expected={(49,-1),(51,-1),(109,1),(145,-1),(165,-1),(189,-1),(191,-1),(193,-1),(207,-1),(209,-1)}
    assert {(r['index'],r['sign']) for r in document['certificates']}==expected
    assert len(document['certificates'])==10
    source,inventory=data()
    rows=[]
    for item in document['certificates']:
        index,sign=item['index'],item['sign']
        card=physical_card(index)
        assert list(card['context'])==item['context']
        cells=(card['hard'],card['cells'])
        assert [[(kind,list(cell)) for kind,cell in layer] for layer in cells]==[[(kind,cell) for kind,cell in layer] for layer in item['cells']]
        weights=tuple(map(F,item['weights']))
        prices=tuple(tuple(map(F,d)) for d in item['duals'])
        assert len(weights)==14 and all(w>=0 for w in weights)
        total=Poly(0)
        for layer in (1,2):
            assert len(prices[layer-1])==8
            for number,(kind,cell) in enumerate(cells[layer-1]):
                assert sum(p*c for p,c in zip(prices[layer-1],incidence(layer,kind,cell)))==weights[7*(layer-1)+number]
            total+=dot(prices[layer-1],category_margins(layer,sign))
        target=tuple(map(F,item['target']))
        equal(total,Poly(target[0])+sum((target[i+1]*variable(i) for i in range(4)),Poly(0)))
        assert target[:3]==(0,0,0) and target[3]<=0 and target[4]<=0 and any(target[3:])
        completion=None
        e,l=card['pair']
        if (e,l) in ((1,0),(0,1)):
            # Reconstruct the diagonal zero slack from the actual quadratic
            # transport dual rather than assuming the completion formula.
            eh,lh,order=card['context'];j,k=card['fiber'];a,b=variable(4),variable(5)
            t=(2*lh-1)*(j-eh+a*b-e*a-l*b);V=(Poly(1),eh+lh*t-a*b,a,b,t)
            eqs=[list(incidence(2,kind,cell))+[dot(raw_from_categories(2,kind,cell),V)**2] for kind,cell in card['cells']]
            table,pivots=reduce_rows(eqs,8)
            assert len(pivots)==6
            for row in table[6:]:equal(row[-1],0)
            dual=[Poly(0)]*8
            for n,pivot in enumerate(pivots):dual[pivot]=table[n][-1]
            extras=[]
            for n,mark in product(range(3),(0,1)):
                cell=('line',(n,mark))
                if cell in card['cells']:continue
                slack=dot(raw_from_categories(2,*cell),V)**2-dot(incidence(2,*cell),dual)
                diagonal=slack.substitute([variable(i) if i!=5 else variable(4) for i in range(6)])
                if not diagonal.terms:extras.append(cell)
            extra,=extras
            union=set(card['cells'])|{extra}
            double,=[i for i,r in enumerate(source['supports']) if {(kind,tuple(cell)) for kind,cell in r['cells']}==union]
            assert double in (58,59,116,117,167,196,197)
            added=sum(p*c for p,c in zip(prices[1],incidence(2,*extra)))
            assert added>=0 or (index,sign,double,added)==(109,1,116,F(-1))
            completion=dict(cell=extra,additional_weight=str(added),double_link=double,DL65_required=added<0)
        rows.append(dict(index=index,sign=sign,target=list(map(str,target)),diagonal=completion))
    return rows


def check_mass(document,selected):
    rows=[]
    coefficient_slots=positive=faces=0
    all_coefficients=[]
    for case in document['cases']:
        index,sign=case['index'],case['sign']
        if (index,sign) not in selected:continue
        model=reconstruct(index,sign)
        vertices,geometry=check_geometry(domain_rows(model,sign),case['domain'])
        assert len(case['cells'])==geometry['cells']
        assert sorted(tuple(r['simplex']) for r in case['cells'])==sorted(tuple(r) for r in case['domain']['simplices'])
        degree=case['profile_degree'];angular=tuple(case['angular_degrees'])
        cell_rows=[]
        print(json.dumps(dict(event='domain_verified',index=index,sign=sign,**geometry)),flush=True)
        for number,cell in enumerate(case['cells']):
            c,d=F(cell['c']),F(cell['d'])
            if sign==1:assert (c,d)==(0,0)
            polynomial=-model['masses'][(2,'line',(0,0))]+c*model['Ga']+d*model['Gb']
            assert digest(polynomial)==cell['polynomial_sha256']
            assert max(sum(k[:4]) for k in polynomial.terms)<=degree
            assert all(k[4]<=angular[0] and k[5]<=angular[1] for k in polynomial.terms)
            local_vertices=[vertices[i] for i in cell['simplex']]
            coefficients=homogeneous_coefficients(polynomial,local_vertices,degree,angular)
            assert coefficients and all(v>=0 for v in coefficients.values())
            archive=[[list(k),str(v)] for k,v in sorted(coefficients.items())]
            coefficient_hash=hashlib.sha256(json.dumps(archive,separators=(',',':')).encode()).hexdigest()
            assert coefficient_hash==cell['coefficient_sha256']
            slots=comb(degree+4,4)*(angular[0]+1)*(angular[1]+1)
            assert slots==cell['coefficient_slots']
            count=sum(v>0 for v in coefficients.values())
            assert count==cell['positive_coefficients']
            zero=zero_faces(coefficients,local_vertices,degree)
            assert zero==cell['zero_faces']
            coefficient_slots+=slots;positive+=count;faces+=len(zero)
            cell_rows.append(dict(simplex=cell['simplex'],multipliers=[str(c),str(d)],slots=slots,positive=count,
                                  zero_faces=zero,coefficient_sha256=coefficient_hash,minimum_positive=str(min(v for v in coefficients.values() if v>0)),
                                  homogeneous_forward_and_angular_inverse_exact=True))
            all_coefficients.append(dict(index=index,sign=sign,simplex=cell['simplex'],coefficients=archive))
            if number%10==0:
                print(json.dumps(dict(event='cell_verified',index=index,sign=sign,number=number)),flush=True)
        rows.append(dict(index=index,sign=sign,context=list(model['card']['context']),geometry=geometry,cells=cell_rows,
                         degree=degree,angular_degrees=angular,MX72_normals_and_five_stationarity_identities_exact=True,
                         all_eight_category_margin_identities_exact=True,zero_cell_masses_allowed=True,
                         no_energy_matrix_inverse=True,angles_independent=True))
    assert {(r['index'],r['sign']) for r in rows}==set(selected)
    return rows,dict(coefficient_slots=coefficient_slots,positive_coefficients=positive,excluded_zero_faces=faces),all_coefficients


def main():
    ap=argparse.ArgumentParser();ap.add_argument('--mass-only',action='store_true');ap.add_argument('--margin-only',action='store_true');ap.add_argument('--case',nargs=2,type=int,action='append');ap.add_argument('--output',type=Path,default=HERE,help='Output directory for the verification and coefficient archive.');args=ap.parse_args()
    signal.alarm(540);started=time.monotonic()
    args.output.mkdir(parents=True,exist_ok=True)
    selected=[tuple(v) for v in args.case] if args.case else [(144,-1),(144,1),(145,1)]
    margin=json.loads(MARGIN.read_text());mass=json.loads(MASS.read_text())
    output=dict(status='PASS_INDEPENDENT_RATIONAL_REVIEW',scope='necessary conditions under IG/CP/PB and common dual tight columns; no compiled formalization or global closure')
    if not args.mass_only:
        output['marginal_obstructions']=check_margin(margin)
        print(json.dumps(dict(event='ten_marginal_identities_verified')),flush=True)
    if not args.margin_only:
        rows,summary,coefficients=check_mass(mass,selected)
        output['mass_obstructions']=rows;output.update(summary)
        (args.output/'coefficients.json').write_text(json.dumps(coefficients,separators=(',',':'))+'\n')
    output['elapsed_seconds']=time.monotonic()-started
    paths=[MARGIN,MASS,ROOT/'experiments/round51/soft_orders.json',ROOT/'experiments/round64_review/inventory.json',ROOT/'proofs/mixed_full_stationarity_reconstruction.md',ROOT/'proofs/mixed_co_obstructions.md',ROOT/'proofs/double_link_integer_obstruction.md',Path(__file__),HERE/'model.py']
    output['read_dependencies_sha256']={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    name='margin_verification.json' if args.margin_only else 'mass_verification.json' if args.mass_only else 'verification.json'
    (args.output/name).write_text(json.dumps(output,indent=2,default=str)+'\n')
    print(json.dumps(dict(status=output['status'],elapsed_seconds=output['elapsed_seconds'],coefficient_slots=output.get('coefficient_slots'))),flush=True)


if __name__=='__main__':main()
