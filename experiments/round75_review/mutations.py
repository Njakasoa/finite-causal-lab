"""Targeted corruptions of the independent round75 certificate interface."""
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
    ap=argparse.ArgumentParser();ap.add_argument('--output',type=Path,default=HERE)
    ap.add_argument('--certificate',type=Path,default=check.MASS)
    ap.add_argument('--family-certificate',type=Path,default=ROOT/'experiments/round75_construct/certificate_126_129.json');args=ap.parse_args()
    signal.alarm(540);started=time.monotonic();args.output.mkdir(parents=True,exist_ok=True)
    mass=json.loads(args.certificate.read_text());rejected=[]
    selected=(216,1)
    position=next(i for i,c in enumerate(mass['cases']) if (c['index'],c['sign'])==selected)

    def reject(name,action):
        try:action()
        except (AssertionError,ValueError,IndexError,KeyError,StopIteration) as error:
            origin=traceback.extract_tb(error.__traceback__)[-1]
            rejected.append(dict(name=name,error_type=type(error).__name__,
                                 origin=f'{Path(origin.filename).name}:{origin.lineno}',message=str(error)))
        else:raise AssertionError('Accepted corruption: '+name)

    def modified(alter):
        document=dict(mass);document['cases']=list(mass['cases'])
        case=deepcopy(mass['cases'][position]);document['cases'][position]=case
        alter(case)
        return document

    for name,alter in [
        ('wrong_hard_context',lambda c:c['context'].__setitem__(0,0)),
        ('wrong_soft_circuit',lambda c:c['circuit'].__setitem__(1,1)),
        ('collapse_independent_angles_in_t',lambda c:c['t'][0][0].__setitem__(5,0)),
        ('wrong_mass_layer_or_cell',lambda c:c['cells'][0].__setitem__('source','2_line_21')),
        ('missing_profile_simplex',lambda c:c['cells'].pop()),
        ('duplicated_profile_simplex',lambda c:c['cells'][1].__setitem__('simplex',c['cells'][0]['simplex'])),
        ('missing_profile_vertex',lambda c:c['domain']['vertices'].pop()),
        ('changed_profile_inequality',lambda c:c['domain']['inequalities'][0].__setitem__(0,'0')),
        ('missing_profile_facet',lambda c:c['domain']['facets'].pop()),
        ('duplicated_profile_facet',lambda c:c['domain']['facets'].append(c['domain']['facets'][0])),
        ('lower_profile_degree',lambda c:c['cells'][0].__setitem__('profile_degree',6)),
        ('lower_angular_degree',lambda c:c['cells'][0].__setitem__('angular_degrees',[1,2])),
        ('wrong_slot_count',lambda c:c['cells'][0].__setitem__('coefficient_slots',2971)),
        ('wrong_positive_count',lambda c:c['cells'][0].__setitem__('positive_coefficients',0)),
        ('false_zero_face_constraint',lambda c:c['cells'][0]['zero_faces'][0].__setitem__('zero_constraints',['false'])),
        ('omit_zero_face',lambda c:c['cells'][0]['zero_faces'].pop()),
    ]:
        document=modified(alter)
        reject(name,lambda:check.check_mass(document,[selected]))

    def wrong_population_sign():
        document=modified(lambda c:c.__setitem__('sign',-1))
        document['cases']=[c for i,c in enumerate(document['cases']) if i==position or (c['index'],c['sign'])!=(216,-1)]
        check.check_mass(document,[(216,-1)])
    reject('wrong_population_sign_with_distinct_cases',wrong_population_sign)

    for name,alter in [
        ('changed_exact_coefficient_with_matching_digest',lambda cell:cell['coefficients'][0].__setitem__(1,str(F(cell['coefficients'][0][1])+F(1,10**30)))),
        ('missing_exact_coefficient_with_matching_digest',lambda cell:cell['coefficients'].pop()),
    ]:
        document=modified(lambda c:alter(c['cells'][0]))
        cell=document['cases'][position]['cells'][0];cell['coefficient_sha256']=coefficient_digest(cell)
        reject(name,lambda:check.check_mass(document,[selected]))

    def wrong_mass_source_with_matching_digest():
        document=modified(lambda c:c['cells'][0].__setitem__('source','2_line_00'))
        cell=document['cases'][position]['cells'][0]
        poly=check.source_polynomials(reconstruct(*selected))[cell['source']]
        cell['source_polynomial_sha256']=cell['polynomial_sha256']=check.digest(poly)
        check.check_mass(document,[selected])
    reject('wrong_mass_source_with_matching_polynomial_digest',wrong_mass_source_with_matching_digest)

    def wrong_numerator_sign():
        document=modified(lambda c:None)
        cell=document['cases'][position]['cells'][0];source=cell['source']
        saved=check.source_polynomials
        def flipped(model):
            sources=saved(model);sources[source]=-sources[source];return sources
        check.source_polynomials=flipped
        try:
            poly=flipped(reconstruct(*selected))[source]
            cell['source_polynomial_sha256']=cell['polynomial_sha256']=check.digest(poly)
            check.check_mass(document,[selected])
        finally:check.source_polynomials=saved
    reject('flipped_numerator_sign_with_matching_polynomial_digest',wrong_numerator_sign)

    def wrong_multiplier():
        document=modified(lambda c:c['cells'][0].__setitem__('c','1'))
        cell=document['cases'][position]['cells'][0];model=reconstruct(*selected)
        cell['polynomial_sha256']=check.digest(check.source_polynomials(model)[cell['source']]+model['Ga'])
        check.check_mass(document,[selected])
    reject('changed_multiplier_with_matching_polynomial_digest',wrong_multiplier)

    document=dict(mass);document['cases']=mass['cases'][:-1]
    reject('missing_signed_obligation',lambda:check.check_mass(document))
    document=dict(mass);document['cases']=mass['cases']+[mass['cases'][0]]
    reject('duplicated_signed_obligation',lambda:check.check_mass(document))

    physical_vertices=[(F(1,2),F(1,2),F(1,10),F(1,10))]*5
    reject('unexcluded_physical_zero_face',lambda:check.zero_faces({},physical_vertices,7))

    def wrong_common_dual():
        saved=exposure.reduce_rows
        def corrupted(matrix,width):
            table,pivots=saved(matrix,width)
            if width==8:table[0][-1]+=1
            return table,pivots
        exposure.reduce_rows=corrupted
        try:exposure.check_exposure((216,))
        finally:exposure.reduce_rows=saved
    reject('changed_common_dual_category_price',wrong_common_dual)

    family=json.loads(args.family_certificate.read_text())
    family_selected=(127,-1)
    family_position=next(i for i,c in enumerate(family['cases']) if (c['index'],c['sign'])==family_selected)

    def modified_family(alter):
        document=dict(family);document['cases']=list(family['cases'])
        case=deepcopy(family['cases'][family_position]);document['cases'][family_position]=case
        alter(case)
        return document

    document=modified_family(lambda c:c.__setitem__('physical_angle_order','a<=b'))
    reject('reverse_physical_angle_order',lambda:check.check_mass(document,[family_selected]))

    def omit_triangle_map():
        document=modified_family(lambda c:c['cells'][0].__setitem__('angle_map','identity'))
        cell=document['cases'][family_position]['cells'][0];model=reconstruct(*family_selected)
        original=check.source_polynomials(model)[cell['source']]+F(cell['c'])*model['Ga']+F(cell['d'])*model['Gb']
        cell['polynomial_sha256']=check.digest(original)
        check.check_mass(document,[family_selected])
    reject('omit_triangle_map_with_matching_polynomial_digest',omit_triangle_map)

    document=modified_family(lambda c:c['cells'][0].__setitem__('angle_map','a=v,b=uv'))
    reject('reverse_triangle_coordinate_map',lambda:check.check_mass(document,[family_selected]))

    def use_chain_rule_gradients():
        document=modified_family(lambda c:None);cell=document['cases'][family_position]['cells'][0]
        model=reconstruct(*family_selected);c,d=F(cell['c']),F(cell['d']);angle_map=cell['angle_map']
        A=check.transform_angles(model['A'],angle_map);B=check.transform_angles(model['B'],angle_map)
        base=check.transform_angles(check.source_polynomials(model)[cell['source']],angle_map)
        wrong=base+c*(2*B.derivative(4)*A-B*A.derivative(4))+d*(2*B.derivative(5)*A-B*A.derivative(5))
        correct=check.transform_angles(check.source_polynomials(model)[cell['source']]+c*model['Ga']+d*model['Gb'],angle_map)
        if not (wrong-correct).terms:raise RuntimeError('Mutation requires distinct original and chain-rule gradients.')
        cell['polynomial_sha256']=check.digest(wrong)
        check.check_mass(document,[family_selected])
    reject('replace_original_gradients_by_chain_rule_gradients',use_chain_rule_gradients)

    document=dict(family);document['cases']=family['cases'][:-1]
    reject('missing_signed_family_obligation',lambda:check.check_mass(document))

    dual_rows=exposure.check_exposure((126,127,128,129,216,217))
    exposure.validate_exposure(dual_rows,(126,127,128,129,216,217))
    diagonal_position=next(i for i,r in enumerate(dual_rows) if (r['index'],r['layer'],r['ab_order'])==(126,2,0))
    for name,alter in [
        ('omit_angular_diagonal_domain',lambda rows:rows.pop(diagonal_position)),
        ('silently_discard_additional_diagonal_mass',lambda rows:rows[diagonal_position].__setitem__('zero_missing_columns',[])),
        ('wrong_diagonal_double_link_union',lambda rows:rows[diagonal_position].__setitem__('double_link_union',117)),
        ('claim_diagonal_without_DL65',lambda rows:rows[diagonal_position].__setitem__('DL65_required',False)),
        ('omit_opposite_order_dual_obstruction',lambda rows:rows[diagonal_position].__setitem__('opposite_order_negative_slack_witnesses',[])),
    ]:
        altered=deepcopy(dual_rows);alter(altered)
        reject(name,lambda:exposure.validate_exposure(altered,(126,127,128,129,216,217)))

    output=dict(status='PASS_REJECTED_CERTIFICATE_CORRUPTIONS',rejected=rejected,
                count=len(rejected),elapsed_seconds=time.monotonic()-started)
    paths=[Path(__file__),HERE/'model.py',HERE/'check.py',HERE/'exposure.py',args.certificate,args.family_certificate,
           ROOT/'experiments/round51/soft_orders.json',ROOT/'experiments/round64_review/inventory.json',
           ROOT/'experiments/round62_pure_cube/universal_polynomial.py',ROOT/'proofs/mixed_full_stationarity_reconstruction.md',
           ROOT/'proofs/double_link_integer_obstruction.md']
    output['read_dependencies_sha256']={str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p):hashlib.sha256(p.read_bytes()).hexdigest() for p in paths}
    (args.output/'mutation_verification.json').write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps(output,sort_keys=True))


if __name__=='__main__':main()
