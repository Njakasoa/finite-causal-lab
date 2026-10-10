"""Information restrictions and rare conditioning, separate from discovery code."""

from fractions import Fraction as F
from itertools import product
import unittest

from finite_causal import adaptive_distance, total_variation
from finite_causal.examples import (abc_control, challenge_pair, independent_guesses,
                                   repeated_bit)


class ResourceTests(unittest.TestCase):
    def test_example_interfaces_reject_implicit_changes(self):
        for value in (True, 0, F(3, 2)):
            with self.assertRaises(ValueError):
                repeated_bit(value)
        with self.assertRaises(ValueError):
            abc_control("c")
        with self.assertRaises(ValueError):
            challenge_pair(True, 2)
        with self.assertRaises(ValueError):
            challenge_pair(2, True)

    def test_free_persistent_seed_would_change_memory_model(self):
        # Mixing entire one-state programs retains their chosen index across time.
        # This is a two-state implementation, not a one-state fresh-coin kernel.
        all_zero = independent_guesses([1] * 3)
        all_one = independent_guesses([0] * 3)
        fresh = independent_guesses([F(1, 2)] * 3)
        from finite_causal import transcript_law
        constant = lambda history: 0
        p = transcript_law(repeated_bit(3), constant)
        q0, q1 = transcript_law(all_zero, constant), transcript_law(all_one, constant)
        mixture = {h: (q0.get(h, 0) + q1.get(h, 0)) / 2 for h in q0.keys() | q1.keys()}
        self.assertEqual(total_variation(p, mixture), 0)
        self.assertEqual(adaptive_distance(repeated_bit(3), fresh).distance, F(3, 4))

    def test_randomized_tester_is_a_common_mixture(self):
        # Four decision tables at T=2. Private mixing must use identical weights
        # under both hypotheses; a hidden-state-dependent weight is not allowed.
        from finite_causal import transcript_law
        p, q = repeated_bit(2), independent_guesses([F(2, 3), F(3, 4)])
        lp, lq = {}, {}
        weights = [F(1, 10), F(2, 10), F(3, 10), F(4, 10)]
        for weight, table in zip(weights, product((0, 1), repeat=2)):
            policy = lambda h, tab=table: 0 if not h else tab[h[0][1]]
            for model, target in ((p, lp), (q, lq)):
                for history, mass in transcript_law(model, policy).items():
                    target[history] = target.get(history, F(0)) + weight * mass
        self.assertLessEqual(total_variation(lp, lq), F(5, 12))

    def test_rare_conditioning_can_destroy_small_error(self):
        eta = F(1, 1000)
        p = {"outside": 1 - eta, "E0": eta}
        q = {"outside": 1 - eta, "E1": eta}
        self.assertEqual(total_variation(p, q), eta)
        self.assertEqual(total_variation({"E0": F(1)}, {"E1": F(1)}), 1)

    def test_local_coupling_bound_is_sharp(self):
        from finite_causal import Transducer
        epsilons = [F(1, 5), F(1, 4), F(1, 3), F(1, 2)]
        p_rows = [{(0, u): {(0, 0): 1} for u in (0, 1)} for _ in epsilons]
        q_rows = [{(0, u): {(0, 0): 1 - e, (1, 0): e} for u in (0, 1)} for e in epsilons]
        def model(rows):
            return Transducer.from_mapping(states=(0,), actions=(0, 1), observations=(0, 1),
                                           initial={0: 1}, kernels=rows)
        survival = F(1)
        for e in epsilons:
            survival *= 1 - e
        self.assertEqual(adaptive_distance(model(p_rows), model(q_rows)).distance, 1 - survival)
        self.assertEqual(1 - survival, F(4, 5))

    def test_conditioning_bound_exhaustive_rational_laws(self):
        # Positive-event formula delta/max(P(E),Q(E)); exact denominator-four grid.
        laws = [{i: F(c, 4) for i, c in enumerate(counts)}
                for counts in product(range(5), repeat=3) if sum(counts) == 4]
        for p, q in product(laws, repeat=2):
            pe, qe = p[0] + p[1], q[0] + q[1]
            if not pe or not qe:
                continue  # Conditioning on a null event is undefined.
            conditional = total_variation({i: p[i] / pe for i in (0, 1)},
                                          {i: q[i] / qe for i in (0, 1)})
            self.assertLessEqual(conditional, total_variation(p, q) / max(pe, qe))


if __name__ == "__main__":
    unittest.main()
