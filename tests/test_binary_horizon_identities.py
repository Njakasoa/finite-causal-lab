"""Independent exact checks of the round-13 analytic witnesses.

No discovery archive, certificate generator, or floating-point arithmetic
is imported. Block sums are recomputed directly from label membership.
"""

from collections import Counter
from fractions import Fraction as F
import math
import unittest


FOUR_ROUND_CASES=(
    ((7,25,42,84),('x','1','1','1','1','y','y')),
    ((7,11,52,112),('1','1','x','y','1','1','y')),
)
FIVE_ROUND_CASES=(
    ((7,25,42,76,112),('1','1','1','x','1','1','1')),
    ((7,11,28,100,112),('1','1','x','1','1','1','1')),
)


def word_products(calendar,weights):
    """Direct rational product for each constant label, from its blocks."""
    result=[]
    for label,weight in enumerate(weights):
        factors=[]
        for mask in calendar:
            same_block=[i for i in range(len(weights))
                        if ((mask>>i)&1)==((mask>>label)&1)]
            total=sum(weights[i] for i in same_block)
            factors.append(weight/total)
        result.append(math.prod(factors))
    return result


def denominator_signatures(calendar,classes):
    """Exact linear-form factors in formal variables (x,1,y)."""
    result=[]
    for label in range(len(classes)):
        factors=[]
        for mask in calendar:
            members=[classes[i] for i in range(len(classes))
                     if ((mask>>i)&1)==((mask>>label)&1)]
            counts=Counter(members)
            factors.append(tuple(counts[c] for c in ('x','1','y')))
        result.append(tuple(sorted(factors)))
    return result


def multiply_polynomials(left,right):
    result={}
    for i,a in left.items():
        for j,b in right.items():
            result[i+j]=result.get(i+j,0)+a*b
    return {degree:coefficient for degree,coefficient in result.items() if coefficient}


class BinaryHorizonIdentityTests(unittest.TestCase):
    def test_four_round_formal_factorization(self):
        expected={
            'x':((1,2,0),(1,2,0),(1,2,1),(1,2,1)),
            '1':((0,2,1),(0,2,2),(1,2,0),(1,2,1)),
            'y':((0,2,1),(0,2,2),(0,2,2),(1,2,1)),
        }
        for calendar,classes in FOUR_ROUND_CASES:
            with self.subTest(calendar=calendar):
                actual=denominator_signatures(calendar,classes)
                self.assertEqual(actual,[expected[c] for c in classes])

    def test_four_round_products_at_positive_rationals(self):
        samples=((F(1,7),F(1,3)),(F(2,3),F(5,4)),
                 (F(1),F(1)),(F(3,2),F(7,5)),
                 (F(2),F(1)),(F(79,648),F(6,5)))
        for x,y in samples:
            expected={
                'x':x**4/((x+2)**2*(x+2+y)**2),
                '1':1/((x+2)*2*(1+y)*(2+y)*(x+2+y)),
                'y':y**4/(4*(1+y)**2*(2+y)*(x+2+y)),
            }
            for calendar,classes in FOUR_ROUND_CASES:
                with self.subTest(calendar=calendar,x=x,y=y):
                    values={'x':x,'1':F(1),'y':y}
                    actual=word_products(calendar,[values[c] for c in classes])
                    self.assertEqual(actual,[expected[c] for c in classes])
            first_residual=2*x**4*(1+y)*(2+y)-(x+2)*(x+2+y)
            first_denominator=(x+2)**2*(x+2+y)**2*2*(1+y)*(2+y)
            self.assertEqual(expected['x']-expected['1'],first_residual/first_denominator)
            second_residual=(x+2)*y**4-2*(1+y)
            second_denominator=(x+2)*4*(1+y)**2*(2+y)*(x+2+y)
            self.assertEqual(expected['y']-expected['1'],second_residual/second_denominator)

    def test_four_round_exact_existence_signs(self):
        def x_of(y):
            return 2*(1+y)/y**4-2
        def residual(y):
            x=x_of(y)
            return 2*x**4*(1+y)*(2+y)-(x+2)*(x+2+y)
        self.assertEqual(x_of(F(1)),2)
        self.assertEqual(residual(F(1)),172)
        self.assertEqual(x_of(F(6,5)),F(79,648))
        self.assertGreater(x_of(F(6,5)),0)
        self.assertLess(x_of(F(6,5)),F(1,8))
        self.assertLess(residual(F(6,5)),0)
        # x'(y)=-(8+6y)/y^5<0 on the positive axis. Positivity at
        # the upper endpoint therefore proves positivity on [1,6/5].
        for y in (F(1),F(11,10),F(6,5)):
            self.assertLess(-(8+6*y)/y**5,0)
            self.assertEqual((x_of(y)+2)*y**4,2*(1+y))

    def test_five_round_formal_factorization(self):
        expected={
            'x':((1,2,0),(1,2,0),(1,2,0),(1,3,0),(1,3,0)),
            '1':((0,3,0),(0,4,0),(0,4,0),(1,2,0),(1,3,0)),
        }
        for calendar,classes in FIVE_ROUND_CASES:
            with self.subTest(calendar=calendar):
                actual=denominator_signatures(calendar,classes)
                self.assertEqual(actual,[expected[c] for c in classes])

    def test_five_round_products_at_positive_rationals(self):
        for x in (F(1,11),F(1,2),F(2,3),F(13,14),F(1),F(7,3),F(5)):
            expected={'x':x**5/((x+2)**3*(x+3)**2),
                      '1':1/(48*(x+2)*(x+3))}
            for calendar,classes in FIVE_ROUND_CASES:
                with self.subTest(calendar=calendar,x=x):
                    actual=word_products(calendar,[x if c=='x' else F(1) for c in classes])
                    self.assertEqual(actual,[expected[c] for c in classes])
            residual=48*x**5-(x+2)**2*(x+3)
            self.assertEqual(expected['x']-expected['1'],
                             residual/(48*(x+2)**3*(x+3)**2))

    def test_five_round_scalar_polynomial_and_signs(self):
        product=multiply_polynomials(multiply_polynomials({1:1,0:2},{1:1,0:2}),{1:1,0:3})
        polynomial={degree:-coefficient for degree,coefficient in product.items()}
        polynomial[5]=48
        self.assertEqual(polynomial,{5:48,3:-1,2:-7,1:-16,0:-12})
        nonzero_signs=[1 if polynomial[d]>0 else -1 for d in sorted(polynomial,reverse=True)]
        self.assertEqual(sum(a!=b for a,b in zip(nonzero_signs,nonzero_signs[1:])),1)
        self.assertEqual(polynomial[0],-12)
        self.assertEqual(sum(polynomial.values()),12)

    def test_five_label_repetition_is_strictly_worse(self):
        # Incidence of the two small blocks: [[0,2],[2,1]]. Its
        # characteristic polynomial is z^2-z-4, giving Perron root
        # (1+sqrt(17))/2. Repetition has success 2/(49+9 sqrt(17)).
        partitions=(3,12)
        incidence=[[0,0],[0,0]]
        for i in range(5):
            bits=[int(not ((mask>>i)&1)) for mask in partitions]
            incidence[bits[0]][bits[1]]+=1
        self.assertEqual(incidence,[[0,2],[2,1]])
        self.assertEqual(incidence[0][0]+incidence[1][1],1)
        self.assertEqual(incidence[0][0]*incidence[1][1]-incidence[0][1]*incidence[1][0],-4)
        sqrt_lower=F(103,25)
        self.assertLess(sqrt_lower**2,17)
        repetition_upper=2/(49+9*sqrt_lower)
        threshold=F(293,12500)
        self.assertLess(repetition_upper,threshold)
        weights=list(map(F,(184556215,190912138,190912138,216809755,216809755)))
        witness=min(word_products((3,5,10,20),weights))
        self.assertGreater(witness,threshold)
        self.assertEqual(witness,F(2209608208996171659448678758000625,
                                   94188659144038206718573080807653376))
        self.assertEqual(sorted(Counter((3,3,12,12)).values()),[2,2])
        self.assertEqual(sorted(Counter((3,5,10,20)).values()),[1,1,1,1])


if __name__=='__main__':
    unittest.main()
