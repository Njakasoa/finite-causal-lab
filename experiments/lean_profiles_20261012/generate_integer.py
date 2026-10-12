#!/usr/bin/env python3
"""Transcribe the immutable historical CP seed, using integers only."""
import ast
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
HISTORICAL = REPO / 'experiments/round52_candidate_review/check.py'
source = ast.parse(HISTORICAL.read_text())
node = next(n for n in source.body if isinstance(n, ast.FunctionDef) and n.name == 'seed_tensor')
pop = ((3, 3, 9, 1), (3, 3, 9, 1), (4, 2, 8, 2))
namespace = {'PER_MODE': pop, 'Counter': Counter}
exec(compile(ast.Module(body=[node], type_ignores=[]), str(HISTORICAL), 'exec'), namespace)
plans = {}
for name, q, increment in [('seed', 97, False), ('increment', 0, True)]:
    counts = Counter(namespace['seed_tensor'](q, increment))
    plans[name] = [[layer-1, *(sum(pop[t][:c])+i for t, c, i in edge), mass]
                   for (layer, edge), mass in sorted(counts.items())]
assert plans == json.loads((SESSION / 'integer_plans.json').read_text())

out = '''import DegreeSix.IntegerPlan

set_option autoImplicit false
noncomputable section
set_option maxHeartbeats 4000000
set_option maxRecDepth 8192

namespace DegreeSix.Coupling

'''
for name, rows in plans.items():
    out += f'def {name}Plan : IntegerPlan := [\n'
    out += ',\n'.join(f'  ⟨{l}, ![{i},{j},{k}], {mass}⟩' for l, i, j, k, mass in rows)
    out += ']\n\n'
out += '''def seedLower (t : Fin 3) (i : Labels) : ℕ :=
  (if (category t i).val<2 then 20 else 6)+(category t i).val%2

def incrementLower (t : Fin 3) (i : Labels) : ℕ :=
  if (category t i).val<2 then 10 else 3

def highIndicator (t : Fin 3) (i : Labels) : ℕ :=
  if (category t i).val<2 then 0 else 1

theorem seed_supported : centralPlan seedPlan := by
  norm_num [centralPlan,seedPlan,allowed,categoryAllowed,category]

theorem increment_supported : centralPlan incrementPlan := by
  norm_num [centralPlan,incrementPlan,allowed,categoryAllowed,category]

theorem seed_margins : ∀ l t i, integerMargin seedPlan l t i=
    if l=0 then seedLower t i else 97+highIndicator t i-seedLower t i := by decide +kernel

theorem increment_margins : ∀ l t i, integerMargin incrementPlan l t i=
    if l=0 then incrementLower t i else 45-incrementLower t i := by decide +kernel

theorem seed_lower_le : ∀ t i, seedLower t i ≤ 97+highIndicator t i := by decide +kernel

theorem increment_lower_le : ∀ t i, incrementLower t i ≤ 45 := by decide +kernel

end DegreeSix.Coupling
'''
target = REPO / 'formal/degree_six/DegreeSix/IntegerData.lean'
if '--check' in sys.argv:
    assert target.read_text() == out
else:
    target.write_text(out)
print(json.dumps({'seed_cells': len(plans['seed']), 'increment_cells': len(plans['increment']),
                  'historical_sha256': hashlib.sha256(HISTORICAL.read_bytes()).hexdigest(),
                  'source_sha256': hashlib.sha256(out.encode()).hexdigest()}))
