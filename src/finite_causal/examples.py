"""Explicit rational models used by the archived experiments."""

from fractions import Fraction as F

from .core import Transducer


def repeated_bit(horizon: int) -> Transducer:
    """Emit a fair hidden bit, then answer whether each current action equals it."""
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1:
        raise ValueError("positive integer horizon required")
    first = {(s, u): {(s, s): 1} for s in (0, 1) for u in (0, 1)}
    read = {(s, u): {(int(s == u), s): 1} for s in (0, 1) for u in (0, 1)}
    return Transducer.from_mapping(states=(0, 1), actions=(0, 1), observations=(0, 1),
                                  initial={0: F(1, 2), 1: F(1, 2)},
                                  kernels=[first] + [read] * (horizon - 1), name="repeated_bit")


def independent_guesses(probability_zero) -> Transducer:
    """One state; fresh independent guess at each step, no persistent random seed."""
    probability_zero = tuple(probability_zero)
    if not probability_zero:
        raise ValueError("at least one guess required")
    layers = []
    for t, p in enumerate(probability_zero):
        if isinstance(p, bool) or not isinstance(p, (int, F)) or not 0 <= p <= 1:
            raise ValueError("rational probabilities in [0,1] required")
        row = {}
        for u in (0, 1):
            if t == 0:
                row[0, u] = {(0, 0): p, (1, 0): 1 - p}
            else:
                success = p if u == 0 else 1 - p
                row[0, u] = {(1, 0): success, (0, 0): 1 - success}
        layers.append(row)
    return Transducer.from_mapping(states=(0,), actions=(0, 1), observations=(0, 1),
                                  initial={0: 1}, kernels=layers, name="independent_guesses")


def abc_control(preparation: str) -> Transducer:
    """Initial visible C=0 is supplied as fixed context for preparations a and b.

    The single emitted observation is C after one deterministic transition.
    No preparation label is given to the predictor.
    """
    if preparation not in ("a", "b"):
        raise ValueError("this control permits only preparations a and b, both with C=0")
    transition = {"a": "a", "b": "c", "c": "b"}
    observation = {"a": 0, "b": 0, "c": 1}
    layer = {(s, 0): {(observation[nxt], nxt): 1} for s, nxt in transition.items()}
    return Transducer.from_mapping(states=("a", "b", "c"), actions=(0,), observations=(0, 1),
                                  initial={preparation: 1}, kernels=[layer], name="abc_" + preparation)


def fair_predictor() -> Transducer:
    return Transducer.from_mapping(states=(0,), actions=(0,), observations=(0, 1),
                                  initial={0: 1}, kernels=[{(0, 0): {(0, 0): F(1, 2),
                                                                           (1, 0): F(1, 2)}}],
                                  name="fair_predictor")


def challenge_pair(d: int, horizon: int):
    """Successive fresh d-way challenges; final discrepancy only after all matches.

    P uses d+1 states (last challenge or failed); Q one. Time is public and
    uncharged. Observations have max(d,2) symbols so the terminal bit exists.
    """
    if (isinstance(d, bool) or isinstance(horizon, bool) or not isinstance(d, int) or d < 1
            or not isinstance(horizon, int) or horizon < 2):
        raise ValueError("d>=1 and horizon>=2 required")
    states, actions, observations = tuple(range(d + 1)), tuple(range(d)), tuple(range(max(d, 2)))
    failed = d
    p_layers, q_layers = [], []
    for t in range(horizon):
        rows = {}
        for s in states:
            for u in actions:
                alive = t == 0 or (s != failed and u == s)
                if t == horizon - 1:
                    rows[s, u] = {(int(alive), failed): 1}
                else:
                    rows[s, u] = {(y, y if alive else failed): F(1, d) for y in range(d)}
        p_layers.append(rows)
        q_layers.append({(0, u): ({(0, 0): 1} if t == horizon - 1 else
                                 {(y, 0): F(1, d) for y in range(d)}) for u in actions})
    left = Transducer.from_mapping(states=states, actions=actions, observations=observations,
                                   initial={0: 1}, kernels=p_layers, name=f"challenge_{d}_{horizon}")
    right = Transducer.from_mapping(states=(0,), actions=actions, observations=observations,
                                    initial={0: 1}, kernels=q_layers, name="challenge_baseline")
    return left, right


def revealed_table(table) -> Transducer:
    """Fair first bit stored in two states; deterministic terminal bit table[s][u]."""
    first = {(s, u): {(s, s): 1} for s in (0, 1) for u in (0, 1)}
    second = {(s, u): {(table[s][u], s): 1} for s in (0, 1) for u in (0, 1)}
    return Transducer.from_mapping(states=(0, 1), actions=(0, 1), observations=(0, 1),
                                  initial={0: F(1, 2), 1: F(1, 2)}, kernels=[first, second])
