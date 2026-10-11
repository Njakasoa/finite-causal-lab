"""Build exact structural data for SP51; no numerical search."""
from itertools import product
from pathlib import Path
import json
import signal

HERE = Path(__file__).resolve().parent


def build():
    ranks = [dict(motif=m, epsilon_h=e, L_h=L, other_n=n, rank=6)
             for m, e, L, n in product(('1000', '1110'), (0, 1), (0, 1), (0, 1, 2))]
    insertions = [dict(epsilon=e, L=L, old_n=n, new_n=k,
                       coefficients=[k-n, n-k, -1, 1])
                  for e, L, n, k in product((0, 1), (0, 1), (0, 1, 2), (0, 1, 2)) if n != k]
    collisions = []
    for motif, eh, lh, J, e, L in product(('1000', '1110'), (0, 1), (0, 1), (0, 1), (0, 1), (0, 1)):
        # Polynomial order is 1,a,b,ab. This builder derives signs from the known fractional remainder interval.
        q = [0, e, L, -1] if motif == '1000' else [0, e-1, L-1, 1]
        sign_q = (-1 if e == L == 0 else 1) if motif == '1000' else (1 if e == L == 1 else -1)
        direction = 1-2*lh
        coeff = [direction*(eh-J), direction*q[1], direction*q[2], direction*q[3]]
        lo_q, hi_q = (-1, 0) if sign_q < 0 else (0, 1)
        if direction < 0:
            lo_q, hi_q = -hi_q, -lo_q
        lower = direction*(eh-J)+lo_q
        upper = direction*(eh-J)+hi_q
        collisions.append(dict(motif=motif, epsilon_h=eh, L_h=lh, J=J, K=1-lh,
                               epsilon=e, L=L, t_coefficients=coeff,
                               t_open_interval=[lower, upper], admissible_t_positive=(lower >= 0)))
    doubles = []
    for motif, eh, lh, J in product(('1000', '1110'), (0, 1), (0, 1), (0, 1)):
        rows = [r for r in collisions if (r['motif'], r['epsilon_h'], r['L_h'], r['J']) == (motif, eh, lh, J)
                and (r['epsilon'], r['L']) in ((1, 0), (0, 1))]
        if all(r['admissible_t_positive'] for r in rows):
            coeff = rows[0]['t_coefficients']
            doubles.append(dict(motif=motif, epsilon_h=eh, L_h=lh, J=J, K=1-lh,
                                t_on_a_equals_b=[coeff[0], coeff[1]+coeff[2], coeff[3]]))
    return dict(schema='finite-causal/single-pair-support-reduction/v1', base='07b583de96f03697749ddab4869eb40cb4fe0052',
                scope='Exact structural identities only. No margin feasibility, energy obstruction, irrationality, or general rationality claim.',
                rank_cases=ranks, insertion_directions=insertions, collisions=collisions, double_collisions=doubles)


if __name__ == '__main__':
    signal.alarm(540)
    document = build()
    (HERE/'certificate.json').write_text(json.dumps(document, indent=2)+'\n')
    print(json.dumps({k: len(document[k]) for k in ('rank_cases', 'insertion_directions', 'collisions', 'double_collisions')}))
