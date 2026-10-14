#!/usr/bin/env python3
"""Audit every theorem identifying the actual tensor relaxation with its scalar maximum."""
from pathlib import Path
import re
import sys
SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['TensorTwoLevelTest', 'TensorScalarLower', 'TensorWeightedNorm',
           'TensorReferenceWeighted', 'TensorRelaxationScalar']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 37
source = 'import DegreeSix.TensorRelaxationScalar\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @DegreeSix.Tensor.' + name for name in [
    'two_level_profile_mem', 'layer_chord_lower', 'balanced_scalar_lower',
    'relaxed_minimum_scalar_lower', 'weighted_norm_le',
    'stationary_reference_margin', 'reference_norm_le_scalar',
    'relaxed_minimum_eq_scalar', 'reference_norm_eq_scalar',
    'relaxed_minimum_is_scalar_maximum', 'relaxed_minimum_first_order',
    'scalar_relaxation_certificate']) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/TensorScalarAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Actual scalar relaxation declarations audited:', len(names))
