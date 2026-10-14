#!/usr/bin/env python3
"""Audit actual inverse-cube limits and the explicit finite causal contract."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['TensorMinimumFirstOrder', 'InverseCubeAlgebra', 'TensorInverseCubeLimits',
           'CausalFiniteProbability', 'CausalThreeRoundModel', 'CausalD6Contract']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + n for n in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 35
source = 'import DegreeSix.CausalD6Contract\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + n for n in names) + '\n\n'
source += '\n'.join('#print axioms ' + n for n in names) + '\n'
target = ROOT / 'DegreeSix/InverseCubeCausalAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Actual inverse-cube limits and finite causal contract audited:', len(names))
