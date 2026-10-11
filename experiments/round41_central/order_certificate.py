"""Exact serialization of the p01 order-gap certificate.

Only sparse polynomial and invertible basis arithmetic are shared by
producer and checker. They supply independent transport models.
"""
from fractions import Fraction as F
from pathlib import Path
import json, sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'experiments/round40_central'))
from certificate_tools import chart_certificate, digest, polynomial_digest, strip_positive_size
from polynomial_exact import plus, scaled, times, variable

VERSION = 1
STATUS = 'STRICT_ORDER_GAP_CERTIFICATE_PENDING_INDEPENDENT_CHECK'
NORMALIZATION = {'variables': ['alpha', 'rho', 'p=1/l', 'q=1/r', 'lambda=z/x'],
                 'Mhat': '9pq(p+q)M', 'bhat': '3pq b',
                 'amplitudes': '3(p+q)(NX,NU)/D',
                 'polynomial': 'NU-lambda*NX',
                 'lambda': '1/3+2Z/3'}


def get_domain(s, triangle):
    doc = json.loads((ROOT / 'experiments/round39/line_domains.json').read_text())
    domain = next(d for d in doc['domains'] if d['s'] == s and d['triangle'] == triangle
                  and d['ordering'] == 'A>B' and d['event'] == 'p01')
    assert domain['status'] == 'CLOSED_RELAXATION' and domain['phase'] == 6
    return domain


def cells(triangle):
    cube = [(1,0,0), (1,1,0), (1,0,1)] if triangle == 'low' else [(1,1,0), (1,0,1), (0,1,1)]
    return [{'kind':'cube', 'indices':list(c)} for c in cube] + [
        {'kind':'line', 'indices':list(c)} for c in [(1,0), (0,1), (1,1)]]


def make_certificate(model, s, triangle):
    domain = get_domain(s, triangle)
    gap = plus(model['NU'], scaled(times(variable(4), model['NX']), -1))
    gap, removed = strip_positive_size(gap)
    assert gap and max(sum(k[:4]) for k in gap) == 7 and max(k[4] for k in gap) == 4
    charts = []
    for i, indices in enumerate(domain['simplices']):
        vertices = [tuple(map(F, domain['vertices'][j])) for j in indices]
        assert len(vertices) == 5
        row = chart_certificate(gap, vertices, F(1,3), F(1), True)
        row.update(simplex=i, vertex_indices=indices)
        charts.append(row)
    success = all(c['strict_for_positive_sizes_and_strict_ratio'] for c in charts)
    return {'version': VERSION, 'status': STATUS if success else 'ORDER_GAP_CERTIFICATE_FAILED',
            'scope': 'hard1000/P10, soft contained in p01 A>B support, eight positive integer categories, c/h>0, x=w>max(z,u)>0 and u<=z',
            's': s, 'triangle': triangle, 'ordering': 'A>B', 'event': 'p01', 'phase': 6,
            'soft_cells': cells(triangle), 'normalization': NORMALIZATION,
            'lambda_interval': ['1/3','1'], 'strict_lambda_interval': '[1/3,1)',
            'domain_digest': digest(domain), 'polynomial_digest': polynomial_digest(gap),
            'removed_positive_size_factors': removed, 'charts': charts,
            'total_basis_count': sum(c['basis_count'] for c in charts),
            'positive_count': sum(c['positive_count'] for c in charts),
            'zero_count': sum(c['zero_count'] for c in charts)}
