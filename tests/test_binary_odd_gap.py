"""Regression checks for exact odd-horizon certificates, including coordinated trades."""

from copy import deepcopy
from fractions import Fraction as F
import json
from pathlib import Path
import unittest

from certificates.binary_odd_gap import verify, verify_counterexample

ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = json.loads((ROOT/'experiments/round17/archive/certificate.json').read_text())


def sample(T=5, residue=1):
    return {'schema':1, 'models':[deepcopy(next(x for x in ARCHIVE['models']
                                             if (x['T'],x['residue'])==(T,residue)))]}


class BinaryOddGapTests(unittest.TestCase):
    def test_quadratic_counterexample(self):
        doc=json.loads((ROOT/'experiments/round17/archive/counterexample.json').read_text())
        self.assertTrue(verify_counterexample(doc)['verified'])

    def test_counterexample_wrong_inverse(self):
        doc=json.loads((ROOT/'experiments/round17/archive/counterexample.json').read_text())
        doc['inverse_high'][0]='0'
        with self.assertRaises(ValueError): verify_counterexample(doc)

    def test_counterexample_cannot_claim_optimal_energy(self):
        doc=json.loads((ROOT/'experiments/round17/archive/counterexample.json').read_text())
        doc['energy']=doc['optimal_energy']
        with self.assertRaises(ValueError): verify_counterexample(doc)

    def test_archive_coverage_and_old_control(self):
        result=verify(deepcopy(ARCHIVE))
        self.assertEqual(result['models'],24)
        self.assertEqual(result['dominant_cells'],2560)
        self.assertEqual(result['seed_cells'],328)
        self.assertEqual([result['constants'][f'3:{i}'] for i in range(3)],
                         ['9/320','0','9/320'])
        self.assertEqual([result['constants'][f'5:{i}'] for i in range(5)],
                         ['25/5472','25/4288','0','25/4288','25/5472'])

    def test_composite_odd_horizon(self):
        for residue in range(9):
            self.assertTrue(verify(sample(9,residue))['verified'])

    def test_permuted_modes_remain_valid(self):
        doc=sample(); row=doc['models'][0]; T=row['T']
        def rotate(mask):
            return ((mask<<1)&((1<<T)-1)) | (mask>>(T-1))
        for key in ('dominant','seed','increment'):
            row[key]=[[rotate(mask),w] for mask,w in row[key]]
        row['delta_high']=row['delta_high'][-1:]+row['delta_high'][:-1]
        self.assertTrue(verify(doc)['verified'])

    def test_exact_class(self):
        self.assertEqual(verify(sample(7,3))['constants']['7:3'],'0')

    def test_wrong_class(self):
        doc=sample(); doc['models'][0]['q0']+=1
        with self.assertRaises(ValueError): verify(doc)

    def test_wrong_constant(self):
        doc=sample(); doc['models'][0]['constant']='1/100'
        with self.assertRaises(ValueError): verify(doc)

    def test_wrong_curvature(self):
        doc=sample(); doc['models'][0]['ell']='5'
        with self.assertRaises(ValueError): verify(doc)

    def test_wrong_profile_lattice(self):
        doc=sample(); e=doc['models'][0]['delta_high']
        e[0]=str(F(e[0])+F(1,7)); e[1]=str(F(e[1])-F(1,7))
        with self.assertRaises(ValueError): verify(doc)

    def test_total_margins_and_orbits_do_not_imply_eigenvector(self):
        doc=sample(); row=doc['models'][0]; T=row['T']; full=(1<<T)-1
        B={mask:F(w) for mask,w in row['dominant']}
        marked=sum(1<<t for t,e in enumerate(row['delta_high']) if F(e)>0)
        lower=[mask for mask in B if mask.bit_count()==T//2]
        trade=None
        for a in lower:
            for b in lower:
                if (a&marked).bit_count()+1 != (b&marked).bit_count(): continue
                for u in range(T):
                    for v in range(T):
                        if not (a>>u&1 and not(b>>u&1) and b>>v&1 and not(a>>v&1)):
                            continue
                        if marked>>u&1 or not(marked>>v&1): continue
                        a1,b1=a^(1<<u)^(1<<v),b^(1<<u)^(1<<v)
                        if len({a,b,a1,b1})==4:
                            trade=(a,b,a1,b1); break
                    if trade: break
                if trade: break
            if trade: break
        self.assertIsNotNone(trade)
        a,b,a1,b1=trade; epsilon=min(B[a],B[b])/2
        for mask,sign in ((a,-1),(b,-1),(a1,1),(b1,1)):
            for target in (mask,full^mask):
                B[target]=B.get(target,F(0))+sign*epsilon
        row['dominant']=[[mask,str(w)] for mask,w in sorted(B.items()) if w]
        with self.assertRaisesRegex(ValueError,'eigenvector'): verify(doc)

    def test_seed_trade_preserves_margins_but_breaks_layers(self):
        doc=sample(); row=doc['models'][0]; T=row['T']
        A=dict(row['seed']); lower=[mask for mask in A if mask.bit_count()==T//2]
        a,b=lower[:2]; bit=next(1<<t for t in range(T) if (a^b)&(1<<t))
        for mask,amount in ((a,-1),(b,-1),(a^bit,1),(b^bit,1)):
            A[mask]=A.get(mask,0)+amount
        row['seed']=[[mask,w] for mask,w in A.items() if w]
        with self.assertRaisesRegex(ValueError,'noncentral'): verify(doc)

    def test_wrong_increment(self):
        doc=sample(); doc['models'][0]['increment'][0][1]+=1
        with self.assertRaises(ValueError): verify(doc)

    def test_orbit_wrong_variance(self):
        doc=sample(); doc['models'][0]['orbit_weights']=[[0,'2/5'],[2,'3/5']]
        with self.assertRaises(ValueError): verify(doc)

    def test_duplicate_cell(self):
        doc=sample(); row=doc['models'][0]
        row['dominant'].append(row['dominant'][0])
        with self.assertRaises(ValueError): verify(doc)

    def test_duplicate_model(self):
        doc=sample(); doc['models'].append(deepcopy(doc['models'][0]))
        with self.assertRaises(ValueError): verify(doc)

    def test_boolean_rejected(self):
        doc=sample(); doc['models'][0]['T']=True
        with self.assertRaises(ValueError): verify(doc)

    def test_float_rejected(self):
        doc=sample(); doc['models'][0]['dominant'][0][1]=0.25
        with self.assertRaises(ValueError): verify(doc)

    def test_noncanonical_fraction_rejected(self):
        doc=sample(); doc['models'][0]['theta']='6/10'
        with self.assertRaises(ValueError): verify(doc)

    def test_malformed_nested_rows(self):
        for key in ('dominant','seed','increment','orbit_weights'):
            doc=sample(); doc['models'][0][key]=[[]]
            with self.subTest(key=key), self.assertRaises(ValueError): verify(doc)


if __name__=='__main__':
    unittest.main()
