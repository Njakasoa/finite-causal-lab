"""Round77 contracts; all historical tools are imported read-only."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
from experiments.round62_pure_cube.universal_polynomial import variable

ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
INDICES=(48,49,51,109,110,111,112,162)
GROUPS={'g48':(48,49,51),'g109':(109,110,111,112),'g162':(162,)}
ANGLE_ORDER={index:'a<=b' for index in INDICES if index not in (48,49)}
DIAGONAL_UNION={51:59,109:116,110:117,111:116,112:117,162:167}
AUDIT=ROOT/'experiments/round76_review/final_auxiliary/exposure_other/exposure_verification.json'

def obligations(group=None):
    remaining=json.loads((ROOT/'experiments/round76/remaining_after.json').read_text())['remaining']
    indices=GROUPS[group] if group is not None else INDICES
    return [(r['index'],sign) for r in remaining if r['index'] in indices for sign in r['open_signs']]

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def audited_reference(index,angle_map):
    assert index in INDICES
    audit=json.loads(AUDIT.read_text())
    assert audit['status']=='PASS_INDEPENDENT_DUAL_CONTENT_RECONSTRUCTION'
    assert index in audit['indices'] and audit['exact_angular_inverses']
    if index in ANGLE_ORDER:
        assert angle_map=='a=uv,b=v'
        assert any(r['index']==index and r['ab_order']==0 and r['double_link_union']==DIAGONAL_UNION[index] for r in audit['rows'])
    else:assert angle_map=='identity'
    return {'path':str(AUDIT.relative_to(ROOT)),'sha256':sha(AUDIT),
            'physical_angle_order':ANGLE_ORDER.get(index,'independent_square')}

def transform(poly,angle_map):
    if angle_map=='identity':return poly
    assert angle_map=='a=uv,b=v'
    return poly.substitute(tuple(variable(i) for i in range(4))+(variable(4)*variable(5),variable(5)))
