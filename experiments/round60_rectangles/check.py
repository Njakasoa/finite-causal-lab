"""Exact detection of tight alignment rectangles in previously certified optima.
This checks a sufficient local condition, not universal rectangle existence.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import hashlib
import argparse
import json
import signal

ROOT = Path(__file__).resolve().parents[2]
SOURCES = [
    'experiments/round58_central/certificate.json',
    'experiments/round59_offset/certificate.json',
    'experiments/round59_review/complement_certificate.json',
]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def audit(relative):
    path = ROOT / relative
    d = json.loads(path.read_text())
    h = list(map(F, d['potential']))
    groups = d['profile']['groups']
    assert len(h) == 8 and min(d['profile']['populations']) > 0
    parts = [[v for v in product(range(g + 1), repeat=4) if sum(v) == g]
             for g in groups]
    rectangles = []
    counts = {}
    for layer_text, values in d['duals'].items():
        layer = int(layer_text)
        dual = list(map(F, values))
        cells = [a + b for a in parts[0] for b in parts[1]
                 if a[2] + a[3] + b[2] + b[3] == layer]
        slacks = {c: dot(c, h)**2 - dot(c, dual) for c in cells}
        assert min(slacks.values()) >= 0
        tight = {c for c, slack in slacks.items() if slack == 0}
        counts[layer_text] = {'orbits': len(cells), 'tight': len(tight)}
        for marked in (0, 1):
            q = [0] * 8
            q[2 + marked] = q[4 + marked] = 1
            q[marked] = q[6 + marked] = -1
            for start in (0, 2, 4, 6):
                p = [0] * 8
                p[start], p[start + 1] = -1, 1
                contrast = dot(p, h)
                for c in sorted(tight):
                    corners = [tuple(c[i] + s*p[i] + t*q[i] for i in range(8))
                               for s, t in ((0, 0), (1, 0), (0, 1), (1, 1))]
                    if not all(v in tight for v in corners):
                        continue
                    assert len(set(corners)) == 4
                    assert all(corners[0][i] + corners[3][i] ==
                               corners[1][i] + corners[2][i] for i in range(8))
                    mixed_cost = sum(sign*dot(v, h)**2 for sign, v in
                                     zip((1, -1, -1, 1), corners))
                    assert mixed_cost == 2*contrast*dot(q, h) == 0
                    if contrast <= 0:
                        continue
                    assert dot(q, h) == 0
                    rectangles.append({'layer': layer,
                                       'alignment': 'Y' if marked else 'y',
                                       'contrast_category': start,
                                       'contrast_exact': str(contrast),
                                       'corners': corners})
    assert rectangles, 'No sufficient alignment rectangle found'
    return {'source': relative,
            'source_sha256': hashlib.sha256(path.read_bytes()).hexdigest(),
            'layer_counts': counts,
            'positive_contrast_rectangles': rectangles,
            'count': len(rectangles)}


def main():
    signal.alarm(540)
    results = [audit(p) for p in SOURCES]
    output = {'status': 'PASS_EXACT_LOCAL_ALIGNMENT_RECTANGLES',
              'scope': 'Three existing exact witnesses only; no universal coverage theorem',
              'results': results}
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=Path(__file__).with_name('verification.json'))
    destination = parser.parse_args().output
    destination.write_text(json.dumps(output, indent=2) + '\n')
    print(json.dumps({'status': output['status'],
                      'counts': [r['count'] for r in results]}))


if __name__ == '__main__':
    main()
