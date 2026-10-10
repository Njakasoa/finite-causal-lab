"""Bernstein certificate for one entire dilation family, not a class scan."""
from fractions import Fraction as F
from math import comb
from pathlib import Path
import json
import signal
import sys
import time
from derive import build, padd, pmul, pscale, diff


def shift(poly, base):
    return [sum(poly[j]*comb(j, i)*F(base)**(j-i) for j in range(i, len(poly)))
            for i in range(len(poly))]


def build_family():
    doc = build()
    A1, A0, Am = (list(x) for x in zip(*doc['coefficients']['A']))
    B1, B0, Bm = (list(x) for x in zip(*doc['coefficients']['B']))
    def critical(B, A):
        return padd(pscale(pmul(diff(B), A), 2), pscale(pmul(B, diff(A)), -1))
    C3 = critical(B1, A1)
    C2 = padd(critical(B0, A1), critical(B1, A0))
    C1 = padd(critical(B0, A0), critical(B1, Am))
    C0 = critical(B0, Am)
    for row in (C3, C2, C1, C0):
        assert len(row) == 6 and row[-1] == 0
    power_coefficients = [[C0[j], C1[j], C2[j], C3[j]] for j in range(5)]
    rows = []
    for sign, minimum in ((-1, 4), (1, 5)):
        by_power = [[sign*c[0], c[1], sign*c[2], c[3]] for c in power_coefficients]
        bernstein = []
        for i in range(5):
            polynomial = [sum(by_power[j][k]*F(comb(i, j), comb(4, j)) for j in range(i+1))
                          for k in range(4)]
            bernstein.append(shift(polynomial, minimum))
        rows.append(dict(sign=sign, minimum_dilation=minimum,
                         shifted_bernstein=bernstein,
                         coefficients_all_nonnegative=all(c >= 0 for row in bernstein for c in row),
                         constants_all_positive=all(row[0] > 0 for row in bernstein)))
    return dict(schema='finite-causal/central-hard-family/v1',
                cleared_critical_power_coefficients=power_coefficients, families=rows,
                explanation='n times derivative numerator; n=minimum_dilation+v, v>=0; lambda in [0,1].')


if __name__ == '__main__':
    signal.alarm(580)
    start=time.monotonic()
    Path(sys.argv[1]).write_text(json.dumps(build_family(), default=str, indent=2, sort_keys=True)+'\n')
    print(json.dumps(dict(status='constructed', seconds=time.monotonic()-start)))
