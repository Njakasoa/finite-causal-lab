#!/usr/bin/env python3
"""Generate an exhaustive axiom audit of actual minimizer extraction."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['LayerLimitFeasibility', 'CanonicalProfileFeasibility',
           'FiniteProfileSubsequence', 'CentralLayerCompactness',
           'CanonicalMinimizerSequence', 'IntegerMinimizerExtraction',
           'IntegerGapClusterLower', 'IntegerGapGlobalLower']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 24
source = 'import DegreeSix.IntegerGapGlobalLower\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + name for name in names) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/MinimizerExtractionAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Actual minimizer extraction audited:', len(names))
