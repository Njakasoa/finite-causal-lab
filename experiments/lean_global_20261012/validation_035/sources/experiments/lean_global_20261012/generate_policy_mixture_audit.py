#!/usr/bin/env python3
"""Audit exact tester-table mixtures, independent seeds and worst-case reduction."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['FiniteDistributionCalculus', 'FiniteTableLaw', 'CausalTableExecution',
           'CausalPolicyMixture', 'FiniteSeededTester', 'FiniteMeasureProjection',
           'MeasurableSeededTester', 'CausalDeterministicReduction']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + n for n in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 34
source = 'import DegreeSix.CausalDeterministicReduction\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + n for n in names) + '\n\n'
source += '\n'.join('#print axioms ' + n for n in names) + '\n'
target = ROOT / 'DegreeSix/PolicyMixtureAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Independent tester program mixtures and worst-case reduction audited:', len(names))
