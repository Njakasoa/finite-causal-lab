#!/usr/bin/env python3
"""Audit the tensor domains, actual extrema and constructed scalar maximizer."""
from pathlib import Path
import re
import sys
SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['TensorNorm', 'TensorContinuity', 'TensorDomains', 'TensorMinima',
           'ScalarMaximum', 'ScalarParameter', 'TensorPlanBridge',
           'TensorBounds', 'TensorReference']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 84
source = 'import DegreeSix.TensorReference\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @DegreeSix.Tensor.' + name for name in [
    'norm_maximizer', 'norm_continuous', 'relaxed_iff_integer_margins',
    'integer_minimum_attained', 'relaxed_minimum_attained', 'relaxed_le_integer',
    'scalar_root_exists', 'scalar_positive_root_unique',
    'scalar_parameter_slope_limit', 'cast_tensor_of_plan',
    'integer_minimum_upper_plan', 'norm_le_margin_bound',
    'reference_tensor_mem_relaxed', 'relaxed_minimum_upper']) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/TensorObjectsAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Tensor domain and scalar maximizer declarations audited:', len(names))
