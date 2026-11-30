"""Exact checks for parallel uses of the uniformly switched three-site path."""

from fractions import Fraction as F
from itertools import product
import json
from math import isqrt


def parameters(n):
    m = 2**n
    h, r = divmod(m, 3)
    # Round m*sqrt(r/3) to the nearest integer without a floating-point root.
    floor = isqrt(m*m*r // 3)
    assert 3*floor**2 < m*m*r < 3*(floor+1)**2
    k = floor + int(4*m*m*r > 3*(2*floor+1)**2)
    assert 3*(2*k-1)**2 <= 4*m*m*r <= 3*(2*k+1)**2
    s, p = F(r, 3), F(k, m)
    assert s <= p <= 1
    return m, h, r, k, s, p


def constructive_error(n):
    m, _, r, _, s, p = parameters(n)
    secondary = (1-p)*(1-s/p)
    assert 0 <= r*secondary < s
    return F(r, m)*(1-s-secondary)


def check_enclosure(n):
    m, _, r, _, s, _ = parameters(n)
    error = constructive_error(n)
    # Compare the attainable error to 2r*(sqrt(s)-s)/m and its remainder
    # 3/(4m^3). Squaring uses only nonnegative rationals.
    high = s + m*error/(2*r)
    low = high - F(3, 8*r*m*m)
    assert high > 0 and high*high > s
    assert low <= 0 or low*low <= s
    return error


def replay(n):
    """Build all three local outputs on every input, independently of the error formula."""
    m, h, r, k, s, p = parameters(n)
    isolated_primary = s/p
    modes = list(product("LR", repeat=n))
    special = [("L",)*n] if r == 1 else [("L",)*n, ("R",)*n]
    ordinary = [modeset for modeset in modes if modeset not in special]
    constant = {word: i for i in range(3) for word in ordinary[i*h:(i+1)*h]}
    outputs = list(product(range(3), repeat=3))
    law = dict.fromkeys(outputs, F(0))

    def local_row(word, visible):
        if word in constant:
            return {constant[word]: F(1)}
        primary = special.index(word)
        if all(bit is None for bit in visible):
            return {primary: isolated_primary, 2: 1-isolated_primary}
        assert all(bit in (0, 1) for bit in visible)
        index = sum(bit << i for i, bit in enumerate(visible))
        return {primary if index < k else 2: F(1)}

    for word in modes:
        for bits in product(range(2), repeat=n):
            left = [bit if mode == "L" else None for mode, bit in zip(word, bits)]
            right = [bit if mode == "R" else None for mode, bit in zip(word, bits)]
            rows = [local_row(word, view) for view in (left, bits, right)]
            assert all(sum(row.values()) == 1 for row in rows)
            for (a, pa), (b, pb), (c, pc) in product(*(row.items() for row in rows)):
                law[a, b, c] += pa*pb*pc/(m*m)
    assert sum(law.values()) == 1
    error = sum(abs(mass - (F(1, 3) if a == b == c else 0))
                for (a, b, c), mass in law.items())/2
    assert error == constructive_error(n)
    return {"uses": n, "equiprobable_inputs": m*m, "tested_output_triples": len(law),
            "diagonal": [str(law[i, i, i]) for i in range(3)], "attained_tv": str(error)}


def count_patterns(n):
    """Check the integer surplus step for every assignment of weak/strong counts."""
    m, h, r, *_ = parameters(n)
    tested = 0
    for weak in range(m+1):
        for k0 in range(m-weak+1):
            for k1 in range(m-weak-k0+1):
                counts = (k0, k1, m-weak-k0-k1)
                excess = sum(k-h for k in counts if k > h)
                caps = sum(3*(k-h)-r for k in counts if k > h)
                assert excess >= r-weak
                assert caps >= (3-r)*excess
                tested += 1
    return tested


def verify():
    checks = range(1, 257)
    for n in checks:
        check_enclosure(n)
    examples = [replay(n) for n in range(1, 7)]
    assert constructive_error(1) == F(1, 3)
    assert constructive_error(2) == F(1, 8)
    # Previous exact optimum at n=2 lies strictly inside the interval.
    s = F(1, 3)
    assert (s + 4*F(71, 576)/2)**2 > s and F(71, 576) < constructive_error(2)
    return {"status": "PASS", "checked_blocklengths": [checks.start, checks.stop-1],
            "error_remainder_upper": "3/(4*(2^n)^3)",
            "count_patterns_by_uses": {n: count_patterns(n) for n in range(1, 6)},
            "independent_full_law_replays": examples}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the certificate checks.")
    print(json.dumps(verify(), indent=2, sort_keys=True))
