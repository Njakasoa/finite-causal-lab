#!/usr/bin/env python3
"""Enumerate every new theorem, including all its explicit hypotheses."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['PopulationAggregation', 'PopulationLift', 'PopulationEnergy',
           'PopulationEquivalence', 'PopulationReplication', 'PopulationD6']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
assert len(names) == len(set(names))
source = 'import DegreeSix.PopulationD6\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @DegreeSix.Partitions.' + name for name in [
    'uniform_energy_eq', 'population_certificate_iff', 'replication_certificate_iff',
    'd6_population_candidate', 'd6_population_lower_bound']) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/PopulationAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('Population theorems audited:', len(names))
