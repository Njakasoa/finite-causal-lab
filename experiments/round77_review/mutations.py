"""Targeted corruptions of the independent round77 certificate interface."""
from copy import deepcopy
from fractions import Fraction as F
from pathlib import Path
import argparse,hashlib,json,signal,time,traceback
from . import check,exposure
from .model import ROOT,Poly,variable,reconstruct

HERE=Path(__file__).resolve().parent


def coefficient_digest(cell):
    return hashlib.sha256(json.dumps(cell['coefficients'],separators=(',',':')).encode()).hexdigest()


def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',type=Path,default=HERE)
    ap.add_argument('--certificate',type=Path,action='append',help='Repeat to audit all three certificate groups.')
    args=ap.parse_args()
    signal.alarm(540);started=time.monotonic();args.output.mkdir(parents=True,exist_ok=True)
    paths=args.certificate or [ROOT/'experiments/round77_construct/certificate_g48.json']
    documents=[json.loads(path.read_text()) for path in paths]
    for document in documents:check.expected_cases(document)
    rejected=[]

    def reject(name,action):
        try:action()
        except (AssertionError,ValueError,IndexError,KeyError,StopIteration) as error:
            origin=traceback.extract_tb(error.__traceback__)[-1]
            rejected.append(dict(name=name,error_type=type(error).__name__,
                                 origin=f'{Path(origin.filename).name}:{origin.lineno}',message=str(error)))
        else:raise AssertionError('Accepted corruption: '+name)

    mass=documents[0]
    position=next((i for i,case in enumerate(mass['cases']) if case['cells'][0]['source'].startswith(('1_','2_'))),0)
    selected=tuple(mass['cases'][position][key] for key in ('index','sign'))

    def modified(alter):
        document=dict(mass);document['cases']=list(mass['cases'])
        case=deepcopy(mass['cases'][position]);document['cases'][position]=case
        alter(case)
        return document

    def collapse_angles(case):
        poly=Poly({tuple(k):F(v) for k,v in case['t']})
        replacements=[variable(i) for i in range(6)];replacements[5]=variable(4)
        collapsed=poly.substitute(replacements);assert (collapsed-poly).terms
        case['t']=check.polynomial_archive(collapsed)

    for name,alter in [
        ('wrong_hard_context',lambda c:c['context'].__setitem__(0,1-c['context'][0])),
        ('wrong_soft_circuit',lambda c:c['circuit'].__setitem__(0,1-c['circuit'][0])),
        ('collapse_independent_angles_in_t',collapse_angles),
        ('wrong_mass_or_gradient_source',lambda c:c['cells'][0].__setitem__('source','1_line_10' if c['cells'][0]['source']!='1_line_10' else '2_cube_001')),
        ('missing_profile_simplex',lambda c:c['cells'].pop()),
        ('duplicated_profile_simplex',lambda c:c['cells'][1].__setitem__('simplex',c['cells'][0]['simplex'])),
        ('missing_profile_vertex',lambda c:c['domain']['vertices'].pop()),
        ('changed_profile_inequality',lambda c:c['domain']['inequalities'][0].__setitem__(0,str(F(c['domain']['inequalities'][0][0])+1))),
        ('missing_profile_facet',lambda c:c['domain']['facets'].pop()),
        ('duplicated_profile_facet',lambda c:c['domain']['facets'].append(c['domain']['facets'][0])),
        ('lower_profile_degree',lambda c:c['cells'][0].__setitem__('profile_degree',0)),
        ('lower_angular_degree',lambda c:c['cells'][0].__setitem__('angular_degrees',[0,0])),
        ('wrong_slot_count',lambda c:c['cells'][0].__setitem__('coefficient_slots',c['cells'][0]['coefficient_slots']+1)),
        ('wrong_positive_count',lambda c:c['cells'][0].__setitem__('positive_coefficients',0)),
    ]:
        document=modified(alter)
        reject(name,lambda:check.check_mass(document,[selected]))

    zero_cell=next(i for i,c in enumerate(mass['cases'][position]['cells']) if c['zero_faces'])
    for name,alter in [
        ('false_zero_face_constraint',lambda c:c['cells'][zero_cell]['zero_faces'][0].__setitem__('zero_constraints',['false'])),
        ('omit_zero_profile_face',lambda c:c['cells'][zero_cell]['zero_faces'].pop()),
    ]:
        document=modified(alter)
        reject(name,lambda:check.check_mass(document,[selected]))

    def wrong_population_sign():
        document=modified(lambda c:c.__setitem__('sign',-selected[1]))
        changed=(selected[0],-selected[1])
        document['cases']=[c for i,c in enumerate(document['cases']) if i==position or (c['index'],c['sign'])!=changed]
        check.check_mass(document,[changed])
    reject('wrong_population_sign_with_distinct_cases',wrong_population_sign)

    for name,alter in [
        ('changed_exact_coefficient_with_matching_digest',lambda cell:cell['coefficients'][0].__setitem__(1,str(F(cell['coefficients'][0][1])+F(1,10**30)))),
        ('missing_exact_coefficient_with_matching_digest',lambda cell:cell['coefficients'].pop()),
    ]:
        document=modified(lambda c:alter(c['cells'][0]))
        cell=document['cases'][position]['cells'][0];cell['coefficient_sha256']=coefficient_digest(cell)
        reject(name,lambda:check.check_mass(document,[selected]))

    def wrong_source_with_matching_digest():
        document=modified(lambda c:c['cells'][0].__setitem__('source','1_line_10' if c['cells'][0]['source']!='1_line_10' else '2_cube_001'))
        cell=document['cases'][position]['cells'][0];model=reconstruct(*selected)
        base=check.source_polynomials(model)[cell['source']]
        cell['source_polynomial_sha256']=check.digest(base)
        cell['polynomial_sha256']=check.digest(check.transform_angles(base+F(cell['c'])*model['Ga']+F(cell['d'])*model['Gb'],cell.get('angle_map','identity')))
        check.check_mass(document,[selected])
    reject('wrong_source_with_matching_polynomial_digests',wrong_source_with_matching_digest)

    def flipped_source():
        document=modified(lambda c:None);cell=document['cases'][position]['cells'][0];source=cell['source']
        saved=check.source_polynomials
        def flipped(model):
            sources=saved(model);sources[source]=-sources[source];return sources
        check.source_polynomials=flipped
        try:
            model=reconstruct(*selected);base=flipped(model)[source]
            cell['source_polynomial_sha256']=check.digest(base)
            cell['polynomial_sha256']=check.digest(check.transform_angles(base+F(cell['c'])*model['Ga']+F(cell['d'])*model['Gb'],cell.get('angle_map','identity')))
            check.check_mass(document,[selected])
        finally:check.source_polynomials=saved
    reject('flipped_source_sign_with_matching_polynomial_digests',flipped_source)

    def wrong_multiplier():
        document=modified(lambda c:c['cells'][0].__setitem__('c',str(F(c['cells'][0]['c'])+1)))
        cell=document['cases'][position]['cells'][0];model=reconstruct(*selected)
        poly=check.source_polynomials(model)[cell['source']]+F(cell['c'])*model['Ga']+F(cell['d'])*model['Gb']
        cell['polynomial_sha256']=check.digest(check.transform_angles(poly,cell.get('angle_map','identity')))
        check.check_mass(document,[selected])
    reject('changed_multiplier_with_matching_polynomial_digest',wrong_multiplier)

    for ordinal,mass_document in enumerate(documents):
        document=dict(mass_document);document['cases']=mass_document['cases'][:-1]
        reject(f'missing_signed_obligation_{ordinal}',lambda:check.check_mass(document))
        document=dict(mass_document);document['cases']=mass_document['cases']+[mass_document['cases'][0]]
        reject(f'duplicated_signed_obligation_{ordinal}',lambda:check.check_mass(document))
        for case_position,case in enumerate(mass_document['cases']):
            if case['index'] not in check.ORDERS:continue
            opposite='b<=a' if check.ORDERS[case['index']]=='a<=b' else 'a<=b'
            document=dict(mass_document);document['cases']=list(mass_document['cases'])
            changed=deepcopy(case);changed['physical_angle_order']=opposite;document['cases'][case_position]=changed
            reject(f'reverse_physical_angle_order_{ordinal}',lambda:check.check_mass(document,[(case['index'],case['sign'])]))
            changed['physical_angle_order']=check.ORDERS[case['index']]
            changed['diagonal_double_link_union']=check.DIAGONAL_UNIONS[case['index']]+1
            reject(f'wrong_certificate_diagonal_union_{ordinal}',lambda:check.check_mass(document,[(case['index'],case['sign'])]))
            break
        triangles=[(i,n) for i,case in enumerate(mass_document['cases']) for n,cell in enumerate(case['cells']) if cell.get('angle_map','identity')!='identity']
        gradient_triangles=[(i,n) for i,n in triangles if mass_document['cases'][i]['cells'][n]['source'] in ('Ga','Gb','-Ga','-Gb') or F(mass_document['cases'][i]['cells'][n]['c']) or F(mass_document['cases'][i]['cells'][n]['d'])]
        triangle=next(iter(gradient_triangles or triangles),None)
        if triangle is None:continue
        triangle_position,number=triangle;triangle_case=mass_document['cases'][triangle_position]
        triangle_selected=triangle_case['index'],triangle_case['sign']
        def altered_triangle(alter):
            document=dict(mass_document);document['cases']=list(mass_document['cases'])
            changed=deepcopy(triangle_case);document['cases'][triangle_position]=changed
            alter(changed['cells'][number]);return document
        def omit_triangle():
            document=altered_triangle(lambda cell:cell.__setitem__('angle_map','identity'))
            cell=document['cases'][triangle_position]['cells'][number];model=reconstruct(*triangle_selected)
            cell['polynomial_sha256']=check.digest(check.source_polynomials(model)[cell['source']]+F(cell['c'])*model['Ga']+F(cell['d'])*model['Gb'])
            check.check_mass(document,[triangle_selected])
        reject(f'omit_triangle_map_with_matching_digest_{ordinal}',omit_triangle)
        document=altered_triangle(lambda cell:cell.__setitem__('angle_map','a=u,b=uv' if cell['angle_map']=='a=uv,b=v' else 'a=uv,b=v'))
        reject(f'reverse_triangle_orientation_{ordinal}',lambda:check.check_mass(document,[triangle_selected]))
        def chain_rule_gradients():
            document=altered_triangle(lambda cell:None);cell=document['cases'][triangle_position]['cells'][number]
            model=reconstruct(*triangle_selected);angle_map=cell['angle_map']
            A=check.transform_angles(model['A'],angle_map);B=check.transform_angles(model['B'],angle_map)
            ga=2*B.derivative(4)*A-B*A.derivative(4);gb=2*B.derivative(5)*A-B*A.derivative(5)
            if cell['source'] in ('Ga','Gb','-Ga','-Gb'):
                base={'Ga':ga,'Gb':gb,'-Ga':-ga,'-Gb':-gb}[cell['source']]
            else:base=check.transform_angles(check.source_polynomials(model)[cell['source']],angle_map)
            wrong=base+F(cell['c'])*ga+F(cell['d'])*gb
            correct=check.transform_angles(check.source_polynomials(model)[cell['source']]+F(cell['c'])*model['Ga']+F(cell['d'])*model['Gb'],angle_map)
            if not (wrong-correct).terms:raise RuntimeError('Choose a triangle carrying an angular gradient.')
            cell['polynomial_sha256']=check.digest(wrong)
            check.check_mass(document,[triangle_selected])
        if gradient_triangles:
            reject(f'replace_original_gradients_by_chain_rule_gradients_{ordinal}',chain_rule_gradients)

    physical_vertices=[(F(1,2),F(1,2),F(1,10),F(1,10))]*5
    reject('unexcluded_physical_zero_face',lambda:check.zero_faces({},physical_vertices,7))
    def wrong_common_dual():
        saved=exposure.reduce_rows
        def corrupted(matrix,width):
            table,pivots=saved(matrix,width)
            if width==8:table[0][-1]+=1
            return table,pivots
        exposure.reduce_rows=corrupted
        try:exposure.check_exposure((51,))
        finally:exposure.reduce_rows=saved
    reject('changed_common_dual_category_price',wrong_common_dual)
    dual_rows=exposure.check_exposure();exposure.validate_exposure(dual_rows,exposure.TARGETS)
    altered=deepcopy(dual_rows);altered[0]['missing_slacks_independent_of_dual_gauge']=False
    reject('allow_dual_gauge_to_change_missing_slacks',lambda:exposure.validate_exposure(altered,exposure.TARGETS))
    for index in (51,109,110,111,112,162):
        position=next(i for i,r in enumerate(dual_rows) if (r['index'],r['layer'],r['ab_order'])==(index,2,0))
        for name,alter in [
            ('omit_angular_diagonal_domain',lambda rows:rows.pop(position)),
            ('silently_discard_additional_diagonal_mass',lambda rows:rows[position].__setitem__('zero_missing_columns',[])),
            ('wrong_diagonal_double_link_union',lambda rows:rows[position].__setitem__('double_link_union',999)),
            ('claim_diagonal_without_DL65',lambda rows:rows[position].__setitem__('DL65_required',False)),
            ('omit_opposite_order_dual_obstruction',lambda rows:rows[position].__setitem__('opposite_order_negative_slack_witnesses',[])),
        ]:
            altered=deepcopy(dual_rows);alter(altered)
            reject(f'{name}_{index}',lambda:exposure.validate_exposure(altered,exposure.TARGETS))

    output=dict(status='PASS_REJECTED_CERTIFICATE_CORRUPTIONS',rejected=rejected,
                count=len(rejected),certificate_groups=[d['group'] for d in documents],elapsed_seconds=time.monotonic()-started)
    dependencies=[Path(__file__),HERE/'model.py',HERE/'check.py',HERE/'exposure.py',*paths,
                  ROOT/'experiments/round51/soft_orders.json',ROOT/'experiments/round64_review/inventory.json',
                  ROOT/'experiments/round62_pure_cube/universal_polynomial.py',ROOT/'proofs/mixed_full_stationarity_reconstruction.md',
                  ROOT/'proofs/double_link_integer_obstruction.md']
    output['read_dependencies_sha256']={str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in dependencies}
    (args.output/'mutation_verification.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,sort_keys=True))


if __name__=='__main__':main()
