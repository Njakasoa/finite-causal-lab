"""Round76 group contracts; historical tools75 are imported read-only."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
from experiments.round62_pure_cube.universal_polynomial import variable
from experiments.round75_construct.curate import coefficients,source_polynomials,digest,physical_zero_faces,simplify_multiplier
ROOT=Path(__file__).resolve().parents[2]
GROUPS={'g188':(188,189),'g190':(190,191,192,193),'g206':(206,207,208,209)}
ANGLE_ORDER={**{i:'a<=b' for i in (190,191,192,193)},**{i:'b<=a' for i in (206,207,208,209)}}
ANGLE_MAP={'a<=b':'a=uv,b=v','b<=a':'a=u,b=uv'}

def audited_reference(index,angle_map,audit_path):
    assert index in ANGLE_ORDER and angle_map==ANGLE_MAP[ANGLE_ORDER[index]]
    audit=json.loads(audit_path.read_text())
    assert audit['status']=='PASS_INDEPENDENT_DUAL_CONTENT_RECONSTRUCTION'
    assert index in audit['indices'] and audit['exact_angular_inverses']
    assert any(r['index']==index and r['ab_order']==0 and r['double_link_union']==196+index%2 for r in audit['rows'])
    return {'path':str(audit_path.resolve().relative_to(ROOT)),
            'sha256':hashlib.sha256(audit_path.read_bytes()).hexdigest(),
            'physical_angle_order':ANGLE_ORDER[index]}

def obligations(group):
    assert group in GROUPS
    remaining=json.loads((ROOT/'experiments/round75/remaining_after.json').read_text())['remaining']
    return [(row['index'],sign) for row in remaining if row['index'] in GROUPS[group] for sign in row['open_signs']]

def transform(poly,angle_map):
    if angle_map=='identity':return poly
    assert angle_map in ('a=u,b=uv','a=uv,b=v')
    replacements=tuple(variable(i) for i in range(4))
    replacements+=((variable(4),variable(4)*variable(5)) if angle_map=='a=u,b=uv' else (variable(4)*variable(5),variable(5)))
    return poly.substitute(replacements)
