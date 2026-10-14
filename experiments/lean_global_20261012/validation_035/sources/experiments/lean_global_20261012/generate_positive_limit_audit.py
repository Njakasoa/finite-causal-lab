#!/usr/bin/env python3
"""Audit every theorem deriving the actual positive central norm-gap limit."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['UnitAmplitudeRescaling', 'MaximizerAmplitudes', 'UnitAmplitudeLimits',
           'PositiveMaximizerCompactness', 'CentralMaximizerValueLimit',
           'PositiveCentralGapUpper', 'CentralFiniteEnergyLimit', 'PositiveCentralEnergy']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + n for n in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 31
source = 'import DegreeSix.PositiveCentralEnergy\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + n for n in names) + '\n\n'
source += '\n'.join('#print axioms ' + n for n in names) + '\n'
target = ROOT / 'DegreeSix/PositiveCentralLimitAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Actual positive central norm-gap limit audited:', len(names))
