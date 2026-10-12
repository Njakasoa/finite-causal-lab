"""Exact illustrative identities for analytic pencil and quadric lemmas.

Finite checks support examples; they do not compile the general proofs and
do not solve any causal instance. No network or model invocation occurs.
"""
from fractions import Fraction as F
from pathlib import Path
import argparse
import json
import signal
import time
from experiments.round76_classical.check import Q2
from experiments.round76_independent.linear import nullspace, solve, dot, rank
from experiments.round76_independent.polynomial import (
    add, sub, mul, derivative, scale, root_count, evaluate)


def positive(x):
    """Exact order in Q(sqrt(2))."""
    x = x if isinstance(x, Q2) else Q2(x)
    a, b = x.a, x.b
    if not b:
        return a > 0
    if b > 0:
        return a >= 0 or 2*b*b > a*a
    return a > 0 and a*a > 2*b*b


def product(polys):
    value = (F(1),)
    for p in polys:
        value = mul(value, p)
    return value


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--output', type=Path, required=True)
    args = ap.parse_args()
    signal.alarm(540)
    started = time.monotonic()
    groups = []

    # Common rational kernel, including singular endpoints.
    left = [[F(0),0,0,0],[0,F(1),0,0],[0,0,F(1),0],[0,0,0,0]]
    right = [[F(1,2),0,0,0],[0,0,0,0],[0,0,F(1),0],[0,0,0,0]]
    assert nullspace(left+right) == [[F(0),0,0,F(1)]]
    interior = [[(x+y)/2 for x,y in zip(a,b)] for a,b in zip(left,right)]
    assert nullspace(interior) == nullspace(left+right)
    assert solve(interior,[1,1,1,0]) is not None
    assert solve(interior,[1,1,1,1]) is None
    groups.append('common_kernel_quotient_and_solvability')

    # Exact rational inverse at an arbitrary rational interior parameter.
    t = F(1,7)
    matrix = [[F(1),t],[t,t]]
    vector, kernel = solve(matrix,[1,0])
    assert not kernel and vector == [1/(1-t),-1/(1-t)]
    D = [[F(0),F(1)],[F(1),F(1)]]
    Dv = [dot(row,vector) for row in D]
    first = -dot(vector,Dv)
    second_vector, _ = solve(matrix,Dv)
    assert first == 1/(1-t)**2
    assert 2*dot(Dv,second_vector) == 2/(1-t)**3 > 0
    groups.append('pencil_first_and_second_derivative')

    # Endpoint energy equals one; its limiting solution is not minimal norm.
    endpoint = [[F(1),0],[0,0]]
    limit, pinv = [F(1),F(-1)], [F(1),F(0)]
    assert [dot(row,limit) for row in endpoint] == [1,0]
    assert limit != pinv and dot([1,0],limit) == dot([1,0],pinv) == 1
    assert dot([0,1],[dot(row,limit) for row in D]) == 0
    groups.append('finite_endpoint_vector_differs_from_pseudoinverse')

    vector, _ = solve(matrix,[0,1])
    assert vector == [-1/(1-t),1/(t*(1-t))]
    assert t*vector[1] == 1/(1-t)
    assert dot([0,1],[dot(row,[0,1]) for row in D]) == 1
    assert dot([1,-1],[dot(row,[1,-1]) for row in D]) == -1
    groups.append('endpoint_pole_and_restriction_signs')

    # A degenerate PSD parameter set does not imply endpoint continuity.
    singleton = [[F(1),t],[t,F(0)]]
    vector, _ = solve(singleton,[1,0])
    assert vector == [0,1/t] and dot([1,0],vector) == 0
    assert dot([1,0],pinv) == 1
    assert rank(singleton) == 2 and -t*t < 0
    groups.append('singleton_interval_counterexample')

    # Nonzero flat solution in a fixed kernel of D.
    for t in (F(0),F(1,4),F(1,2)):
        solution, _ = solve([[1+t,0,0],[0,2-t,0],[0,0,3]],[0,0,1])
        assert solution == [0,0,F(1,3)]
    groups.append('nonzero_constant_solution_flat_branch')

    # Exact polynomial identities in diagonal rank-k pencils, k=1..4.
    # This finite family illustrates the general Schur argument, not a
    # finite-sampling proof of the bound for every rational pencil.
    degrees = []
    for k in range(1,5):
        entries = [(F(i+2),F((-1)**i)) for i in range(k)] + [(F(7),)]
        p = product(entries)
        n = (F(0),)
        for i in range(len(entries)):
            n = add(n,scale(product(entries[:i]+entries[i+1:]),F((i+1)**2)))
        critical = sub(mul(derivative(n),p),mul(n,derivative(p)))
        assert len(p)-1 == k and len(n)-1 <= k
        assert len(critical)-1 <= 2*k-2
        degrees.append({'rank_D': k, 'det_degree': len(p)-1,
                        'derivative_numerator_degree': len(critical)-1})
    groups.append('rank_degree_polynomial_identities')

    # Sharp degree-two critical point, exact signs and root isolation.
    p, n = (F(0),F(1),F(-2)), (F(1),F(-1))
    critical = sub(mul(derivative(n),p),mul(n,derivative(p)))
    assert critical == (F(-1),F(4),F(-2))
    root = Q2(1,F(-1,2))
    assert -2*root*root+4*root-1 == 0
    assert positive(root) and positive(Q2(F(1,2))-root)
    assert root_count(critical,F(0),F(1,2)) == 1
    # Discriminant8 is not a rational square: prime2 has odd valuation.
    assert 4*4-4*(-2)*(-1) == 8
    groups.append('isolated_irrational_quadratic_critical_point')

    # Degree-two common-field witness, including an indefinite Hessian.
    x, y = Q2(0,1), Q2(0)
    assert x*x-2 == 0 and positive(x)
    assert x*x-y*y-2 == 0 and y == 0
    assert positive(x-1) and positive(Q2(2)-x)
    groups.append('positive_and_indefinite_quadric_witnesses')

    # Singular restricted-gradient case: critical affine space is rational.
    H = [[F(1),F(-1)], [F(-1),F(1)]]
    g = [F(-1),F(1)]
    particular, kernel = solve(H,[-v for v in g])
    assert particular == [1,0] and kernel == [[1,1]]
    for t in (F(-3,7),F(0),F(8,5)):
        x = [particular[i]+t*kernel[0][i] for i in range(2)]
        assert dot(x,[dot(row,x) for row in H])+2*dot(g,x)+1 == 0
    groups.append('flat_critical_affine_space_exact_identity')

    result = {'status':'PASS_EXACT_CLASSICAL_EXAMPLES',
              'groups':groups, 'group_count':len(groups),
              'rank_degree_examples':degrees,
              'general_theorems_status':'ANALYTIC_PROOF_SEPARATE',
              'causal_application_proved':False, 'compiled_formalization':False,
              'novelty_established':False, 'major_breakthrough_established':False,
              'elapsed_seconds':time.monotonic()-started}
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__':
    main()
