"""Finite calendar coverage and targeted rejection of false exact proofs."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from experiments.round12_search.certify import verify


ROOT=Path(__file__).resolve().parents[1]


class BinaryThreeRoundCertificates(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.archive=json.loads((ROOT/'experiments/round12_search/certificate.json').read_text())

    def reject_first(self,mutation,reason=None):
        document=deepcopy(self.archive)
        mutation(document['instances'][0])
        if reason is None:
            with self.assertRaises(ValueError):
                verify(document)
        else:
            with self.assertRaisesRegex(ValueError,reason):
                verify(document)

    def test_complete_certificate_classifies_all_three_cases(self):
        result=verify(self.archive)
        self.assertEqual([row['n'] for row in result],[9,11,13])
        self.assertEqual(sum(row['verified_types'] for row in result),3185)
        self.assertEqual(sum(row['excluded_types'] for row in result),3182)
        self.assertEqual([row['winner'] for row in result],
                         [[0,1,1,2,1,2,2,0],
                          [0,1,1,3,2,2,2,0],
                          [0,1,2,3,2,3,2,0]])
        for row in result:
            self.assertGreater(F(row['success_lower_bound']),F(row['other_types_strictly_below']))

    def test_missing_calendar_exclusion_is_rejected(self):
        self.reject_first(lambda case:case['exclusions'].pop(),'incomplete exclusion coverage')

    def test_duplicate_calendar_cannot_replace_an_exclusion(self):
        def duplicate(case):
            case['exclusions'][1]=deepcopy(case['exclusions'][0])
        self.reject_first(duplicate,'invalid exclusion type')

    def test_unnormalized_primal_probability_is_rejected(self):
        self.reject_first(lambda case:case['winner']['probabilities'][0][1].__setitem__(0,'1'),
                          'incorrect primal probabilities')

    def test_fictitious_primal_success_is_rejected(self):
        self.reject_first(lambda case:case['winner'].__setitem__('success','1'),
                          'incorrect primal success')

    def test_valid_but_nonexcluding_dual_weights_are_rejected(self):
        def weaken_dual(case):
            row=case['exclusions'][0]
            occupied=next(i for i,count in enumerate(row['tensor']) if count)
            row['weights']=[int(i==occupied) for i in range(8)]
        self.reject_first(weaken_dual,'dual power fails to exclude type')

    def test_unrecognized_fields_are_rejected(self):
        self.reject_first(lambda case:case.__setitem__('unverified_optimality','for all q'),
                          'incorrect case fields')

    def test_negative_threshold_is_rejected(self):
        self.reject_first(lambda case:case.__setitem__('threshold','-1'),'wrong threshold')

    def test_floating_dual_weight_is_rejected(self):
        self.reject_first(lambda case:case['exclusions'][0]['weights'].__setitem__(0,0.0),
                          'inexact or unsupported JSON type')

    def test_boolean_tensor_entry_is_rejected(self):
        self.reject_first(lambda case:case['winner']['tensor'].__setitem__(1,True),
                          'inexact or unsupported JSON type')

    def test_negative_tensor_entry_preserving_total_is_rejected(self):
        def invalid_tensor(case):
            case['winner']['tensor'][0]-=1
            case['winner']['tensor'][1]+=1
        self.reject_first(invalid_tensor,'invalid integer tensor')

    def expanded_witness(self,rows):
        # Expand individual labels instead of reusing the certificate's
        # multiplicity-weight calculation.
        labels=[(cell,F(weight)) for cell,count,weight in rows for _ in range(count)]
        totals=tuple(tuple(sum(weight for cell,weight in labels if cell[t]==bit)
                           for bit in range(2)) for t in range(3))
        laws=[(cell,tuple(weight/totals[t][cell[t]] for t in range(3)))
              for cell,weight in labels]
        for t in range(3):
            for bit in range(2):
                self.assertEqual(sum(probabilities[t] for cell,probabilities in laws if cell[t]==bit),1)
        products={cell:probabilities[0]*probabilities[1]*probabilities[2]
                  for cell,probabilities in laws}
        return totals,products

    def test_small_q2_witness_excludes_every_balanced_corner(self):
        totals,products=self.expanded_witness([((0,1,1),2,27),((1,0,0),1,20),
                                               ((1,0,1),1,24),((1,1,0),1,24)])
        self.assertEqual(totals,((54,68),(44,78),(44,78)))
        self.assertEqual(products,{(0,1,1):F(81,1352),(1,0,0):F(125,2057),
                                   (1,0,1):F(144,2431),(1,1,0):F(144,2431)})
        threshold=F(59,1000)
        self.assertGreater(min(products.values()),threshold)
        self.assertEqual({p.numerator*1000-59*p.denominator for p in products.values()},
                         {1232,3637,571})
        r=F(6,5)
        corner=(2*r+2*r*r+r**3)/(1+r**3)
        self.assertEqual(corner,F(876,341))
        self.assertGreater(threshold*corner**3,1)
        self.assertEqual(59*876**3-1000*341**3,9240184)

    def test_small_q3_witness_excludes_every_balanced_corner(self):
        totals,products=self.expanded_witness([((0,1,0),1,30),((1,0,0),1,30),
                                               ((0,1,1),2,34),((1,0,1),2,34),
                                               ((1,1,0),1,33)])
        self.assertEqual(totals,((98,131),(98,131),(93,136)))
        self.assertEqual(products,{(0,1,0):F(4500,198989),(1,0,0):F(4500,198989),
                                   (0,1,1):F(4913,218246),(1,0,1):F(4913,218246),
                                   (1,1,0):F(11979,531991)})
        threshold=F(9,400)
        self.assertGreater(min(products.values()),threshold)
        self.assertEqual({p.numerator*400-9*p.denominator for p in products.values()},
                         {9099,58,3681})
        # The displayed fraction 4913/218246 has common factor 17;
        # retain the proof's unreduced cross-product check as well.
        self.assertEqual(4913*400-9*218246,986)
        r=F(9,8)
        corner=(1+6*r*r)/(1+r**3)
        self.assertEqual(corner,F(4400,1241))
        self.assertGreater(threshold*corner**3,1)
        self.assertEqual(9*4400**3-400*1241**3,2159791600)


if __name__=='__main__':
    unittest.main()
