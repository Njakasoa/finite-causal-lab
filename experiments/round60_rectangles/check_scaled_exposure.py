"""An exposed CP layer outside both planes, even with bounded positive contrasts.
No energy stationarity is asserted.
"""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import product
import json
import argparse

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / 'experiments/round29_canonical/certificate.json'

def dot(a, b):
    return sum(x*y for x, y in zip(a, b))

def rank(rows):
    a = [[F(v) for v in row] for row in rows]
    r = 0
    for j in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][j]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][j]
        a[r] = [v/scale for v in a[r]]
        for i in range(len(a)):
            if i != r:
                scale = a[i][j]
                a[i] = [u-scale*v for u,v in zip(a[i],a[r])]
        r += 1
    return r


def verify():
    d = json.loads(SOURCE.read_text())['obstruction']
    cols = d['columns']
    expected = [a+b for a in product(range(3), repeat=4) if sum(a)==2
                for b in product(range(2), repeat=4) if sum(b)==1
                and a[2]+a[3]+b[2]+b[3]==1]
    assert len(cols)==14 and set(map(tuple, cols))==set(expected)
    h = [F(x)/8 for x in d['projected_potential']]
    dual = [F(x)/64 for x in d['projected_dual']]
    weights = list(map(F, d['positive_weights']))
    margins = list(map(F, d['margins']))
    assert all(v >= 0 for v in weights)
    assert [sum(w*c[i] for w,c in zip(weights, cols)) for i in range(8)]==margins
    n = [4,1,1,3,3,2,2,2]
    K = [n[i]*(2 if i<4 else 1) for i in range(8)]
    assert margins==[F(K[i])*(F(4,5) if i%4<2 else F(1,2)) for i in range(8)]
    for off in (0,4):
        assert dot(n[off:off+4], h[off:off+4])==0
    assert sum(K[i]*h[i]*(-4 if i%4<2 else 5) for i in range(8))==0
    slacks=[dot(c,h)**2-dot(c,dual) for c in cols]
    assert slacks==[F(s)/64 for s in d['slacks']]
    assert all(s>=0 for s in slacks)
    assert all((s==0)==(w>0) for s,w in zip(slacks,weights))
    contrasts=[h[i+1]-h[i] for i in (0,2,4,6)]
    assert contrasts==[F(1,2),F(1,8),F(1,4),F(3,8)]
    assert all(0<v<=F(1,2) for v in contrasts)
    x,z,u,w=contrasts
    y=h[2]-h[0]-h[6]+h[4];Y=y-x+u+z-w
    assert y==F(-1,16) and Y==F(-9,16)
    support = [i for i, w in enumerate(weights) if w]
    assert len(support) == 7
    assert rank([[cols[j][i] for j in support] for i in range(8)]) == 6
    direction = list(map(F, d['direction']))
    assert any(direction) and all(direction[j] == 0 for j in range(14) if j not in support)
    assert all(sum(direction[j]*cols[j][i] for j in range(14)) == 0 for i in range(8))
    lower = max(-weights[j]/direction[j] for j in support if direction[j] > 0)
    upper = min(-weights[j]/direction[j] for j in support if direction[j] < 0)
    assert (lower, upper) == (F(-1,5), F(1,5))
    conditional_differences = []
    for t in (lower, upper):
        beta = [w+t*v for w,v in zip(weights,direction)]
        assert min(beta) >= 0
        means = [sum(b*c[i]*(dot(c,h)-h[i]) for b,c in zip(beta,cols))/margins[i]
                 for i in (0,1)]
        conditional_differences.append(means[1]-means[0])
    assert conditional_differences == [F(-151,512), F(-157,512)]
    # Affine dependence on t gives the same upper bound on the whole segment.
    # At any full energy optimum, the other layer has R1-R0 <= 0 by
    # transport exchange optimality. With 2*(h_AL1-h_AL0)=1, stationarity
    # would require 0 = (4/5)*(R1-R0)_1 + (1/5)*(R1-R0)_2, impossible.
    residual_lower_bound = -F(4,5)*max(conditional_differences)
    assert residual_lower_bound == F(151,640)
    return {'status':'PASS_EXACT_EXPOSURE_COUNTEREXAMPLE',
            'scope':'Exposure of one CP layer; not an energy optimum or stationary witness',
            'source':str(SOURCE.relative_to(ROOT)),
            'source_sha256':sha256(SOURCE.read_bytes()).hexdigest(),
            'scale':'1/8','potential':list(map(str,h)),
            'contrasts':list(map(str,contrasts)),
            'y':str(y),'Y':str(Y),
            'tight_orbits':sum(s==0 for s in slacks),
            'face_rank':6,'face_nullity':1,
            'conditional_difference_endpoints':list(map(str,conditional_differences)),
            'stationarity_defect_lower_bound':str(residual_lower_bound),
            'no_energy_optimal_completion_of_exposed_face':True,
            'positive_slacks':list(map(str,sorted(s for s in slacks if s)))}

if __name__=='__main__':
    out=verify()
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=Path(__file__).with_name('scaled_exposure_verification.json'))
    parser.parse_args().output.write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps(out))
