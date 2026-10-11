"""Exact targeted checks for NP53; no floating-point search or universal solver.

Read the frozen D6 quotient-field helper; reconstruct a different rational,
singular, full-label coupling directly. No source in round <= 52 is modified.
"""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
from itertools import product
import json
from pathlib import Path
import signal
import sys
import time

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def solve_linear(matrix, rhs):
    """Gaussian elimination over the scalar field, including singular systems."""
    nrows = len(matrix)
    ncols = len(matrix[0])
    zero = rhs[0] * 0
    rows = [list(row) + [value] for row, value in zip(matrix, rhs)]
    pivot_cols = []
    for col in range(ncols):
        candidates = [i for i in range(len(pivot_cols), nrows) if rows[i][col]]
        if not candidates:
            continue
        index = len(pivot_cols)
        other = candidates[0]
        rows[index], rows[other] = rows[other], rows[index]
        pivot = rows[index][col]
        rows[index] = [value / pivot for value in rows[index]]
        for i in range(nrows):
            if i == index:
                continue
            factor = rows[i][col]
            if factor:
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[index])]
        pivot_cols.append(col)
    if any(not any(row[:ncols]) and row[-1] for row in rows):
        return None, len(pivot_cols)
    solution = [zero for _ in range(ncols)]
    for index, col in enumerate(pivot_cols):
        solution[col] = rows[index][-1]
    assert all(sum((a * b for a, b in zip(row, solution)), zero) == value
               for row, value in zip(matrix, rhs))
    return solution, len(pivot_cols)


def positive_principal_block(matrix):
    """Select a full-rank principal block using positive Schur pivots."""
    work = [list(map(F, row)) for row in matrix]
    indices = []
    determinant = F(1)
    for index in range(len(work)):
        pivot = work[index][index]
        if not pivot:
            assert all(not work[index][j] for j in range(index, len(work)))
            continue
        assert pivot > 0
        indices.append(index)
        determinant *= pivot
        for i in range(index + 1, len(work)):
            for j in range(i, len(work)):
                value = work[i][j] - work[i][index] * work[index][j] / pivot
                work[i][j] = value
                work[j][i] = value
    assert determinant.denominator == 1
    return indices, int(determinant)


def field_checks(source):
    helper_path = ROOT / 'experiments/round52_candidate_review/algebra.py'
    spec = importlib.util.spec_from_file_location('np53_frozen_algebra', helper_path)
    helper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(helper)
    field = helper.Field(source['theta_polynomial'])
    theta = field.elem([0, 1])
    energy = field.elem(list(map(F, source['energy_field'])))
    tau = field.elem(list(map(F, source['tau_field'])))
    powers = [field.elem(1)]
    for _ in range(5):
        powers.append(powers[-1] * energy)
    columns = [value.p + [F(0)] * (6 - len(value.p)) for value in powers]
    basis_matrix = [[columns[j][i] for j in range(6)] for i in range(6)]
    theta_coefficients, rank = solve_linear(basis_matrix, [F(0), F(1)] + [F(0)] * 4)
    assert rank == 6 and theta_coefficients is not None
    assert sum((a * b for a, b in zip(theta_coefficients, powers)), field.elem(0)) == theta
    tau_rhs = tau.p + [F(0)] * (6 - len(tau.p))
    tau_coefficients, tau_rank = solve_linear(basis_matrix, tau_rhs)
    assert tau_rank == 6 and tau_coefficients is not None
    assert sum((a * b for a, b in zip(tau_coefficients, powers)), field.elem(0)) == tau
    polynomial_value = field.elem(0)
    for coefficient in reversed(source['energy_minimal_polynomial']):
        polynomial_value = polynomial_value * energy + coefficient
    assert not polynomial_value
    # A synthetic singular field regression embeds the actual D6 four-variable
    # stationary system. This is a linear-algebra check, not a new coupling.
    pencil = [
        [F(527, 72), F(121, 360), F(-47, 108), F(17, 12) + 2 * theta / 3],
        [F(121, 360), F(6719, 1800), F(263, 540) - 2 * theta / 3, F(97, 900)],
        [F(-47, 108), F(263, 540) - 2 * theta / 3, F(503, 162), F(-71, 270)],
        [F(17, 12) + 2 * theta / 3, F(97, 900), F(-71, 270), F(1511, 450)],
    ]
    augmented = [[field.elem(value.p) if isinstance(value, helper.Elem) else field.elem(value)
                  for value in row] + [field.elem(0)] for row in pencil]
    augmented.append([field.elem(0) for _ in range(5)])
    rhs = [field.elem(value) for value in (F(10, 3), F(26, 15), F(10, 9), F(26, 15), F(0))]
    solution, singular_rank = solve_linear(augmented, rhs)
    assert singular_rank == 4 and solution is not None
    assert sum((a * b for a, b in zip(rhs, solution)), field.elem(0)) == energy
    rhs[-1] = field.elem(1)
    incompatible, inconsistent_rank = solve_linear(augmented, rhs)
    assert incompatible is None and inconsistent_rank == 4
    return dict(
        field_degree=rank,
        theta_as_polynomial_in_energy=list(map(str, theta_coefficients)),
        tau_as_polynomial_in_energy=list(map(str, tau_coefficients)),
        energy_annihilator_checked=True,
        synthetic_singular_field_rank=singular_rank,
        synthetic_singular_field_energy_matches=True,
        synthetic_nonestimable_charge_rejected=True,
    )


def singular_coupling_checks(source):
    component = [0] * 3 + [1] * 3 + [0] * 5 + [1] * 5
    laplacian = [[F(0) for _ in range(48)] for _ in range(48)]
    margins = [[F(0) for _ in range(48)] for _ in range(2)]
    cells = {}
    adjacency = [set() for _ in range(48)]
    for states in product(range(16), repeat=3):
        if len({component[state] for state in states}) != 1:
            continue
        layer = sum(state >= 6 for state in states)
        if layer not in (1, 2):
            continue
        weight = F(1, 135) if layer == 1 else F(7, 225)
        cells[states] = weight
        edge = [16 * mode + state for mode, state in enumerate(states)]
        for vertex in edge:
            margins[layer - 1][vertex] += weight
            laplacian[vertex][vertex] += 2 * weight
            for other in edge:
                if vertex != other:
                    laplacian[vertex][other] -= weight
                    adjacency[vertex].add(other)
    assert len(cells) == 720 and sum(cells.values()) == 16
    for vertex in range(48):
        assert margins[0][vertex] == (F(2, 9) if vertex % 16 < 6 else F(1, 15))
        assert margins[0][vertex] + margins[1][vertex] == 1
        assert laplacian[vertex][vertex] == 2 and sum(laplacian[vertex]) == 0
    components = []
    remaining = set(range(48))
    while remaining:
        pending = [min(remaining)]
        connected = set(pending)
        while pending:
            vertex = pending.pop()
            for other in adjacency[vertex] - connected:
                connected.add(other)
                pending.append(other)
        assert all(sum(vertex // 16 == mode for vertex in connected) == 8 for mode in range(3))
        components.append(sorted(connected))
        remaining -= connected
    assert len(components) == 2
    marked = ({0, 3, 4, 6}, {0, 1, 3, 11}, {0, 3, 6, 11})
    charges = [F(int(state in marked[mode])) - (F(4, 9) if state < 6 else F(2, 15))
               for mode in range(3) for state in range(16)]
    populations = []
    for mode in range(3):
        populations.append([sum(state < 6 and state not in marked[mode] for state in range(16)),
                            sum(state < 6 and state in marked[mode] for state in range(16)),
                            sum(state >= 6 and state not in marked[mode] for state in range(16)),
                            sum(state >= 6 and state in marked[mode] for state in range(16))])
        assert sum(charges[16 * mode:16 * (mode + 1)]) == 0
    assert populations == [[3, 3, 9, 1], [3, 3, 9, 1], [4, 2, 8, 2]]
    assert all(sum(charges[vertex] for vertex in connected) == 0 for connected in components)
    pairs = [(16 * mode + state, 16 * mode + 15) for mode in range(3) for state in range(15)]
    matrix = [[laplacian[i][j] - laplacian[i][last_j] - laplacian[last_i][j] + laplacian[last_i][last_j]
               for j, last_j in pairs] for i, last_i in pairs]
    rhs = [charges[i] - charges[last_i] for i, last_i in pairs]
    assert all(matrix[i][i] == 4 for i in range(45))
    assert all((45 * value).denominator == 1 for value in rhs)
    denominator = 675
    integer_matrix = [[value * denominator for value in row] for row in matrix]
    assert all(value.denominator == 1 for row in integer_matrix for value in row)
    indices, principal_determinant = positive_principal_block(integer_matrix)
    solution, rank = solve_linear(matrix, rhs)
    assert rank == 44 == len(indices) and solution is not None
    physical_solution = [F(0) for _ in range(48)]
    for (i, last_i), value in zip(pairs, solution):
        physical_solution[i] += value
        physical_solution[last_i] -= value
    assert all(sum(a * b for a, b in zip(row, physical_solution)) == value
               for row, value in zip(laplacian, charges))
    energy = sum(a * b for a, b in zip(rhs, solution))
    assert energy == sum(a * b for a, b in zip(charges, physical_solution))
    low, high = map(F, source['energy_interval'])
    assert energy > high
    principal = [[matrix[i][j] for j in indices] for i in indices]
    principal_rhs = [rhs[i] for i in indices]
    principal_solution, principal_rank = solve_linear(principal, principal_rhs)
    assert principal_rank == rank and principal_solution is not None
    assert sum(a * b for a, b in zip(principal_rhs, principal_solution)) == energy
    assert (2025 * principal_determinant) % energy.denominator == 0
    assert energy.denominator <= 2025 * principal_determinant <= 2025 * (4 * denominator) ** rank
    increments = {states: int(weight * denominator) for states, weight in cells.items()}
    assert all(F(increments[states], denominator) == weight for states, weight in cells.items())
    assert sum(increments.values()) == 16 * denominator and denominator % 45 == 0
    assert all((denominator * margins[layer][vertex]).denominator == 1
               for layer in range(2) for vertex in range(48))
    # Swap a high marked label across components. All global canonical category
    # populations remain fixed, but component charge sums cease to vanish.
    changed_charges = list(charges)
    changed_charges[6] -= 1
    changed_charges[11] += 1
    assert sorted(changed_charges[:16]) == sorted(charges[:16])
    changed_rhs = [changed_charges[i] - changed_charges[last_i] for i, last_i in pairs]
    incompatible, changed_rank = solve_linear(matrix, changed_rhs)
    assert incompatible is None and changed_rank == rank
    changed_sums = [sum(changed_charges[vertex] for vertex in connected) for connected in components]
    assert sorted(changed_sums) == [-1, 1]
    digest_text = ''.join(f'{a},{b},{c}:{value};' for (a, b, c), value in sorted(increments.items()))
    return dict(
        cells=len(cells),
        total_mass='16',
        clearing_denominator=denominator,
        category_populations=populations,
        component_sizes=list(map(len, components)),
        full_rank_via_components=48 - len(components),
        restricted_rank=rank,
        principal_indices=indices,
        integer_principal_determinant=principal_determinant,
        energy=str(energy),
        energy_denominator=energy.denominator,
        strict_gap_against_D6_upper_endpoint=str(energy - high),
        principal_solution_matches=True,
        all_48_stationarity_equations=True,
        all_96_layer_margins=True,
        increment_step=denominator,
        integer_increment_mass=sum(increments.values()),
        integer_increment_sha256=hashlib.sha256(digest_text.encode()).hexdigest(),
        nonestimable_mutation_component_charges=list(map(str, changed_sums)),
        nonestimable_mutation_rejected=True,
    )


def main():
    signal.alarm(540)
    start = time.monotonic()
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE / 'verification.json')
    args = parser.parse_args()
    source_path = ROOT / 'experiments/round52_candidate_review/verification.json'
    source = json.loads(source_path.read_text())
    assert source['status'] == 'PASS_INDEPENDENT_LABELED_GLOBAL_REVIEW'
    assert source['energy_field_degree'] == 6
    result = dict(
        status='PASS',
        scope='Targeted exact field inclusion and genuine singular P coupling; universal NP53 theorems are analytical.',
        frozen_D6_source_sha256=hashlib.sha256(source_path.read_bytes()).hexdigest(),
        field=field_checks(source),
        singular_coupling=singular_coupling_checks(source),
        elapsed_seconds=time.monotonic() - start,
    )
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({
        'status': result['status'],
        'field_degree': result['field']['field_degree'],
        'singular_P_rank': result['singular_coupling']['restricted_rank'],
        'singular_P_energy': result['singular_coupling']['energy'],
        'nonestimable_mutations_rejected': 2,
        'elapsed_seconds': result['elapsed_seconds'],
        'output': str(args.output),
    }, indent=2))


if __name__ == '__main__':
    main()
