#!/usr/bin/env python3
"""Audit every new PB declaration, without changing the first population audit."""
from pathlib import Path
import re
import sys

SESSION = Path(__file__).resolve().parent
ROOT = SESSION.parents[1] / 'formal/degree_six'
MODULES = ['PopulationCentering', 'PopulationModes', 'PopulationTermination',
           'PopulationInvariants', 'PopulationDenominators', 'PopulationRealization',
           'PopulationFirstPhase', 'LabelComparison', 'IntegerBlockBalancing',
           'LabelBlockBalancing', 'CloneBlocks', 'BalancedBlockCounts']
names = []
for module in MODULES:
    source = (ROOT / 'DegreeSix' / (module + '.lean')).read_text()
    namespace = re.search(r'^namespace (\S+)', source, re.M).group(1)
    names += [namespace + '.' + name for name in re.findall(r'^theorem (\w+)', source, re.M)]
names += ['DegreeSix.Populations.PopulationMoves.' + name for name in ['refl', 'step']]
names += ['DegreeSix.Blocks.Moves.' + name for name in ['refl', 'step']]
assert len(names) == len(set(names))
source = 'import DegreeSix.BalancedBlockCounts\n\nset_option autoImplicit false\n\n'
source += '\n'.join('#check @' + name for name in [
    'DegreeSix.Partitions.labeled_energy_eq_centered',
    'DegreeSix.Partitions.centered_population_certificate_iff',
    'DegreeSix.Populations.balanced_population_invariants',
    'DegreeSix.Populations.clear_population_certificate',
    'DegreeSix.Partitions.balanced_population_clone_certificate',
    'DegreeSix.Blocks.exists_balanced_moves',
    'DegreeSix.Partitions.exists_balanced_bounded_profile_certificate',
    'DegreeSix.Partitions.balanced_clone_certificate',
    'DegreeSix.Blocks.balanced_two_levels',
    'DegreeSix.Blocks.replicated_mark_count']) + '\n\n'
source += '\n'.join('#print axioms ' + name for name in names) + '\n'
target = ROOT / 'DegreeSix/PopulationBalancingAudit.lean'
if '--check' in sys.argv:
    assert target.read_text() == source
else:
    target.write_text(source)
print('PB declarations audited:', len(names))
