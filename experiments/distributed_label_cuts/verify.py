#!/usr/bin/env python3
"""Exact checks of cut ranks and Euclidean prices for distributed labels."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, combinations_with_replacement, product
import json
from math import isqrt


def matrix_rank(rows, *, binary):
    """Row elimination over F_2 or Q. The input matrices have integer entries."""
    matrix = [[x % 2 if binary else Fraction(x) for x in row] for row in rows]
    height, width = len(matrix), len(matrix[0])
    rank = 0
    for col in range(width):
        pivot = next((r for r in range(rank, height) if matrix[r][col]), None)
        if pivot is None:
            continue
        matrix[rank], matrix[pivot] = matrix[pivot], matrix[rank]
        for r in range(rank + 1, height):
            if not matrix[r][col]:
                continue
            factor = 1 if binary else matrix[r][col] / matrix[rank][col]
            for j in range(col, width):
                value = matrix[r][j] - factor * matrix[rank][j]
                matrix[r][j] = value % 2 if binary else value
        rank += 1
        if rank == height:
            break
    return rank


def flattening_ranks(support, dims):
    """Singleton versus the other two sites, in site order A,B,C."""
    ranks = []
    for site in range(3):
        left, right = [i for i in range(3) if i != site]
        rows = [[0] * (dims[left] * dims[right]) for _ in range(dims[site])]
        for term in support:
            rows[term[site]][term[left] * dims[right] + term[right]] += 1
        rank = matrix_rank(rows, binary=False)
        assert matrix_rank(rows, binary=True) == rank
        ranks.append(rank)
    return ranks


def switched_path():
    # Disjoint index blocks at every site, one active link per block.
    source = [(0, 0, 0), (1, 1, 0), (2, 2, 1), (2, 3, 2)]
    target = [(i, i, i) for i in range(3)]
    source_ranks = flattening_ranks(source, (3, 4, 3))
    target_ranks = flattening_ranks(target, (3, 3, 3))
    assert source_ranks == [3, 4, 3] and target_ranks == [3, 3, 3]

    sites = (0, 1, 2)
    lengths = [b - a for a, b in zip(sites, sites[1:])]
    width = max(sites) - min(sites)
    assert lengths == [1, 1] and width == 2
    # F is the additive spectral point, H = W log_2(F).
    # The two equal wire summands have F = 2**(1/2).
    # Squaring their sum compares positive prices using only integers.
    assert 2 * lengths[0] == width and lengths[0] == lengths[1]
    source_squared = len(lengths) ** 2 * 2
    target_squared = len(target) ** 2
    assert source_squared == 8 < target_squared == 9

    # Apply local basis maps, where None sends a basis vector to zero.
    maps = ((0, 0, 1), (0, None, 1, None), (0, 1, 1))
    output = Counter()
    for term in source:
        image = tuple(local[i] for local, i in zip(maps, term))
        if None not in image:
            output[image] += 1
    assert output == {(0, 0, 0): 1, (1, 1, 1): 1}
    # On the uniform preparation, just returning the mode is deterministic.
    mode = ((0, 0, 1), (0, 0, 1, 1), (0, 1, 1))
    readouts = Counter(tuple(local[i] for local, i in zip(mode, term)) for term in source)
    assert readouts == {(0, 0, 0): 2, (1, 1, 1): 2}
    return {"all_cuts_pass": all(s >= t for s, t in zip(source_ranks, target_ranks)),
            "cut_ranks_source": source_ranks, "cut_ranks_target": target_ranks,
            "edge_lengths": lengths, "site_width": width,
            "spectral_point_squared_source": source_squared,
            "spectral_point_squared_target": target_squared,
            "three_labels_excluded": source_squared < target_squared,
            "two_labels_realized": True}


def slice_histogram(support):
    counts = Counter()
    for mask in range(16):
        rows = [[0] * 4 for _ in range(4)]
        for a, b, c in support:
            if mask & (1 << a):
                rows[b][c] ^= 1
        counts[matrix_rank(rows, binary=True)] += 1
    return dict(sorted(counts.items()))


def triangle():
    source = [(2 * k + i, 2 * i + j, 2 * j + k)
              for i, j, k in product(range(2), repeat=3)]
    target = [(i, i, i) for i in range(4)]
    source_ranks = flattening_ranks(source, (4, 4, 4))
    target_ranks = flattening_ranks(target, (4, 4, 4))
    assert source_ranks == target_ranks == [4, 4, 4]
    src_hist, dst_hist = slice_histogram(source), slice_histogram(target)
    assert src_hist == {0: 1, 2: 9, 4: 6}
    assert dst_hist == {0: 1, 1: 4, 2: 6, 3: 4, 4: 1}
    sites = ((0, 0), (3, 0), (0, 4))
    lengths = [distance(sites[i], sites[j]) for i, j in combinations(range(3), 2)]
    source_price = sum(lengths)
    target_price = 2 * mean_width(sites)
    assert lengths == [3, 4, 5] and source_price == target_price == 12
    return {"cut_ranks_source": source_ranks, "cut_ranks_target": target_ranks,
            "price_source": source_price, "price_target": target_price,
            "binary_slice_ranks_source": src_hist, "binary_slice_ranks_target": dst_hist}


def distance(p, q):
    squared = sum((u - v) ** 2 for u, v in zip(p, q))
    root = isqrt(squared)
    assert root * root == squared
    return root


def mean_width(vertices):
    """Normalized planar mean width = half perimeter, vertices in hull order."""
    perimeter = sum(distance(p, vertices[(i + 1) % len(vertices)])
                    for i, p in enumerate(vertices))
    assert perimeter % 2 == 0
    return perimeter // 2


def rectangle():
    coords = ((0, 0), (3, 0), (3, 4), (0, 4))
    subsets = [s for s in range(1, 16) if s.bit_count() >= 2]
    pairs = [s for s in subsets if s.bit_count() == 2]
    cuts = list(range(1, 15, 2))  # Choose the side containing A.
    crosses = {s: tuple(int(bool(s & c) and bool(s & ~c)) for c in cuts)
               for s in subsets}
    # Geometry computed from coordinates, independently of the cut tests.
    widths = {s: mean_width([v for i, v in enumerate(coords) if s & (1 << i)])
              for s in subsets}
    weights = (1, 2, 0, 1, 1, 1, 1)
    for s in subsets:
        assert widths[s] == sum(w * bit for w, bit in zip(weights, crosses[s]))

    tested = cut_pass = geometry_pass = separated = 0
    demands = [parts for n in range(3)
               for parts in combinations_with_replacement(subsets, n)]
    for mask in range(1 << len(pairs)):
        edges = [s for i, s in enumerate(pairs) if mask & (1 << i)]
        capacities = [sum(crosses[s][i] for s in edges) for i in range(len(cuts))]
        budget = sum(widths[s] for s in edges)
        for parts in demands:
            ranks_pass = all(cap >= sum(crosses[s][i] for s in parts)
                             for i, cap in enumerate(capacities))
            price_pass = budget >= sum(widths[s] for s in parts)
            tested += 1
            cut_pass += ranks_pass
            geometry_pass += price_pass
            separated += ranks_pass and not price_pass
    assert len(cuts) == 7 and len(demands) == 78
    assert (tested, cut_pass, geometry_pass, separated) == (4992, 1849, 3564, 0)
    return {"networks": 1 << len(pairs), "demand_multisets": len(demands),
            "cuts": len(cuts), "cut_masks": cuts, "cut_weights": weights,
            "tested": tested, "all_cuts_pass": cut_pass, "geometry_pass": geometry_pass,
            "cuts_pass_geometry_excludes": separated}


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so that every certificate check is enabled.")
    print(json.dumps({"rectangle": rectangle(), "triangle": triangle(),
                      "switched_path": switched_path(), "status": "PASS"},
                     indent=2, sort_keys=True))
