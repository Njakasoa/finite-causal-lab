#!/usr/bin/env python3
"""Audit the rational recovery and the actual degree-six minimum limit."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['RationalCouplingData', 'RationalPositiveApproximation', 'RationalCouplingIncrement',
           'ExactProfileRecovery', 'ExactProfileRecoveryLimits', 'IntegerGapGlobalUpper',
           'IntegerMinimumLimit']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + n for n in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 42
source = 'import DegreeSix.IntegerMinimumLimit\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + n for n in names) + '\n\n'
source += '\n'.join('#print axioms ' + n for n in names) + '\n'
target = ROOT / 'DegreeSix/IntegerMinimumLimitAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Rational recovery and actual degree-six minimum limit audited:', len(names))
