#!/usr/bin/env python3
"""Audit every new declaration in the complete D6 global PB chain."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['D6BlockArithmetic', 'D6Reencoding', 'D6PartitionCounts',
           'D6CanonicalQuotient', 'BlockMoments', 'PopulationGlobalPB',
           'LabelGlobalPB', 'PhysicalGlobalPB', 'GlobalPBMain',
           'LayerMoments', 'PlanProfileConditions']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names))
source = 'import DegreeSix.PlanProfileConditions\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + name for name in [
    'DegreeSix.Balancing.global_population_certificate',
    'DegreeSix.Balancing.labeled_global_energy_lower_bound',
    'DegreeSix.Balancing.ProfileConditions',
    'DegreeSix.Balancing.profile_conditions_degrees',
    'DegreeSix.Balancing.physical_global_pb',
    'DegreeSix.Balancing.global_profile_minimum',
    'DegreeSix.Balancing.global_profile_optimal_certificate',
    'DegreeSix.Balancing.realized_profile_conditions',
    'DegreeSix.Balancing.realized_profile_global_pb_congruence',
    'DegreeSix.Balancing.realized_global_profile_minimum']) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/GlobalPBAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Global D6 PB declarations audited:', len(names))
