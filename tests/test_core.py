"""Independent finite checks of the exact reference implementation (unittest)."""

import random
import unittest
from fractions import Fraction as F
from itertools import product

from finite_causal import (
    SearchLimitExceeded, Transducer, adaptive_distance, brute_force_distance,
    lump_transducer, open_loop_distance, total_variation, transcript_law,
)


def iid_model(probability_zero, horizon=1, *, actions=("u",)):
    row = {(0, "s"): probability_zero, (1, "s"): 1 - probability_zero}
    layer = {("s", u): row for u in actions}
    return Transducer.from_mapping(states=("s",), actions=actions, observations=(0, 1),
                                   initial={"s": 1}, kernels=[layer] * horizon)


def coin_then_control():
    """First coin selects which second-step action reveals the hypothesis."""
    states, actions, observations = (0, 1), (0, 1), (0, 1)
    first = {(s, u): {(0, 0): F(1, 2), (1, 1): F(1, 2)}
             for s, u in product(states, actions)}
    left_last = {(s, u): {(0, s): 1} for s, u in product(states, actions)}
    right_last = {(s, u): {(int(s == u), s): 1} for s, u in product(states, actions)}
    kwargs = dict(states=states, actions=actions, observations=observations, initial={0: 1})
    return (Transducer.from_mapping(**kwargs, kernels=[first, left_last]),
            Transducer.from_mapping(**kwargs, kernels=[first, right_last]))


class ValidationTests(unittest.TestCase):
    def test_rejects_inexact_and_invalid_probabilities(self):
        for value in (0.5, True, "1/2", -1, F(-1, 2)):
            with self.subTest(value=value), self.assertRaises((TypeError, ValueError)):
                Transducer(("s",), ("u",), (0,), (1,), [[[[[value]]]]])
        with self.assertRaises(ValueError):
            Transducer(("s",), ("u",), (0,), (F(1, 2),), ())
        with self.assertRaises(ValueError):
            Transducer(("s", "s"), ("u",), (0,), (1, 0), ())

    def test_sparse_rows_and_labels_are_strict(self):
        kwargs = dict(states=("s",), actions=("u",), observations=(0,), initial={"s": 1})
        for layer in ({}, {("s", "u"): {(0, "bad"): 1}},
                      {("s", "u"): {(0, "s"): F(1, 2)}}):
            with self.subTest(layer=layer), self.assertRaises(ValueError):
                Transducer.from_mapping(**kwargs, kernels=[layer])
        with self.assertRaises(ValueError):
            Transducer.from_mapping(**{**kwargs, "initial": {"bad": 1}}, kernels=[])

    def test_checks_unreachable_rows(self):
        with self.assertRaises(ValueError):
            Transducer.from_mapping(states=("live", "dead"), actions=("u",),
                                    observations=(0,), initial={"live": 1},
                                    kernels=[{("live", "u"): {(0, "live"): 1},
                                              ("dead", "u"): {}}])

    def test_freezes_and_checks_dimensions(self):
        initial = [1]
        model = Transducer(["s"], ["u"], [0], initial, [[[[[1]]]]])
        initial[0] = 0
        self.assertEqual(model.initial, (F(1),))
        self.assertEqual(model.kernels, (((((F(1),),),),),))
        with self.assertRaises(ValueError):
            Transducer(("s",), ("u",), (0,), (1,), ()).with_initial((1, 0))

    def test_interface_mismatch_rejected(self):
        left = iid_model(F(1, 2))
        right = iid_model(F(1, 2), 2)
        for algorithm in (adaptive_distance, open_loop_distance, brute_force_distance):
            with self.assertRaises(ValueError):
                algorithm(left, right)

    def test_invalid_laws_and_policies(self):
        with self.assertRaises(ValueError):
            total_variation({0: F(1, 2)}, {0: 1})
        with self.assertRaises(TypeError):
            total_variation({0: 1.0}, {0: 1})
        model = iid_model(F(1, 2))
        with self.assertRaises(ValueError):
            transcript_law(model, {})
        with self.assertRaises(ValueError):
            transcript_law(model, {(): "bad"})


class DistanceTests(unittest.TestCase):
    def test_identity_and_zero_horizon(self):
        model = iid_model(F(1, 3), 3, actions=("u", "v"))
        result = adaptive_distance(model, model)
        self.assertEqual(result.distance, 0)
        self.assertTrue(result.verify(model, model))
        empty = iid_model(F(1, 3), 0)
        for algorithm in (adaptive_distance, open_loop_distance, brute_force_distance):
            result = algorithm(empty, empty)
            self.assertEqual(result.distance, 0)
            self.assertEqual(result.left_law, {(): F(1)})
            self.assertEqual(result.policy, {})

    def test_state_renaming(self):
        left, right = coin_then_control()
        renamed = Transducer(("renamed-a", "renamed-b"), left.actions, left.observations,
                             left.initial, left.kernels)
        self.assertEqual(adaptive_distance(left, renamed).distance, 0)
        self.assertEqual(adaptive_distance(left, right).distance,
                         adaptive_distance(renamed, right).distance)

    def test_adaptation_strictly_beats_open_loop(self):
        left, right = coin_then_control()
        exact = adaptive_distance(left, right)
        self.assertEqual(exact.distance, 1)
        self.assertEqual(open_loop_distance(left, right).distance, F(1, 2))
        self.assertEqual(brute_force_distance(left, right).distance, exact.distance)
        self.assertTrue(exact.verify(left, right))
        self.assertEqual(exact.policy[((0, 0),)], 0)
        self.assertEqual(exact.policy[((0, 1),)], 1)

    def test_branch_masses_must_not_be_normalized(self):
        left, right = iid_model(F(3, 4)), iid_model(F(1, 4))
        result = adaptive_distance(left, right)
        self.assertEqual(result.distance, F(1, 2))
        self.assertEqual(result.left_law, {(("u", 0),): F(3, 4), (("u", 1),): F(1, 4)})
        self.assertTrue(result.verify(left, right))

    def test_time_dependence_and_correlations(self):
        first = {(s, "u"): {(0, 0): F(1, 2), (1, 1): F(1, 2)} for s in (0, 1)}
        same = {(s, "u"): {(s, s): 1} for s in (0, 1)}
        opposite = {(s, "u"): {(1 - s, s): 1} for s in (0, 1)}
        kwargs = dict(states=(0, 1), actions=("u",), observations=(0, 1), initial={0: 1})
        left = Transducer.from_mapping(**kwargs, kernels=[first, same])
        right = Transducer.from_mapping(**kwargs, kernels=[first, opposite])
        result = adaptive_distance(left, right)
        self.assertEqual(result.distance, 1)
        for t in range(2):
            for y in (0, 1):
                pm = sum(p for history, p in result.left_law.items() if history[t][1] == y)
                qm = sum(p for history, p in result.right_law.items() if history[t][1] == y)
                self.assertEqual(pm, F(1, 2))
                self.assertEqual(qm, F(1, 2))

    def test_null_histories_and_unreachable_states(self):
        kwargs = dict(states=("live", "dead"), actions=("u", "v"),
                      observations=(0, 1, "null"), initial={"live": 1})
        left_layer = {(s, u): {(0 if s == "live" else "null", s): 1}
                      for s, u in product(kwargs["states"], kwargs["actions"])}
        right_layer = {(s, u): {(1 if s == "live" else "null", s): 1}
                       for s, u in product(kwargs["states"], kwargs["actions"])}
        left = Transducer.from_mapping(**kwargs, kernels=[left_layer] * 2)
        right = Transducer.from_mapping(**kwargs, kernels=[right_layer] * 2)
        result = adaptive_distance(left, right)
        self.assertEqual(result.distance, 1)
        self.assertNotIn((("u", "null"),), result.policy)
        self.assertTrue(result.verify(left, right))
        changed_dead = dict(left_layer)
        for u in kwargs["actions"]:
            changed_dead["dead", u] = {(1, "live"): 1}
        equivalent = Transducer.from_mapping(**kwargs, kernels=[changed_dead] * 2)
        self.assertEqual(adaptive_distance(left, equivalent).distance, 0)

    def test_preparation_is_explicit(self):
        layer = {(s, "u"): {(s, s): 1} for s in (0, 1)}
        model = Transducer.from_mapping(states=(0, 1), actions=("u",), observations=(0, 1),
                                       initial={0: 1}, kernels=[layer])
        self.assertEqual(adaptive_distance(model, model.with_initial((0, 1))).distance, 1)
        self.assertEqual(adaptive_distance(model, model.with_initial((F(1, 2), F(1, 2)))).distance,
                         F(1, 2))

    def test_three_state_transition_and_one_step_preparation_minimax(self):
        transition = {"a": "a", "b": "c", "c": "b"}
        coarse = {"a": 0, "b": 0, "c": 1}
        layer = {(s, "u"): {(coarse[nxt], nxt): 1} for s, nxt in transition.items()}
        model = Transducer.from_mapping(states=("a", "b", "c"), actions=("u",),
                                       observations=(0, 1), initial={"a": 1}, kernels=[layer] * 3)
        from_b = model.with_initial((0, 1, 0))
        result = adaptive_distance(model, from_b)
        self.assertEqual(result.left_law, {(("u", 0),) * 3: F(1)})
        self.assertEqual(result.right_law, {(("u", 1), ("u", 0), ("u", 1)): F(1)})
        self.assertEqual(result.distance, 1)
        # Both preparations have the same GIVEN initial coarse observation 0.
        # If it is the only available initialization, a one-step macro law q is
        # shared by a and b. Triangle inequality gives max(error_a,error_b)>=1/2;
        # a fair output attains the bound. This is NOT a grid impossibility claim.
        one_a = Transducer(model.states, model.actions, model.observations, model.initial,
                           model.kernels[:1])
        one_b = one_a.with_initial((0, 1, 0))
        midpoint = iid_model(F(1, 2))
        self.assertEqual(adaptive_distance(one_a, midpoint).distance, F(1, 2))
        self.assertEqual(adaptive_distance(one_b, midpoint).distance, F(1, 2))
        self.assertEqual(adaptive_distance(one_a, one_b).distance, 1)
        with self.assertRaises(ValueError):
            lump_transducer(model, coarse)

    def test_exact_lumping(self):
        states = ("a", "b", "c")
        rows = {
            ("a", "u"): {(0, "a"): F(1, 3), (1, "c"): F(2, 3)},
            ("b", "u"): {(0, "b"): F(1, 3), (1, "c"): F(2, 3)},
            ("c", "u"): {(0, "a"): F(1, 4), (0, "b"): F(1, 4), (1, "c"): F(1, 2)},
        }
        model = Transducer.from_mapping(states=states, actions=("u",), observations=(0, 1),
                                       initial={"a": F(1, 4), "b": F(1, 4), "c": F(1, 2)},
                                       kernels=[rows] * 3)
        quotient = lump_transducer(model, {"a": "ab", "b": "ab", "c": "c"})
        self.assertEqual(quotient.initial, (F(1, 2), F(1, 2)))
        self.assertEqual(adaptive_distance(model, quotient).distance, 0)

    def test_finite_search_budgets(self):
        left, right = coin_then_control()
        with self.assertRaises(SearchLimitExceeded):
            adaptive_distance(left, right, max_nodes=1)
        with self.assertRaises(SearchLimitExceeded):
            open_loop_distance(left, right, max_sequences=1)
        with self.assertRaises(SearchLimitExceeded):
            brute_force_distance(left, right, max_policies=1)
        coin = iid_model(F(1, 2), 8)
        with self.assertRaises(SearchLimitExceeded):
            adaptive_distance(coin, coin, max_nodes=20)
        with self.assertRaises(SearchLimitExceeded):
            transcript_law(coin, lambda _: "u", max_histories=20)
        for bad in (0, -1, True, F(1, 2)):
            with self.subTest(budget=bad), self.assertRaises(ValueError):
                brute_force_distance(left, right, max_policies=bad)

    def test_independent_exhaustive_policy_cross_checks(self):
        rng = random.Random(20261010)

        def random_model(horizon, states):
            layers = []
            for _ in range(horizon):
                layer = {}
                for s, u in product(states, (0, 1)):
                    outcomes = list(product((0, 1), states))
                    counts = [rng.randrange(4) for _ in outcomes]
                    if not any(counts):
                        counts[0] = 1
                    denominator = sum(counts)
                    layer[s, u] = {outcome: F(count, denominator)
                                   for outcome, count in zip(outcomes, counts)}
                layers.append(layer)
            return Transducer.from_mapping(states=states, actions=(0, 1), observations=(0, 1),
                                           initial={states[0]: 1}, kernels=layers)

        for horizon in (1, 2, 3):
            for case in range(3):
                left, right = random_model(horizon, (0, 1)), random_model(horizon, (0, 1, 2))
                with self.subTest(horizon=horizon, case=case):
                    dynamic = adaptive_distance(left, right)
                    brute = brute_force_distance(left, right)
                    fixed = open_loop_distance(left, right)
                    self.assertEqual(dynamic.distance, brute.distance)
                    self.assertGreaterEqual(dynamic.distance, fixed.distance)
                    self.assertTrue(dynamic.verify(left, right))
                    self.assertEqual(dynamic.distance, adaptive_distance(right, left).distance)


if __name__ == "__main__":
    unittest.main()
