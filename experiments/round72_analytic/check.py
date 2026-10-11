"""Check exact mixed-circuit and categorical companion certificates.

This is a coefficient/identity certificate, not a parameter grid or an
energy optimizer. No new root/constructor/reviewer round72 code is imported.
"""
from fractions import Fraction as F
from itertools import product
from math import comb
from pathlib import Path
import argparse
import hashlib
import json
import signal
if __package__:
    from .model import Poly,a,b,catalogue,reconstruct,companions,delta_lower_polynomials,CO_CANDIDATES,SOURCE,INVENTORY,angular_order,tight_completion
else:
    from model import Poly,a,b,catalogue,reconstruct,companions,delta_lower_polynomials,CO_CANDIDATES,SOURCE,INVENTORY,angular_order,tight_completion

HERE = Path(__file__).resolve().parent


def bernstein(poly):
    degrees = tuple(max((ix[j] for ix in poly.terms),default=0) for j in (0,1))
    coefficients = {}
    for ix in product(*(range(d+1) for d in degrees)):
        value = F(0)
        for jx,c in poly.terms.items():
            if all(j <= i for i,j in zip(ix,jx)):
                factor = c
                for i,j,d in zip(ix,jx,degrees):
                    factor *= F(comb(i,j),comb(d,j))
                value += factor
        coefficients[ix] = value
    assert all(value >= 0 for value in coefficients.values()), poly.encode()
    # Independent inverse to the power basis.
    inverse = {}
    for ix,value in coefficients.items():
        for jx in product(*(range(ix[j],degrees[j]+1) for j in (0,1))):
            factor = value
            for i,j,d in zip(ix,jx,degrees):
                factor *= comb(d,i)*comb(d-i,j-i)*(-1)**(j-i)
            inverse[jx] = inverse.get(jx,F(0))+factor
    assert Poly(inverse) == poly
    return dict(degrees=degrees,coefficients=[str(value) for value in coefficients.values()])


def check_bound(case,layer,contrast,bound):
    polynomials = delta_lower_polynomials(case,layer,contrast,bound)
    return [bernstein(poly) for poly in polynomials]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    args = parser.parse_args()
    signal.alarm(540)
    items = catalogue()
    raw_count = sum(len(item['raw_contexts']) for item in items)
    normalized_count = sum(len(item['contexts']) for item in items)
    assert raw_count == 80 and normalized_count == 48
    cases, discarded = [],[]
    for item in items:
        for context in item['contexts']:
            case = reconstruct(item,context)
            # Determine t order by exact positivity on the entire open square.
            coefficients = [sum((v for (i,j),v in case['t'].terms.items()
                                 if i <= u and j <= vtx),F(0))
                            for u,vtx in product((0,1),repeat=2)]
            t_below = all(value <= 1 for value in coefficients)
            t_above = all(value >= 1 for value in coefficients)
            assert t_below != t_above
            assert all(value >= 0 for value in coefficients) and any(value > 0 for value in coefficients)
            assert (any(value < 1 for value in coefficients) if t_below else any(value > 1 for value in coefficients))
            actual_order = -1 if t_below else 1
            if context[2] and context[2] != actual_order:
                discarded.append(dict(index=item['index'],context=context,t=case['t'].encode()))
                continue
            cases.append(case)
    assert len(discarded) == 6 and len(cases) == 42
    rows, domains = [],[]
    generic = []
    for case in cases:
        order = angular_order(case)
        transformed = ((a*b,b) if order == 'a_le_b' else
                       (a,a*b) if order == 'b_le_a' else (a,b))
        exposure_certificate = [bernstein(poly.compose(*transformed)) for poly in case['exposure']]
        if order != 'free':
            assert (b-a if order == 'a_le_b' else a-b) in case['exposure']
        completion = tight_completion(case)
        for kind,ix in case['cells']:
            assert completion[kind][ix] == 0
        cube_checks = [bernstein(poly.compose(*transformed)) for poly in completion['cube'].values()]
        line_checks = [bernstein(poly.compose(*transformed)) for poly in completion['line'].values()]
        domains.append(dict(index=case['index'],context=case['context'],angular_order=order,
                            t=case['t'].encode(),y=case['y'].encode(),
                            exposure_certificate=exposure_certificate,
                            cube_slacks={''.join(map(str,ix)):poly.encode() for ix,poly in completion['cube'].items()},
                            line_slacks={''.join(map(str,ix)):poly.encode() for ix,poly in completion['line'].items()},
                            interaction=completion['interaction'].encode(),
                            coefficient_checks=len(cube_checks)+len(line_checks)))
        # Generalized Slow inequality: 2b+f+2(1-f)a >= 2.
        hard = check_bound(case,1,'SL',-Poly(1))
        soft = check_bound(case,2,'SL',-2*a)
        generic.append(dict(index=case['index'],hard_checks=len(hard),soft_checks=len(soft)))
        index = case['index']
        if index not in CO_CANDIDATES:
            continue
        rule = CO_CANDIDATES[index]
        certificate = {'SH_hard':check_bound(case,1,'SH',-Poly(1)),
                       'SH_soft':check_bound(case,2,'SH',-Poly(1))}
        if rule in ('SL_half','SL_half_product'):
            certificate['SL_hard'] = check_bound(case,1,'SL',-Poly(1))
            certificate['SL_soft'] = check_bound(case,2,'SL',-a)
            assert case['t'] == (a*(1-b) if rule == 'SL_half' else (1-a)*(1-b))
        elif rule == 'AH_half':
            certificate['AH_hard'] = check_bound(case,1,'AH',-Poly(1))
            certificate['AH_soft'] = check_bound(case,2,'AH',-Poly(1))
            assert case['t'] == b*(1-a)
        elif rule == 'a_le_b':
            assert b-a in case['exposure']
            assert case['t'] == a*(1-b)
            assert a*(1-a)-case['t'] == a*(b-a)
        elif rule == 'b_le_a':
            assert a-b in case['exposure']
            assert case['t'] == b*(1-a)
            assert a*(1-a)-case['t'] == (a-b)*(1-a)
        else:
            raise AssertionError(rule)
        assert F(1,4)-a*(1-a) == (a-F(1,2))**2
        # On a=b, all candidate labels except107/108 have t=a(1-a).
        # The SH companion bounds ignore line cells and therefore survive
        # any extra tight line cell. For107/108 all other line slacks stay
        # strict: their exact factors are checked below.
        if index not in (107,108):
            assert case['t'].compose(a,a) == a*(1-a)
        else:
            assert completion['line'][1,0] == 2*a*b
            assert completion['line'][0,0] == 2*a*(a+2*b)
        # For unequal angles all unchosen line slacks are strictly positive.
        # Factor each as a positive rational times a positive angle monomial
        # or the single exposure distance |a-b|.
        line_factors = (2*a*a,2*a*b,2*a*(a+2*b))
        if order == 'a_le_b':
            line_factors += (2*a*(b-a),2*a*(2*b-a))
        elif order == 'b_le_a':
            line_factors += (2*a*(a-b),)
        chosen_line = {ix for kind,ix in case['cells'] if kind == 'line'}
        for ix,slack in completion['line'].items():
            if ix not in chosen_line:
                assert any(slack == factor for factor in line_factors), (index,ix,slack.encode())
        rows.append(dict(index=index,context=case['context'],rule=rule,t=case['t'].encode(),
                         companions={f'{layer}_{contrast}':[[value.encode() for value in group]
                                     for group in companions(case,layer,contrast)]
                                     for layer in (1,2) for contrast in ('AH','SL','SH')},
                         certificate=certificate))
    assert {row['index'] for row in rows} == set(CO_CANDIDATES)
    # A genuine algebraic counterexample to deriving a>=1/2 from CO72.1
    # alone; no optimal coupling is claimed by these numbers.
    counterexample = dict(a=F(1,4),b=F(3,4),f=F(1,2))
    lower = 2*counterexample['b']+counterexample['f']+2*(1-counterexample['f'])*counterexample['a']
    assert lower == F(9,4) and counterexample['a'] < F(1,2)
    report = dict(status='PASS_EXACT_CO_CERTIFICATE',
        scope='Conditional T3 mixed-card supports; null masses allowed; no global alignment theorem',
        variables=['a=z/X','b=u/X'],source_raw_contexts=raw_count,
        source_normalized_contexts=normalized_count,discarded_normalized_contexts=discarded,
        physical_normalized_contexts=len(cases),physical_signed_contexts=2*len(cases),
        domains=domains,
        generalized_SL_checks=generic,excluded_labels=sorted(CO_CANDIDATES),cases=rows,
        generalized_SL_only_counterexample={**{k:str(v) for k,v in counterexample.items()},'left_hand_side':str(lower)},
        read_dependencies=[dict(path=str(path.relative_to(HERE.parents[1])),
                                sha256=hashlib.sha256(path.read_bytes()).hexdigest())
                           for path in (SOURCE,INVENTORY)])
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=report['status'],excluded_labels=report['excluded_labels'],
                         physical_contexts=len(cases),output=str(args.output)),sort_keys=True))


if __name__ == '__main__':
    main()
