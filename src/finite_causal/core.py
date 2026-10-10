"""A bounded, exact reference implementation, using only the standard library.

Interface: at step t, the controller chooses u from the past transcript, then
K_t[s][u][y][s_next] produces y and the next hidden state jointly. The transcript
contains every (action, observation) pair. The controller has perfect recall of
this transcript; the environment's memory is precisely its hidden state and t.
The initial probability vector is the preparation. No preparation label, initial
observation, public seed, or extra memory is implicitly available. An observed
preparation label must be conditioned on externally, with a separate comparison
for each label. The two hypotheses share one controller and the same interface.

The supremum over randomized controllers equals a maximum over deterministic
ones: sample a complete private random tape before the experiment. Each tape
fixes a deterministic history policy, with mixing weights independent of the
hypothesis. The induced laws are common mixtures, and convexity of total
variation bounds their distance by the largest deterministic-policy distance.
This statement does not give the controller access to the true hypothesis.

The dynamic program propagates unnormalized hidden-state masses. Its terminal
cost is half the absolute difference of the two total masses; at earlier steps
it maximizes over actions and sums child costs over observations. Separate
normalization would discard branch probabilities and give a different problem.
These exact calculations are computational verification, not a compiled proof.
"""

from collections.abc import Callable, Hashable, Mapping, Sequence
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from itertools import product
from typing import TypeAlias

State: TypeAlias = Hashable
Action: TypeAlias = Hashable
Observation: TypeAlias = Hashable
History: TypeAlias = tuple[tuple[Action, Observation], ...]
Rational: TypeAlias = int | Fraction
Vector: TypeAlias = tuple[Fraction, ...]
Policy: TypeAlias = Mapping[History, Action] | Callable[[History], Action]
Law: TypeAlias = dict[History, Fraction]


class SearchLimitExceeded(RuntimeError):
    """A configured finite search budget was exceeded; no conclusion follows."""


def _budget(value: int, name: str) -> None:
    if not isinstance(value, int) or isinstance(value, bool) or value < 1:
        raise ValueError(f"{name} must be a positive integer")


def _rational(value: Rational, where: str) -> Fraction:
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"{where}: expected int or Fraction, got {type(value).__name__}")
    result = Fraction(value)
    if result < 0:
        raise ValueError(f"{where}: negative probability")
    return result


def _labels(values: Sequence[Hashable], where: str) -> tuple[Hashable, ...]:
    result = tuple(values)
    if not result:
        raise ValueError(f"{where}: alphabet must be nonempty")
    try:
        distinct = len(set(result))
    except TypeError as exc:
        raise TypeError(f"{where}: labels must be hashable") from exc
    if distinct != len(result):
        raise ValueError(f"{where}: duplicate labels")
    return result


@dataclass(frozen=True)
class Transducer:
    """Finite T-layer model, dense axes: kernels[t][state][action][y][next].

    Construction freezes sequences into tuples and validates every row,
    including unreachable rows. Only integers and Fraction probabilities are
    accepted: floats, booleans, decimal strings, and Decimal are rejected.
    T=0 is permitted and produces only the empty transcript.
    """

    states: tuple[State, ...]
    actions: tuple[Action, ...]
    observations: tuple[Observation, ...]
    initial: Vector
    kernels: tuple
    name: str = ""

    def __post_init__(self) -> None:
        for field in ("states", "actions", "observations"):
            object.__setattr__(self, field, _labels(getattr(self, field), field))
        n, m, k = len(self.states), len(self.actions), len(self.observations)
        initial = tuple(_rational(p, "initial") for p in self.initial)
        if len(initial) != n or sum(initial) != 1:
            raise ValueError("initial: wrong dimension or total probability != 1")
        layers = []
        for t, layer in enumerate(self.kernels):
            if len(layer) != n:
                raise ValueError(f"layer {t}: wrong state dimension")
            state_rows = []
            for s, state_row in enumerate(layer):
                if len(state_row) != m:
                    raise ValueError(f"layer {t}, state {s}: wrong action dimension")
                action_rows = []
                for u, row in enumerate(state_row):
                    if len(row) != k or any(len(outcome) != n for outcome in row):
                        raise ValueError(f"layer {t}, state {s}, action {u}: wrong outcome dimension")
                    frozen = tuple(tuple(_rational(p, f"kernel[{t},{s},{u}]")
                                         for p in outcome) for outcome in row)
                    if sum(sum(outcome) for outcome in frozen) != 1:
                        raise ValueError(f"kernel[{t},{s},{u}]: row probability != 1")
                    action_rows.append(frozen)
                state_rows.append(tuple(action_rows))
            layers.append(tuple(state_rows))
        object.__setattr__(self, "initial", initial)
        object.__setattr__(self, "kernels", tuple(layers))

    @property
    def horizon(self) -> int:
        return len(self.kernels)

    def with_initial(self, initial: Sequence[Rational], *, name: str | None = None) -> "Transducer":
        """Return the same kernel with a different explicitly supplied preparation."""
        return Transducer(self.states, self.actions, self.observations, tuple(initial),
                          self.kernels, self.name if name is None else name)

    @classmethod
    def from_mapping(cls, *, states: Sequence[State], actions: Sequence[Action],
                     observations: Sequence[Observation], initial: Mapping[State, Rational],
                     kernels: Sequence[Mapping[tuple[State, Action], Mapping[tuple[Observation, State], Rational]]],
                     name: str = "") -> "Transducer":
        """Build sparse outcomes; all (state, action) rows must be supplied.

        An omitted initial state or outcome means exact zero. Unknown labels,
        omitted rows, and invalid probabilities are errors, never repaired.
        """
        states = _labels(states, "states")
        actions = _labels(actions, "actions")
        observations = _labels(observations, "observations")
        expected_rows = set(product(states, actions))
        expected_outcomes = set(product(observations, states))
        if not set(initial).issubset(states):
            raise ValueError("initial: unknown state label")
        dense = []
        for layer in kernels:
            if set(layer) != expected_rows:
                raise ValueError("kernel: missing or unknown (state, action) row")
            if any(not set(row).issubset(expected_outcomes) for row in layer.values()):
                raise ValueError("kernel: unknown outcome label")
            dense.append(tuple(tuple(tuple(tuple(layer[s, u].get((y, nxt), 0)
                                                 for nxt in states) for y in observations)
                                     for u in actions) for s in states))
        return cls(states, actions, observations, tuple(initial.get(s, 0) for s in states),
                   tuple(dense), name)


@dataclass(frozen=True)
class DistanceResult:
    """Exact value and an attaining deterministic controller, with raw laws.

    Policies contain all histories reachable under either hypothesis (and may
    contain more). No choice on a history null under both models is needed.
    `nodes_evaluated` counts DP nodes or candidate policies/action sequences.
    """

    distance: Fraction
    policy: dict[History, Action]
    left_law: Law
    right_law: Law
    nodes_evaluated: int

    def verify(self, left: Transducer, right: Transducer) -> bool:
        """Verify attainment by forward propagation; this alone is not an upper bound."""
        _compatible(left, right)
        return (self.left_law == transcript_law(left, self.policy)
                and self.right_law == transcript_law(right, self.policy)
                and self.distance == total_variation(self.left_law, self.right_law))


def _compatible(left: Transducer, right: Transducer) -> None:
    if (left.actions != right.actions or left.observations != right.observations
            or left.horizon != right.horizon):
        raise ValueError("models must share ordered action/observation alphabets and horizon")


def _advance(model: Transducer, t: int, masses: Vector, action: int, y: int) -> Vector:
    return tuple(sum((masses[s] * model.kernels[t][s][action][y][nxt]
                      for s in range(len(model.states))), Fraction(0))
                 for nxt in range(len(model.states)))


def _action(policy: Policy, history: History, model: Transducer) -> tuple[Action, int]:
    try:
        label = policy(history) if callable(policy) else policy[history]
    except KeyError as exc:
        raise ValueError(f"policy undefined on reachable history {history!r}") from exc
    try:
        return label, model.actions.index(label)
    except ValueError as exc:
        raise ValueError(f"policy chooses an unknown action: {label!r}") from exc


def transcript_law(model: Transducer, policy: Policy, *, max_histories: int = 1_000_000) -> Law:
    """Propagate a deterministic policy; omit null leaves and bound prefix count."""
    _budget(max_histories, "max_histories")
    seen = 1
    current = {(): model.initial}
    for t in range(model.horizon):
        following = {}
        for history, masses in current.items():
            label, u = _action(policy, history, model)
            for yi, y in enumerate(model.observations):
                advanced = _advance(model, t, masses, u, yi)
                if any(advanced):
                    seen += 1
                    if seen > max_histories:
                        raise SearchLimitExceeded(f"transcript law exceeded {max_histories} prefixes")
                    following[history + ((label, y),)] = advanced
        current = following
    return {history: sum(masses, Fraction(0)) for history, masses in current.items()}


def total_variation(left: Mapping[Hashable, Rational], right: Mapping[Hashable, Rational]) -> Fraction:
    """TV of two normalized, nonnegative finite laws, checked with exact arithmetic."""
    left = {key: _rational(value, "left law") for key, value in left.items()}
    right = {key: _rational(value, "right law") for key, value in right.items()}
    if sum(left.values()) != 1 or sum(right.values()) != 1:
        raise ValueError("total_variation expects two normalized laws")
    return sum((abs(left.get(key, 0) - right.get(key, 0))
                for key in left.keys() | right.keys()), Fraction(0)) / 2


def _result(left: Transducer, right: Transducer, policy: dict[History, Action],
            nodes: int, expected: Fraction | None = None) -> DistanceResult:
    p, q = transcript_law(left, policy), transcript_law(right, policy)
    value = total_variation(p, q)
    if expected is not None and value != expected:
        raise AssertionError("DP value disagrees with independent forward propagation")
    return DistanceResult(value, policy, p, q, nodes)


def adaptive_distance(left: Transducer, right: Transducer, *, max_nodes: int = 1_000_000) -> DistanceResult:
    """Exact maximum observable TV over all common adaptive history controllers.

    Finite search, exponential in the worst case. `max_nodes` bounds both distinct
    DP nodes and prefixes in the extracted certificate, not an approximation.
    Forward laws additionally use the default transcript_law prefix budget.
    A budget exception establishes neither equivalence nor separation. Ties use
    the first action in the interface.
    """
    _compatible(left, right)
    _budget(max_nodes, "max_nodes")
    nodes = 0

    @lru_cache(maxsize=None)
    def solve(t: int, alpha: Vector, beta: Vector) -> tuple[Fraction, int]:
        nonlocal nodes
        nodes += 1
        if nodes > max_nodes:
            raise SearchLimitExceeded(f"adaptive search exceeded {max_nodes} DP nodes")
        if t == left.horizon:
            return abs(sum(alpha) - sum(beta)) / 2, 0
        if not any(alpha) and not any(beta):
            return Fraction(0), 0
        best, best_u = Fraction(-1), 0
        for u in range(len(left.actions)):
            value = sum((solve(t + 1, _advance(left, t, alpha, u, y),
                               _advance(right, t, beta, u, y))[0]
                         for y in range(len(left.observations))), Fraction(0))
            if value > best:
                best, best_u = value, u
        return best, best_u

    value, _ = solve(0, left.initial, right.initial)
    policy: dict[History, Action] = {}
    prefixes = 0

    def extract(t: int, history: History, alpha: Vector, beta: Vector) -> None:
        nonlocal prefixes
        if not any(alpha) and not any(beta):
            return
        prefixes += 1
        if prefixes > max_nodes:
            raise SearchLimitExceeded(f"policy certificate exceeded {max_nodes} prefixes")
        if t == left.horizon:
            return
        _, u = solve(t, alpha, beta)
        action = left.actions[u]
        policy[history] = action
        for yi, y in enumerate(left.observations):
            extract(t + 1, history + ((action, y),), _advance(left, t, alpha, u, yi),
                    _advance(right, t, beta, u, yi))

    extract(0, (), left.initial, right.initial)
    return _result(left, right, policy, nodes, value)


def open_loop_distance(left: Transducer, right: Transducer, *, max_sequences: int = 1_000_000) -> DistanceResult:
    """Exact maximum over fixed action sequences; no observation feedback."""
    _compatible(left, right)
    _budget(max_sequences, "max_sequences")
    count = len(left.actions) ** left.horizon
    if count > max_sequences:
        raise SearchLimitExceeded(f"open-loop search needs {count} action sequences")
    best: DistanceResult | None = None
    for sequence in product(left.actions, repeat=left.horizon):
        policy: dict[History, Action] = {}

        def choose(history: History) -> Action:
            action = sequence[len(history)]
            policy[history] = action
            return action

        p, q = transcript_law(left, choose), transcript_law(right, choose)
        candidate = DistanceResult(total_variation(p, q), policy, p, q, count)
        if best is None or candidate.distance > best.distance:
            best = candidate
    assert best is not None
    return best


def brute_force_distance(left: Transducer, right: Transducer, *, max_policies: int = 1_000_000) -> DistanceResult:
    """Enumerate deterministic observation trees, independently of the DP.

    An observation-prefix tree suffices: under a deterministic policy, previous
    actions are themselves fixed functions of previous observations. There are
    |U|**(sum(|Y|**t for t<T)) trees; most become infeasible even at modest T.
    All trees are considered, including choices on zero-probability histories.
    """
    _compatible(left, right)
    _budget(max_policies, "max_policies")
    if len(left.actions) == 1:
        return open_loop_distance(left, right, max_sequences=max_policies)
    node_count = sum(len(left.observations) ** t for t in range(left.horizon))
    # Check before allocating the tree or constructing a potentially huge power.
    count = 1
    for _ in range(node_count):
        count *= len(left.actions)
        if count > max_policies:
            raise SearchLimitExceeded(f"brute-force search exceeds {max_policies} policies")
    nodes = [prefix for t in range(left.horizon)
             for prefix in product(left.observations, repeat=t)]
    best: DistanceResult | None = None
    for assignment in product(left.actions, repeat=len(nodes)):
        tree = dict(zip(nodes, assignment))
        policy: dict[History, Action] = {}

        def choose(history: History) -> Action:
            action = tree[tuple(y for _, y in history)]
            policy[history] = action
            return action

        p, q = transcript_law(left, choose), transcript_law(right, choose)
        candidate = DistanceResult(total_variation(p, q), policy, p, q, count)
        if best is None or candidate.distance > best.distance:
            best = candidate
    assert best is not None
    return best


def lump_transducer(model: Transducer, partition: Mapping[State, Hashable], *, name: str = "") -> Transducer:
    """Construct the quotient only when strong controlled joint lumpability holds.

    For every layer/action and two states of a block, the exact probabilities
    of (observation, next block) must agree. All states, including unreachable
    ones, are checked. This is sufficient, not claimed necessary for observable
    equivalence from a particular preparation.
    """
    if set(partition) != set(model.states):
        raise ValueError("partition must map every state and no extra states")
    blocks = tuple(dict.fromkeys(partition[s] for s in model.states))
    memberships = {block: [i for i, s in enumerate(model.states) if partition[s] == block]
                   for block in blocks}
    initial = tuple(sum((model.initial[i] for i in memberships[block]), Fraction(0))
                    for block in blocks)
    kernels = []
    for t in range(model.horizon):
        layer = []
        for block in blocks:
            rows = []
            for s in memberships[block]:
                rows.append(tuple(tuple(tuple(sum((model.kernels[t][s][u][y][nxt]
                                                   for nxt in memberships[target]), Fraction(0))
                                             for target in blocks)
                                       for y in range(len(model.observations)))
                                  for u in range(len(model.actions))))
            if any(row != rows[0] for row in rows[1:]):
                raise ValueError(f"not strongly lumpable: layer {t}, block {block!r}")
            layer.append(rows[0])
        kernels.append(tuple(layer))
    return Transducer(blocks, model.actions, model.observations, initial, tuple(kernels), name)
