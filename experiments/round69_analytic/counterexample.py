"""Exact transport-optimal counterexample to a proposed companion order.

Standalone Fraction arithmetic plus the autonomous affine margin module.
This is deliberately not a certificate of energy stationarity/global optimum.
"""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import argparse
import json
import signal

from experiments.round69_analytic.check import layers, column, evaluate

HERE = Path(__file__).resolve().parent


def solve(equations, target):
    rows = [[*map(F, row), F(value)] for row, value in zip(equations, target)]
    pivot_row = 0
    for j in range(len(equations[0])):
        i = next((i for i in range(pivot_row, len(rows)) if rows[i][j]), None)
        assert i is not None
        rows[pivot_row], rows[i] = rows[i], rows[pivot_row]
        pivot = rows[pivot_row][j]
        rows[pivot_row] = [x/pivot for x in rows[pivot_row]]
        for i in range(len(rows)):
            if i != pivot_row and rows[i][j]:
                factor = rows[i][j]
                rows[i] = [x-factor*y for x,y in zip(rows[i],rows[pivot_row])]
        pivot_row += 1
    assert all(all(not x for x in row[:-1]) and not row[-1] for row in rows[pivot_row:])
    return tuple(rows[i][-1] for i in range(pivot_row))


def run():
    l,r,a0,b0,sign = 8,15,1,11,-1
    Q = 137
    alpha,rho,p,q = F(a0,l),F(b0,r),F(1,l),F(1,r)
    als,rhs = alpha-sign*p,rho+sign*q
    c,h = 2*l-r,2*r-l
    assert c == 1 and h == 22
    assert (2*c*Q-2*r-3*a0+sign) % (3*l) == 0
    assert (c*Q-r-3*b0-sign) % (3*r) == 0
    assert 2*(Q+180)-2*Q == 15*(3*l)
    assert (Q+180)-Q == 4*(3*r)
    populations = (l-a0,a0,r-b0,b0,l-a0+sign,a0-sign,r-b0-sign,b0+sign)
    assert min(populations) > 0
    a,t,theta,phi = F(3,5),F(101,100),F(1,15),F(1,60)
    y = 1-a*a
    co_upper = (2*a*(p+q)+2*q-p)/(3*q)
    assert F(1,2) <= a < 1 < t <= 1+a-a*a and t <= co_upper
    hard,soft,targets = layers(114,sign)
    affine_point = (F(1),alpha,rho,p,q,theta,phi)

    def value(layer,kind,cell):
        if kind == 'cube':
            i,j,k=cell
            return i+y+j*a+k*a if layer == 1 else j+y+i*a+k*t
        n,L=cell
        return n+L*t if layer == 1 else 2*y+n*a+L*a

    results = []
    slopes = []
    for layer,rows in ((1,hard),(2,soft)):
        masses = [evaluate(mass,affine_point) for kind,cell,mass in rows]
        assert min(masses) > 0
        for coordinate in range(6):
            total=sum((mass*column(layer,kind,cell)[coordinate]
                       for (kind,cell,_),mass in zip(rows,masses)),F(0))
            assert total == evaluate(targets[layer-1][coordinate],affine_point)
        dual = solve([column(layer,kind,cell) for kind,cell,mass in rows],
                     [value(layer,kind,cell)**2 for kind,cell,mass in rows])
        all_cells = [('cube',cell) for cell in product((0,1),repeat=3)]
        all_cells += [('line',(n,L)) for n,L in product(range(3),(0,1))]
        slack_rows = []
        for kind,cell in all_cells:
            slack = value(layer,kind,cell)**2-sum((x*z for x,z in zip(column(layer,kind,cell),dual)),F(0))
            assert slack >= 0
            if any((kind,cell)==(k,ix) for k,ix,mass in rows):
                assert slack == 0
            else:
                assert slack > 0
            slack_rows.append(dict(kind=kind,cell=cell,slack=slack))

        # Conditional companion sums: high A appears once in cubes and twice
        # in soft lines; high S appears only in hard lines/soft cubes.
        table = {name:[[F(0),F(0)],[F(0),F(0)]] for name in ('AH','SH')}
        for (kind,cell,_),mass in zip(rows,masses):
            if kind == 'cube':
                i,j,k=cell
                if layer == 1:
                    table['AH'][j][0] += mass
                    table['AH'][j][1] += mass*(i+k*a)
                else:
                    table['AH'][i][0] += mass
                    table['AH'][i][1] += mass*(j+k*t)
                    table['SH'][k][0] += mass
                    table['SH'][k][1] += mass*(y+i*a+j)
            else:
                n,L=cell
                if layer == 1:
                    table['SH'][L][0] += mass
                    table['SH'][L][1] += mass*n
                else:
                    for marked,count in ((0,2-n),(1,n)):
                        table['AH'][marked][0] += count*mass
                        table['AH'][marked][1] += count*mass*(y+(n-marked)*a+L*a)
        differences = {name: values[1][1]/values[1][0]-values[0][1]/values[0][0]
                       for name,values in table.items()}
        assert all(x <= 0 for x in differences.values())
        results.append(dict(layer=layer,masses=masses,dual_minorant=dual,slacks=slack_rows,
                            conditional_tables=table,conditional_differences=differences))
        slopes.append(F(c,3*r) if layer == 1 else F(2*h,3*r))
    assert sum(slopes) == 1
    hard_difference = results[0]['conditional_differences']
    soft_difference = results[1]['conditional_differences']
    assert hard_difference['AH'] >= -1 >= hard_difference['SH']
    assert soft_difference['AH'] < soft_difference['SH']
    # Necessary scale equations on this one fixed coupling; their distinct
    # right-hand scales show why this example is not an energetic optimum.
    coefficients = {}
    for name,contrast in (('AH',a),('SH',t)):
        coefficients[name] = 2*contrast-sum((slope*result['conditional_differences'][name]
                                           for slope,result in zip(slopes,results)),F(0))
    assert coefficients['AH'] != coefficients['SH']
    return dict(status='PASS_EXACT_COUNTEREXAMPLE_TO_SOFT_COMPANION_COMPARISON',
                profile=[l,r,a0,b0,sign],cp_class=dict(Q=137,period=180),populations=populations,
                a=a,t=t,y=y,theta=theta,phi=phi,co_upper_t=co_upper,
                layers=results,soft_AH_minus_SH=soft_difference['AH']-soft_difference['SH'],
                required_scale_coefficients=coefficients,
                margins_and_transport_optimality=True,energy_stationarity=False,
                alignment_counterexample=False)


def main():
    signal.alarm(540)
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'counterexample_verification.json')
    args=parser.parse_args()
    result=run()
    args.output.write_text(json.dumps(result,indent=2,default=str)+'\n')
    print(json.dumps({key:value for key,value in result.items() if key!='layers'},indent=2,default=str))


if __name__=='__main__':
    main()
