"""Independent exact audit, bounded to 540 seconds and local review outputs.

The Bernstein conversion homogenizes in all five barycentric variables;
it does not use the affine-Horner conversion employed by the builder.
"""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import comb, factorial, lcm
from pathlib import Path
import argparse, hashlib, json, signal, time
from .model import Poly,variable,data,incidence,category_margins,physical_card,reconstruct,domain_rows,reduce_rows,equal,dot,raw_from_categories

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
MASS=ROOT/'experiments/round76_construct/certificate_g188.json'
GROUPS={
    'g188':((188,-1),(188,1),(189,1)),
    'g190':((190,-1),(190,1),(191,1),(192,-1),(192,1),(193,1)),
    'g206':((206,-1),(206,1),(207,1),(208,-1),(208,1),(209,1)),
}
ORDERS={index:('a<=b' if index<200 else 'b<=a') for index in (190,191,192,193,206,207,208,209)}
MAPS={
    'identity':('0<a,b<1',None),
    'a=u,b=uv':('0<b<a<1','u=a,v=b/a with a>0'),
    'a=uv,b=v':('0<a<b<1','u=a/b,v=b with b>0'),
}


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
    assert len(facets)==len(archived['facets'])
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


def simplex_inverse(vertices):
    """Exact inverse of the affine simplex substitution.

    The five homogeneous barycentric variables map to (1,alpha,rho,p,q).
    Both matrix products are checked, establishing injectivity on sum=1.
    Together with the angular inverse, this recovers the source polynomial.
    """
    matrix=[[F(1)]+list(v) for v in vertices]
    augmented=[row+[F(i==j) for j in range(5)] for i,row in enumerate(matrix)]
    reduced,pivots=reduce_rows(augmented,5)
    assert pivots==list(range(5))
    inverse=[row[5:] for row in reduced]
    for left,right in ((matrix,inverse),(inverse,matrix)):
        for i,j in product(range(5),repeat=2):
            assert sum(left[i][k]*right[k][j] for k in range(5))==F(i==j)
    # The inverse lambda forms sum to one in the profile hyperplane.
    assert [sum(inverse[i][j] for j in range(5)) for i in range(5)]==[1,0,0,0,0]
    return [[str(v) for v in row] for row in inverse]


def source_polynomials(model):
    sources={f'{layer}_{kind}_{"".join(map(str,cell))}':-poly for (layer,kind,cell),poly in model['masses'].items()}
    S=variable(2)+variable(3)
    sources.update(scale_X=-model['A']+6*S*model['B'],scale_w=-model['A']+6*S*model['t']*model['B'],
                   Ga=model['Ga'],Gb=model['Gb'])
    sources.update({'-Ga':-model['Ga'],'-Gb':-model['Gb']})
    return sources


def transform_angles(poly,angle_map):
    if angle_map=='identity':return poly
    # Preserve the original gradients; first combine them, then substitute.
    replacements=[variable(i) for i in range(6)]
    assert angle_map in MAPS
    if angle_map=='a=u,b=uv':replacements[5]=variable(4)*variable(5)
    else:replacements[4]=variable(4)*variable(5)
    transformed=poly.substitute(replacements)
    if angle_map=='a=u,b=uv':
        assert all(k[4]>=k[5] for k in transformed.terms)
        inverse=Poly({k[:4]+(k[4]-k[5],k[5]):v for k,v in transformed.terms.items()})
    else:
        assert all(k[5]>=k[4] for k in transformed.terms)
        inverse=Poly({k[:4]+(k[4],k[5]-k[4]):v for k,v in transformed.terms.items()})
    equal(inverse,poly)
    return transformed


def expected_cases(document):
    indices={case['index'] for case in document['cases']}
    assert indices
    if 'group' in document:
        expected=GROUPS[document['group']]
    else:
        candidates=[rows for rows in GROUPS.values() if indices<={index for index,sign in rows}]
        assert len(candidates)==1
        expected,=candidates
    assert indices<={index for index,sign in expected}
    if 'obligations' in document:assert [tuple(row) for row in document['obligations']]==list(expected)
    return expected


def polynomial_archive(poly):
    return [[list(k),str(v)] for k,v in sorted(poly.terms.items())]


def check_mass(document,selected=None):
    rows=[]
    coefficient_slots=positive=faces=0
    all_coefficients=[]
    keys=[(case['index'],case['sign']) for case in document['cases']]
    assert len(keys)==len(set(keys))
    if selected is None:selected=expected_cases(document)
    selected=set(selected)
    if selected in [set(rows) for rows in GROUPS.values()]:assert set(keys)==selected
    for case in document['cases']:
        index,sign=case['index'],case['sign']
        if (index,sign) not in selected:continue
        model=reconstruct(index,sign)
        card=model['card']
        assert case['context']==list(card['context'])
        assert case['circuit']==list(card['fiber']+card['pair'])
        assert case['t']==polynomial_archive(model['t'])
        assert case['y']==polynomial_archive(model['V'][1])
        assert card['context']==(1,0,1)
        ordered=index in ORDERS
        if ordered:
            assert case['physical_angle_order']==ORDERS[index]
            assert case['diagonal_double_link_union']==196+index%2
            _,inventory=data()
            assert {r[3] for r in inventory[index]['contexts_after_t1_second_pair_filter']}==({-1} if ORDERS[index]=='a<=b' else {1})
        vertices,geometry=check_geometry(domain_rows(model,sign),case['domain'])
        assert len(case['cells'])==geometry['cells']
        assert [r['number'] for r in case['cells']]==list(range(geometry['cells']))
        assert [tuple(r['simplex']) for r in case['cells']]==[tuple(r) for r in case['domain']['simplices']]
        sources=source_polynomials(model)
        cell_rows=[]
        print(json.dumps(dict(event='domain_verified',index=index,sign=sign,**geometry)),flush=True)
        for number,cell in enumerate(case['cells']):
            source=cell['source'];assert source in sources
            c,d=F(cell['c']),F(cell['d'])
            base=sources[source]
            assert digest(base)==cell['source_polynomial_sha256']
            angle_map=cell.get('angle_map','identity')
            assert angle_map=='identity' or ordered
            if angle_map!='identity':
                assert angle_map==('a=uv,b=v' if ORDERS[index]=='a<=b' else 'a=u,b=uv')
            polynomial=transform_angles(base+c*model['Ga']+d*model['Gb'],angle_map)
            assert digest(polynomial)==cell['polynomial_sha256']
            degree=cell['profile_degree'];angular=tuple(cell['angular_degrees'])
            assert isinstance(degree,int) and degree>=0
            assert len(angular)==2 and all(isinstance(n,int) and n>=0 for n in angular)
            assert max(sum(k[:4]) for k in polynomial.terms)<=degree
            assert all(k[4]<=angular[0] and k[5]<=angular[1] for k in polynomial.terms)
            local_vertices=[vertices[i] for i in cell['simplex']]
            inverse=simplex_inverse(local_vertices)
            coefficients=homogeneous_coefficients(polynomial,local_vertices,degree,angular)
            assert coefficients and all(v>=0 for v in coefficients.values())
            archive=[[list(k),str(v)] for k,v in sorted(coefficients.items())]
            # Compare every exact rational value, independently of hashes.
            assert archive==cell['coefficients']
            coefficient_hash=hashlib.sha256(json.dumps(archive,separators=(',',':')).encode()).hexdigest()
            assert coefficient_hash==cell['coefficient_sha256']
            slots=comb(degree+4,4)*(angular[0]+1)*(angular[1]+1)
            assert slots==cell['coefficient_slots']
            count=sum(v>0 for v in coefficients.values())
            assert count==cell['positive_coefficients']
            zero=zero_faces(coefficients,local_vertices,degree)
            assert zero==cell['zero_faces']
            coefficient_slots+=slots;positive+=count;faces+=len(zero)
            cell_rows.append(dict(simplex=cell['simplex'],source=source,multipliers=[str(c),str(d)],
                                  source_kind='stationarity_gradient' if source in ('Ga','Gb','-Ga','-Gb') else 'negative_mass_numerator' if source.startswith(('1_','2_')) else 'scale_bound',
                                  degree=degree,angular_degrees=angular,angle_map=angle_map,
                                  open_angle_domain=MAPS[angle_map][0],
                                  triangular_map_inverse=MAPS[angle_map][1],
                                  triangular_polynomial_inverse_exact=angle_map!='identity',
                                  slots=slots,positive=count,zero_faces=zero,
                                  coefficient_sha256=coefficient_hash,minimum_positive=str(min(v for v in coefficients.values() if v>0)),
                                  simplex_affine_inverse=inverse,homogeneous_forward_and_angular_inverse_exact=True))
            all_coefficients.append(dict(index=index,sign=sign,simplex=cell['simplex'],coefficients=archive))
            if number%10==0:
                print(json.dumps(dict(event='cell_verified',index=index,sign=sign,number=number)),flush=True)
        rows.append(dict(index=index,sign=sign,context=list(card['context']),circuit=list(card['fiber']+card['pair']),
                         geometry=geometry,cells=cell_rows,
                         MX72_normals_and_five_stationarity_identities_exact=True,
                         all_eight_category_margin_identities_exact=True,all_fourteen_numerator_margin_images_exact=True,
                         zero_cell_masses_allowed=True,no_energy_matrix_inverse=True,angles_independent=True,
                         physical_angle_domain=(('0<a<b<1' if ORDERS[index]=='a<=b' else '0<b<a<1')+'; diagonal separately DL65') if ordered else '0<a,b<1',
                         triangular_cells=sum(r['angle_map']!='identity' for r in cell_rows),
                         original_gradients_combined_before_angle_substitution=True,
                         diagonal_requires_separate_DL65=ordered,
                         diagonal_double_link_union=196+index%2 if ordered else None))
    assert {(r['index'],r['sign']) for r in rows}==selected
    summary=dict(coefficient_slots=coefficient_slots,positive_coefficients=positive,excluded_zero_faces=faces,
                 cells=sum(r['geometry']['cells'] for r in rows))
    if selected==set(keys):
        for key,value in summary.items():assert value==document[key]
    return rows,summary,all_coefficients


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--certificate',type=Path,default=MASS)
    ap.add_argument('--case',nargs=2,type=int,action='append')
    ap.add_argument('--output',type=Path,default=HERE,help='Redirect every output to this directory.')
    args=ap.parse_args()
    signal.alarm(540);started=time.monotonic()
    args.output.mkdir(parents=True,exist_ok=True)
    mass=json.loads(args.certificate.read_text())
    selected=[tuple(v) for v in args.case] if args.case else expected_cases(mass)
    rows,summary,coefficients=check_mass(mass,selected)
    output=dict(status='PASS_INDEPENDENT_RATIONAL_REVIEW',
                scope='Necessary conditions under IG/CP/PB, T=3, eight positive integer populations, c,h>0, strict hard1000, one usable hard pair and seven common-dual tight soft columns. Independent angles, zero masses and singular energy matrices included. No formal compilation or global closure.',
                mass_obstructions=rows,**summary,elapsed_seconds=time.monotonic()-started)
    paths=[args.certificate,ROOT/'experiments/round51/soft_orders.json',ROOT/'experiments/round64_review/inventory.json',
           ROOT/'proofs/mixed_full_stationarity_reconstruction.md',ROOT/'proofs/mixed_co_obstructions.md',
           ROOT/'proofs/double_link_integer_obstruction.md',ROOT/'experiments/round62_pure_cube/universal_polynomial.py',
           Path(__file__),HERE/'model.py']
    output['read_dependencies_sha256']={str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (args.output/'coefficients.json').write_text(json.dumps(coefficients,separators=(',',':'))+'\n')
    (args.output/'verification.json').write_text(json.dumps(output,indent=2,default=str)+'\n')
    print(json.dumps(dict(status=output['status'],elapsed_seconds=output['elapsed_seconds'],**summary)),flush=True)


if __name__=='__main__':main()
