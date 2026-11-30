"""Exact deterministic threshold protocol for a shared trit on the switched path."""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from itertools import product
import json
from math import isqrt


@dataclass(frozen=True)
class Thresholds:
    n: int
    left_bits: int
    left_cut: int
    right_cut: int

    @classmethod
    def for_length(cls, n):
        if n < 3:
            raise ValueError("The mixed-mode protocol requires n >= 3.")
        m = 2**n
        r = m % 3
        k = n // 3
        # ceil(2**k sqrt(r/3)), including a possible exact square.
        left = 1 + isqrt((r * 2**(2*k) - 1) // 3)
        # ceil(2**(n-k) (r/3) / (left/2**k)).
        right = (r*m + 3*left - 1) // (3*left)
        return cls(n, k, left, right)


def check_rounding(cuts):
    """Check the two ceilings and the finite error bounds using rational squares."""
    m = 2**cuts.n
    r = m % 3
    s = Fraction(r, 3)
    left_size = 2**cuts.left_bits
    right_size = m // left_size
    left, right = cuts.left_cut, cuts.right_cut
    assert 1 <= left <= left_size and 1 <= right <= right_size
    assert 3*(left-1)**2 < r*left_size**2 <= 3*left**2
    assert 3*left*(right-1) < r*m <= 3*left*right
    p = Fraction(left, left_size)
    v = Fraction(right, right_size)
    secondary = (1-p)*(1-v)
    assert s <= p*v and 0 <= r*secondary < s
    assert p > Fraction(1, 2) and 0 <= v-s/p < Fraction(1, right_size)

    # The identity for the secondary deficit has -2*sqrt(s) on each side.
    assert 1+s-secondary == p+s/p + (1-p)*(v-s/p)
    scaled_error = r*(1-s-secondary)
    # Scaled lower coefficient is C = 2*r*(sqrt(s)-s).
    shifted = scaled_error + 2*r*s
    assert shifted > 0 and shifted**2 > 4*r*r*s

    # The sharper finite bound in the proof uses 1/(sqrt(s)*left_size**2).
    rational_part = shifted - Fraction(r, right_size)
    root_coefficient = 2*r + r/(s*left_size**2)
    assert rational_part <= 0 or rational_part**2 <= s*root_coefficient**2
    cap = r*(Fraction(2, left_size**2) + Fraction(1, right_size))
    assert shifted <= cap or (shifted-cap)**2 <= 4*r*r*s
    # This cube is equivalent to cap/m < 12*m**(-5/3).
    assert cap**3 * m**2 < 12**3
    return scaled_error/m


def word_protocol(cuts):
    """Assign ordinary words and the exceptional primary labels lexicographically."""
    words = list(product("LR", repeat=cuts.n))
    h, r = divmod(len(words), 3)
    reserved = [word for word in words if word.count("L") == cuts.left_bits][:r]
    assert len(reserved) == r
    exceptional = {word: i for i, word in enumerate(reserved)}
    ordinary = [word for word in words if word not in exceptional]
    constant = {word: i//h for i, word in enumerate(ordinary)}
    assert Counter(constant.values()) == {0: h, 1: h, 2: h}
    return words, exceptional, constant


def register(bits):
    return sum(bit << i for i, bit in enumerate(bits))


def end_output(primary, incident_bits, cut):
    return primary if register(incident_bits) < cut else 2


def centre_output(primary, word, bits, cuts):
    left = register(bit for mode, bit in zip(word, bits) if mode == "L")
    right = register(bit for mode, bit in zip(word, bits) if mode == "R")
    return primary if left < cuts.left_cut and right < cuts.right_cut else 2


def replay(n):
    cuts = Thresholds.for_length(n)
    words, exceptional, constant = word_protocol(cuts)
    counts = Counter()
    for word in words:
        for bits in product(range(2), repeat=n):
            if word in constant:
                outcome = (constant[word],)*3
            else:
                primary = exceptional[word]
                left_bits = [bit for mode, bit in zip(word, bits) if mode == "L"]
                right_bits = [bit for mode, bit in zip(word, bits) if mode == "R"]
                outcome = (end_output(primary, left_bits, cuts.left_cut),
                           centre_output(primary, word, bits, cuts),
                           end_output(primary, right_bits, cuts.right_cut))
            counts[outcome] += 1

    m = 2**n
    h, r = divmod(m, 3)
    lsize = 2**cuts.left_bits
    rsize = m // lsize
    a, b = cuts.left_cut, cuts.right_cut
    predicted = Counter({(i, i, i): h*m for i in range(3)})
    for i in range(r):
        predicted[i, i, i] += a*b
        predicted[i, 2, 2] += a*(rsize-b)
        predicted[2, 2, i] += (lsize-a)*b
        predicted[2, 2, 2] += (lsize-a)*(rsize-b)
    triples = list(product(range(3), repeat=3))
    assert sum(counts.values()) == m*m
    assert all(counts[t] == predicted[t] for t in triples)
    target = {(i, i, i): Fraction(1, 3) for i in range(3)}
    error = sum(abs(Fraction(counts[t], m*m) - target.get(t, 0)) for t in triples)/2
    assert error == check_rounding(cuts)
    return {
        "uses": n, "equiprobable_inputs": m*m, "tested_output_triples": len(triples),
        "left_bits": cuts.left_bits, "left_cut": a, "right_cut": b,
        "exceptional_words": ["".join(word) for word in exceptional],
        "diagonal": [str(Fraction(counts[i, i, i], m*m)) for i in range(3)],
        "attained_tv": str(error),
    }


def verify():
    # Write n=3k+j. Cubing the rational cap eliminates every fractional power
    # and k cancels out. Checking all residues proves the uniform factor 12.
    for j in range(3):
        assert (2 + Fraction(1, 2**j))**3 * 2**(2*j) < 6**3
    checks = range(3, 257)
    for n in checks:
        check_rounding(Thresholds.for_length(n))
    return {
        "status": "PASS",
        "checked_blocklengths": [checks.start, checks.stop-1],
        "error_remainder_upper": "12*(2^n)^(-5/3)",
        "independent_full_law_replays": [replay(n) for n in range(3, 7)],
    }


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable the certificate checks.")
    print(json.dumps(verify(), indent=2, sort_keys=True))
