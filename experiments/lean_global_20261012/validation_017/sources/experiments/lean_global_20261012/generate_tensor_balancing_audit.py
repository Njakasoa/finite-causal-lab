#!/usr/bin/env python3
"""Audit all declarations for actual tensor margin balancing."""
from pathlib import Path
import re
import sys
SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['TensorPermutation', 'TensorMarginBalancing', 'TensorBalancedDegrees']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names)) == 24
source = 'import DegreeSix.TensorBalancedDegrees\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @DegreeSix.Tensor.' + name for name in [
    'norm_permute', 'norm_permute_mix_le', 'margin_transfer_mix',
    'margin_certificate_transfer', 'margin_certificate_moves',
    'exists_balanced_tensor', 'balanced_degrees_levels',
    'balanced_degrees_high_count', 'exists_two_level_tensor',
    'balanced_relaxed_minimum_attained']) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/TensorBalancingAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Actual tensor margin balancing declarations audited:', len(names))
