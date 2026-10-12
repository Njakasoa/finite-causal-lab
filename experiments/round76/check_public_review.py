"""Offline audit of selected public Claude76 identities; never calls a service."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
import argparse
import json
import time
from experiments.round76_classical.check import multiply, leading_minors, dot_trace

ROOT = Path(__file__).resolve().parents[2]
EXPECTED_PROMPT = '29434d8b0f51610cf6562ddd1213c9106307fb37be56558d7ce3985df71176d5'
EXPECTED_RESULT = 'c15d1fe52ec9d05c77d8d3897ee654422f32b3f45d87d147da6dc1a2d6cb2578'


class Poly:
    """Sparse Q[p,q,r,s,a,b]; only exact ring identities are tested here."""
    def __init__(self, value=0):
        terms = value if isinstance(value, dict) else {(0,)*6: F(value)}
        self.terms = {k: F(v) for k, v in terms.items() if v}

    def __add__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        terms = dict(self.terms)
        for k, v in other.terms.items():
            terms[k] = terms.get(k, F(0)) + v
        return Poly(terms)

    __radd__ = __add__

    def __neg__(self):
        return Poly({k: -v for k, v in self.terms.items()})

    def __sub__(self, other):
        return self + -(other if isinstance(other, Poly) else Poly(other))

    def __mul__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        terms = {}
        for k, v in self.terms.items():
            for h, w in other.terms.items():
                power = tuple(x+y for x, y in zip(k, h))
                terms[power] = terms.get(power, F(0)) + v*w
        return Poly(terms)

    __rmul__ = __mul__

    def __eq__(self, other):
        other = other if isinstance(other, Poly) else Poly(other)
        return self.terms == other.terms


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    start = time.monotonic()
    folder = ROOT / 'experiments/round76_claude'
    prompt = (folder / 'prompt_prepared.md').read_bytes()
    result_bytes = (folder / 'result.json').read_bytes()
    run = json.loads((folder / 'run.json').read_text())
    command = json.loads((folder / 'command.json').read_text())
    result = json.loads(result_bytes)
    assert sha256(prompt).hexdigest() == EXPECTED_PROMPT
    assert sha256(result_bytes).hexdigest() == EXPECTED_RESULT == run['result_sha256']
    assert run['status'] == 'TERMINAL' and run['returncode'] == 0 and not run['timed_out']
    assert run['launched_once'] and run['timeout_seconds'] == command['timeout_seconds'] == 3600
    assert command['tools_enabled'] is False and command['cwd'] == '/tmp'
    assert command['transmitted_documents'] == ['experiments/round76_claude/prompt_prepared.md']
    assert result['subtype'] == 'success' and not result['is_error'] and result['stop_reason'] == 'end_turn'

    # Independently transcribed and reviewed public 3x3 example from the response.
    x0 = [[F(1), 0, F(-1, 2)], [0, F(1), 0], [F(-1, 2), 0, F(1)]]
    y0 = [[F(1), 0, F(1, 2)], [0, F(1, 2), 0], [F(1, 2), 0, F(1)]]
    assert x0[0][0] == 1 and x0[1][1] + 2*x0[0][2] == 0
    assert leading_minors(x0) == [1, 1, F(3, 4)]
    assert leading_minors(y0) == [1, F(1, 2), F(3, 8)]
    xs = [[F(1), 0, 0], [0, F(0), 0], [0, 0, F(0)]]
    ys = [[F(0), 0, 0], [0, F(0), 0], [0, 0, F(1)]]
    assert multiply(xs, ys) == [[0]*3 for _ in range(3)]
    direction = [[F(0), F(1), 0], [F(1), 0, 0], [0, 0, 0]]
    assert multiply(direction, ys) == [[0]*3 for _ in range(3)]

    variables = [Poly({tuple(int(i == j) for j in range(6)): 1}) for i in range(6)]
    p, q, r, s, a, b = variables
    x = [[Poly(1), p, q], [p, -2*q, r], [q, r, s]]
    y = [[a, Poly(0), b], [Poly(0), b, Poly(0)], [b, Poly(0), Poly(1)]]
    g = multiply(x, y)
    # Claude's table misses a factor 1/2 in its first combination.
    assert g[1][1] + 2*b*g[0][2] == 2*b*b
    assert g[1][1] + 2*b*g[0][2] != b*b
    assert F(1, 2)*g[1][1] + b*g[0][2] == b*b
    assert g[0][0] - b*g[0][2] + b*b == a
    assert g[2][2] - b*g[0][2] + b*b == s
    assert g[1][2] - g[0][1] == r
    assert g[0][2] == q+b and g[0][1] == p*b
    # Converse containment in I=(q+b,a,s,r,p*b,b*b), checked identically.
    expressions = [[a+b*(q+b)-b*b, p*b, q+b],
                   [a*p+b*r, -2*b*(q+b)+2*b*b, p*b+r],
                   [a*q+b*s, b*r, b*(q+b)-b*b+s]]
    assert g == expressions
    # On the KKT line q=r=s=a=b=0, its (1,2) minor equals -p^2.
    assert Poly(1)*Poly(0)-p*p == -p*p

    document = {
        'status': 'PASS_SCOPED_PUBLIC_REVIEW_AUDIT',
        'prompt_sha256': EXPECTED_PROMPT, 'result_sha256': EXPECTED_RESULT,
        'timeout_seconds': 3600, 'launched_once': True,
        'claude_elapsed_seconds': run['elapsed_seconds'],
        'retained': ['2x2 example agrees with independent root certificate',
                     'public 3x3 Slater points, rank-one optimizers and KKT line',
                     'explicit KKT ideal generators, after correcting a factor'],
        'corrected_error': 'g22+2*b*g13=2*b^2, not b^2; use g22/2+b*g13=b^2',
        'not_imported': ['source attributions from memory',
                         'unexecuted external check script',
                         'dimension and constraint-count minimality assertions',
                         'uniform degree bounds from generic counts',
                         'unreviewed nondegeneracy references'],
        'source_read_by_claude': False, 'private_prompt74_transmitted': False,
        'compiled_formalization': False, 'major_breakthrough_established': False,
        'elapsed_seconds': time.monotonic() - start,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(document, indent=2) + '\n')
    print(json.dumps(document, indent=2))


if __name__ == '__main__':
    main()
