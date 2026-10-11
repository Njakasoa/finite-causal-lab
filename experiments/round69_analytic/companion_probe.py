"""Bounded exact adversarial check of an unproved high-companion comparison.

The historical margin-domain vertices supply rational profiles only; no
stationarity or CP claim is made.  A found counterexample is checked directly
from the fourteen masses by this module, independently of moment matrices.
"""
from fractions import Fraction as F
from pathlib import Path
import json
import signal
import time

from experiments.round66_line.domain import domain
from experiments.round69_analytic.check import layers, evaluate

HERE = Path(__file__).resolve().parent


def interval(index, sign, profile):
    alpha, rho, p, q = profile
    als, rhs = alpha-sign*p, rho+sign*q
    Q = 2-2*rho-2*als
    U = 6*alpha+3*rho-2*sign*p+sign*q-3
    low, high = max(F(0), -Q, U-(1-rhs)), min(2*rho, 2*als, U)
    kappa = 3-4*rho if index == 114 else 5-2*alpha-4*rho-2*rhs
    flow, fhigh = max(F(0), -kappa), min(1-als, als-kappa)
    assert low <= high and flow <= fhigh
    return (low+high)/2, flow


def companion_differences(index, sign, profile, a, t, theta, phi):
    hard, soft, _ = layers(index, sign)
    point = (F(1), *profile, theta, phi)
    values = [[(kind, cell, evaluate(mass, point)) for kind, cell, mass in rows] for rows in (hard, soft)]
    assert all(mass >= 0 for rows in values for kind, cell, mass in rows)
    y = 1-a*a
    means = []
    for layer, rows in enumerate(values, 1):
        totals = {'AH': [[F(0), F(0)], [F(0), F(0)]], 'SH': [[F(0), F(0)], [F(0), F(0)]]}
        for kind, cell, mass in rows:
            if kind == 'cube':
                i,j,k = cell
                if layer == 1:
                    high, companion = j, i+k*a
                    totals['AH'][high][0] += mass
                    totals['AH'][high][1] += mass*companion
                else:
                    high, companion = i, j+k*t
                    totals['AH'][high][0] += mass
                    totals['AH'][high][1] += mass*companion
                    totals['SH'][k][0] += mass
                    totals['SH'][k][1] += mass*(y+i*a+j)
            else:
                n,L = cell
                if layer == 1:
                    totals['SH'][L][0] += mass
                    totals['SH'][L][1] += mass*n
                else:
                    for high, count in ((0,2-n),(1,n)):
                        totals['AH'][high][0] += count*mass
                        totals['AH'][high][1] += count*mass*(y+(n-high)*a+L*a)
        result = {}
        for name, table in totals.items():
            assert min(table[0][0], table[1][0]) > 0
            result[name] = table[1][1]/table[1][0] - table[0][1]/table[0][0]
        assert result['AH'] >= -1 and result['SH'] <= -1 if layer == 1 else True
        means.append(result)
    return values, means


def main():
    signal.alarm(540)
    started = time.monotonic()
    rows, tested = [], 0
    for index, sign in ((114,-1), (114,1), (115,1)):
        data = domain(index, sign, 1, 0, 1)
        vertices = [tuple(map(F, point)) for point in data['vertices']]
        center = tuple(sum((v[i] for v in vertices), F(0))/len(vertices) for i in range(4))
        profiles = [center] + [tuple((99*v[i]+center[i])/100 for i in range(4)) for v in vertices]
        found = None
        for profile in profiles:
            alpha,rho,p,q = profile
            if min(p,q,2*p-q,2*q-p,alpha,1-alpha,rho,1-rho,
                   alpha-sign*p,1-alpha+sign*p,rho+sign*q,1-rho-sign*q) <= 0:
                continue
            theta, phi = interval(index, sign, profile)
            for a in (F(1,2), F(3,4), F(99,100)):
                t = 1+min(a*(1-a)/2,F(1,100))
                values, means = companion_differences(index, sign, profile, a, t, theta, phi)
                tested += 1
                if means[1]['AH'] < means[1]['SH']:
                    found = dict(profile=profile,a=a,t=t,theta=theta,phi=phi,masses=values,conditional_differences=means,
                                 soft_AH_minus_SH=means[1]['AH']-means[1]['SH'])
                    break
            if found:
                break
        rows.append(dict(index=index,sign=sign,counterexample=found,
                         verdict='counterexample_to_margin_only_comparison' if found else 'no_counterexample_in_bounded_vertex_neighborhoods'))
    result = dict(status='EXACT_BOUNDED_DIAGNOSTIC_ONLY',tested=tested,cases=rows,
                  elapsed_seconds=time.monotonic()-started,stationarity_tested=False,cp_tested=False)
    (HERE/'companion_diagnostic.json').write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps(result,indent=2,default=str))


if __name__ == '__main__':
    main()
