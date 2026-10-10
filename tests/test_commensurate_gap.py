"""Corruption tests for finite commensurate witnesses, not asymptotic solvers."""

from copy import deepcopy
import json
from pathlib import Path
import unittest

from certificates.commensurate_gap import verify


ROOT = Path(__file__).resolve().parents[1]


class CommensurateGapTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive = json.loads((ROOT / 'experiments/round16_commensurate/archive/certificate.json').read_text())

    def reject(self, mutation):
        document = deepcopy(self.archive)
        mutation(document)
        with self.assertRaises(ValueError):
            verify(document)

    def test_complete_exact_archive(self):
        summary = verify(self.archive)
        self.assertIs(summary['verified'], True)
        self.assertEqual(summary['verified_models'], 20)
        self.assertEqual(summary['total_dominant_cells'], 103)
        self.assertEqual(summary['total_seed_cells'], 170)
        self.assertEqual(summary['parity_branches'], {
            'exact_f_zero': 3, 'odd_M': 8,
            'even_M_even_t0': 3, 'even_M_odd_t0': 6})
        self.assertEqual(len(summary['model_checks']), 20)
        self.assertIn('asymptotic optimum depends on CG and IV', summary['scope'])

    def test_nonempty_subset_is_valid_without_claiming_archive_coverage(self):
        document = deepcopy(self.archive)
        document['models'] = document['models'][:1]
        summary = verify(document)
        self.assertEqual(summary['verified_models'], 1)
        self.assertEqual(summary['parity_branches'], {'even_M_odd_t0': 1})

    def test_noncommensurate_parameters_are_rejected(self):
        self.reject(lambda d: d['models'][0].__setitem__('T', 3))

    def test_derived_integers_and_seed_threshold_are_recomputed(self):
        for key in ('k', 'D', 'q0', 't', 't0', 'j', 'g', 'M', 'R', 'd'):
            with self.subTest(key=key):
                self.reject(lambda d, key=key: d['models'][0].__setitem__(key, d['models'][0][key] + 1))

    def test_fractional_parameters_are_recomputed(self):
        for key in ('rho', 'f'):
            with self.subTest(key=key):
                self.reject(lambda d, key=key: d['models'][0].__setitem__(key, '0'))

    def test_parity_branch_is_recomputed(self):
        self.reject(lambda d: d['models'][0].__setitem__('parity_branch', 'odd_M'))

    def test_alternating_parity_correction_is_required(self):
        self.reject(lambda d: d['models'][0].__setitem__('offsets', [0, 0]))

    def test_high_designation_is_checked(self):
        self.reject(lambda d: d['models'][0].__setitem__('high_states', [1]))

    def test_negative_groups_require_more_than_cardinality_and_total_intersection(self):
        def mutate(document):
            model = document['models'][0]
            # Exchange two whole modes.  Set sizes and total intersection
            # remain unchanged, but the archived cyclic construction is broken.
            model['negative_states'][1], model['negative_states'][2] = (
                model['negative_states'][2], model['negative_states'][1])
        self.reject(mutate)

    def test_intersections_and_their_sum_are_recomputed(self):
        mutations = (
            lambda d: d['models'][0]['intersections'].__setitem__(0, 0),
            lambda d: d['models'][0].__setitem__('intersection_sum', 0),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject(mutation)

    def test_centered_profile_is_recomputed(self):
        self.reject(lambda d: d['models'][0]['delta'][0].__setitem__(0, '0'))

    def test_squared_norm_is_recomputed(self):
        self.reject(lambda d: d['models'][0].__setitem__('delta_squared_norm', '0'))

    def test_laplacian_eigenvector_identity_is_recomputed(self):
        self.reject(lambda d: d['models'][0]['laplacian_delta'][0].__setitem__(0, '0'))

    def test_energy_and_gap_constant_are_independent_required_fields(self):
        for key in ('phi_value', 'predicted_gap_constant'):
            with self.subTest(key=key):
                self.reject(lambda d, key=key: d['models'][0].__setitem__(key, '0'))

    def test_dominant_margins_are_recomputed(self):
        self.reject(lambda d: d['models'][0]['dominant_margins'][0].__setitem__(0, 0))

    def test_first_count_is_required_even_with_margins_and_second_count(self):
        def mutate(document):
            model = document['models'][0]
            model['dominant_cells'] = [
                {'states': [0, 0, 0, 0], 'multiplicity': 1},
                {'states': [1, 1, 1, 1], 'multiplicity': 1}]
            model['dominant_high_counts'] = [4, 0]
            # Both cells still have two negative vertices and every margin 1.
            self.assertEqual(model['dominant_negative_counts'], [2, 2])
        self.reject(mutate)

    def test_second_count_is_required_even_with_margins_and_first_count(self):
        def mutate(document):
            model = document['models'][0]
            model['dominant_cells'] = [
                {'states': [0, 0, 1, 1], 'multiplicity': 1},
                {'states': [1, 1, 0, 0], 'multiplicity': 1}]
            model['dominant_negative_counts'] = [4, 0]
            # Each cell is still in high layer 2, and every margin is 1.
            self.assertEqual(model['dominant_high_counts'], [2, 2])
        self.reject(mutate)

    def test_missing_duplicated_and_nonpositive_dominant_cells_are_rejected(self):
        mutations = (
            lambda d: d['models'][0]['dominant_cells'].pop(),
            lambda d: d['models'][0]['dominant_cells'].append(deepcopy(d['models'][0]['dominant_cells'][0])),
            lambda d: d['models'][0]['dominant_cells'][0].__setitem__('multiplicity', 0),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject(mutation)

    def test_seed_multiplicity_and_mass_are_recomputed(self):
        for layer in ('lower', 'upper'):
            with self.subTest(layer=layer):
                self.reject(lambda d, layer=layer: d['models'][0][layer]['cells'][0].__setitem__('multiplicity', 2))
                self.reject(lambda d, layer=layer: d['models'][0][layer].__setitem__('mass', 99))

    def test_seed_prescribed_degrees_are_recomputed(self):
        for layer in ('lower', 'upper'):
            with self.subTest(layer=layer):
                self.reject(lambda d, layer=layer: d['models'][0][layer]['degrees'][0].__setitem__(0, 99))

    def test_seed_cell_layers_required_even_with_all_degrees_unchanged(self):
        def mutate(document):
            cells = document['models'][0]['upper']['cells']
            self.assertEqual([row['multiplicity'] for row in cells], [1, 1])
            # Swap two states in one mode.  All mode/state degrees remain
            # unchanged, but the two row high-counts become 2 and 4.
            cells[0]['states'][2], cells[1]['states'][2] = cells[1]['states'][2], cells[0]['states'][2]
            self.assertEqual(sorted(sum(x == 0 for x in row['states']) for row in cells), [2, 4])
        self.reject(mutate)

    def test_seed_high_counts_are_recomputed(self):
        self.reject(lambda d: d['models'][0]['upper']['high_counts_by_mode'].__setitem__(0, 0))

    def test_noncanonical_fractions_are_rejected(self):
        self.reject(lambda d: d['models'][0].__setitem__('f', '2/4'))

    def test_duplicate_ids_and_duplicate_parameters_are_rejected(self):
        self.reject(lambda d: d['models'].append(deepcopy(d['models'][0])))
        def same_parameters(document):
            model = deepcopy(document['models'][0])
            model['id'] = 'different-name-same-parameters'
            document['models'].append(model)
        self.reject(same_parameters)

    def test_empty_models_and_bad_types_raise_valueerror(self):
        mutations = (
            lambda d: d.__setitem__('models', []),
            lambda d: d['models'].__setitem__(0, []),
            lambda d: d['models'][0].__setitem__('id', []),
            lambda d: d['models'][0].__setitem__('high_states', {}),
            lambda d: d['models'][0]['negative_states'].__setitem__(0, {}),
            lambda d: d['models'][0].__setitem__('delta', 'not-a-matrix'),
            lambda d: d['models'][0]['dominant_cells'][0].__setitem__('states', [[0], 1, 0, 1]),
            lambda d: d['models'][0].__setitem__('lower', []),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject(mutation)

    def test_float_and_bool_are_rejected_recursively(self):
        for value in (1.0, True):
            with self.subTest(value=repr(value)):
                self.reject(lambda d, value=value: d['models'][0]['upper']['cells'][0].__setitem__('multiplicity', value))
                self.reject(lambda d, value=value: d.__setitem__('schema_version', value))

    def test_unknown_fields_are_rejected_at_each_level(self):
        mutations = (
            lambda d: d.__setitem__('finite_q_optimality', 'claimed'),
            lambda d: d['models'][0].__setitem__('unregularized_limit', 'claimed'),
            lambda d: d['models'][0]['lower'].__setitem__('extra', 0),
            lambda d: d['models'][0]['dominant_cells'][0].__setitem__('extra', 0),
        )
        for index, mutation in enumerate(mutations):
            with self.subTest(index=index):
                self.reject(mutation)

    def test_scope_does_not_accept_an_asymptotic_solver_claim(self):
        self.reject(lambda d: d.__setitem__('claim', 'all finite optima verified'))


if __name__ == '__main__':
    unittest.main()
