"""Independent verifier tests: quadratic controls are not scalar optimizers."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from certificates.integer_gap_limits import verify


ROOT = Path(__file__).resolve().parents[1]


def binary_vector(high):
    return [str(value) for entry in high for value in (-F(entry), F(entry))]


class IntegerGapLimitTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT / 'experiments/round16_counterexamples/certificate.json').read_text())

    def reject(self, mutation):
        document = deepcopy(self.archive)
        mutation(document)
        with self.assertRaises(ValueError):
            verify(document)

    def test_complete_exact_archive(self):
        summary = verify(self.archive)
        self.assertIs(summary['verified'], True)
        self.assertEqual(summary['finite_controls'], 5)
        self.assertEqual(summary['primary_controls'], 3)
        self.assertEqual(summary['divergent_controls'], 1)
        self.assertEqual(summary['upper_patterns'], 21)
        self.assertEqual(summary['primary_constants'], {
            'binary_T3': '9/320', 'binary_T4': '1/128', 'ternary_T3_r1': '1/81'})

    def test_forged_laplacian_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][0]['laplacian'][0].__setitem__(0, '0'))

    def test_changed_weights_are_rejected(self):
        self.reject(lambda d: d['primary_controls'][0]['cells'][0].__setitem__('weight', '1/2'))

    def test_separate_layer_degrees_are_required_despite_correct_margins(self):
        def mutate(document):
            model = document['primary_controls'][0]
            margins = [[F(0)] * 2 for _ in range(3)]
            for cell in model['cells']:
                states = cell['states']
                unique_bit = 1 if sum(states) == 1 else 0
                unique_mode = states.index(unique_bit)
                weight = F(1, 2) if unique_mode == 0 else F(1, 4)
                cell['weight'] = str(weight)
                for t, state in enumerate(states):
                    margins[t][state] += weight
            self.assertEqual(margins, [[F(1), F(1)]] * 3)
        self.reject(mutate)

    def test_archived_layer_degree_is_recomputed(self):
        self.reject(lambda d: d['primary_controls'][0]['layer_degrees'][0][0].__setitem__(0, '0'))

    def test_non_tangent_maximizer_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][0]['maximizing_tangent'].__setitem__(0, '1'))

    def test_changed_delta_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][0]['delta'].__setitem__(0, '0'))

    def test_coordinated_profile_with_wrong_layer_mass_is_rejected(self):
        def mutate(document):
            model = document['primary_controls'][1]
            model['delta'] = binary_vector([F(1, 2)] * 4)
            model['maximizing_tangent'] = binary_vector([F(-1, 16)] * 4)
            # Norm, stationarity and Phi remain valid quadratic identities.
            # The high-degree deviations sum to 2, impossible at fixed layer mass.
        self.reject(mutate)

    def test_coordinated_profile_outside_degree_lattice_is_rejected(self):
        def mutate(document):
            model = document['primary_controls'][1]
            model['delta'] = binary_vector([F(7, 10), F(-1, 10), F(-3, 10), F(-3, 10)])
            model['maximizing_tangent'] = binary_vector([F(-11, 80), F(1, 16), F(3, 80), F(3, 80)])
            model['delta_squared_norm'] = '34/25'
            # All tangent sums, quadratic stationarity and Phi=1/128 still hold.
            # Tenths cannot be centered deviations from the GH half-integer degrees.
        self.reject(mutate)

        def fractional_direct_sum(document):
            model = document['finite_boundary_controls'][1]
            eta = [F(3, 7), F(5, 7), F(-8, 7)]
            delta = [value for entry in eta for value in (F(0), -entry, F(0), entry)]
            model['delta'] = [str(value) for value in delta]
            model['maximizing_tangent'] = [str(F(-27, 160) * value) for value in delta]
            # Norm 4, all tangent sums, stationarity and Phi=27/640 are unchanged.
            # The claimed integer sequence q=3t+1 requires integral deviations.
        self.reject(fractional_direct_sum)

    def test_forged_stationarity_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][0]['stationarity'].__setitem__(0, '1'))

    def test_false_phi_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][0].__setitem__('phi', '0'))

    def test_q_classes_are_checked(self):
        self.reject(lambda d: d['primary_controls'][0]['q_classes'].__setitem__('same_delta', [1]))

    def test_false_seed_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][2]['seed']['cells'][0].__setitem__('multiplicity', 2))

    def test_seed_profile_is_recomputed(self):
        self.reject(lambda d: d['primary_controls'][2]['seed']['centered_degrees'].__setitem__(0, '0'))

    def test_omitted_upper_pattern_is_rejected(self):
        self.reject(lambda d: d['primary_controls'][2]['upper_pattern_coverage']['patterns'].pop())

    def test_duplicated_upper_pattern_is_rejected(self):
        def mutate(document):
            rows = document['primary_controls'][2]['upper_pattern_coverage']['patterns']
            rows[-1] = deepcopy(rows[0])
        self.reject(mutate)

    def test_upper_pattern_norm_is_recomputed(self):
        self.reject(lambda d: d['primary_controls'][2]['upper_pattern_coverage']['patterns'][0].__setitem__('squared_norm', '1'))

    def test_non_kernel_divergent_ray_is_rejected(self):
        def mutate(document):
            ray = document['divergent_boundary_control']['ray_direction']
            ray[0], ray[1] = str(F(ray[0]) + 1), str(F(ray[1]) - 1)
        self.reject(mutate)

    def test_kernel_ray_must_have_positive_slope(self):
        def mutate(document):
            model = document['divergent_boundary_control']
            model['ray_direction'] = [str(-F(value)) for value in model['ray_direction']]
            model['positive_linear_slope'] = '-1/8'
        self.reject(mutate)

    def test_duplicate_control_is_rejected(self):
        self.reject(lambda d: d['primary_controls'].append(deepcopy(d['primary_controls'][0])))

    def test_float_and_boolean_are_rejected(self):
        for value in (2.0, True):
            with self.subTest(value=repr(value)):
                self.reject(lambda d, v=value: d['primary_controls'][0].__setitem__('m', v))

    def test_nonscalar_types_raise_valueerror(self):
        mutations = (
            lambda d: d['primary_controls'].__setitem__(0, []),
            lambda d: d['finite_boundary_controls'].__setitem__(0, 'not a model'),
            lambda d: d['primary_controls'][2]['upper_pattern_coverage']['patterns'][0].__setitem__('cell_indices', [[0], 0]),
            lambda d: d['primary_controls'][0].__setitem__('delta', {'unexpected': '0'}),
        )
        for index, mutate in enumerate(mutations):
            with self.subTest(index=index):
                self.reject(mutate)

    def test_unknown_fields_are_rejected(self):
        mutations = (
            lambda d: d.__setitem__('finite_q_optimality', 'claimed'),
            lambda d: d['primary_controls'][0].__setitem__('hidden_claim', 'yes'),
            lambda d: d['primary_controls'][2]['upper_pattern_coverage'].__setitem__('extra', []),
            lambda d: d['divergent_boundary_control']['seed'].__setitem__('extra', 0),
        )
        for index, mutate in enumerate(mutations):
            with self.subTest(index=index):
                self.reject(mutate)

    def test_boundary_value_does_not_replace_actual_sequence_limit(self):
        self.reject(lambda d: d['finite_boundary_controls'][1].__setitem__('actual_sequence_limit', '27/640'))

    def test_analytical_scope_cannot_be_promoted(self):
        self.reject(lambda d: d.__setitem__('scope', 'all finite-q spectral optima certified'))


if __name__ == '__main__':
    unittest.main()
