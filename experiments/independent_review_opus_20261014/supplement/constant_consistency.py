"""Exact check that catalogue pairs (E, C) satisfy C = c^2 E/(2m) with
c = g/V, g = T p(1-p), V = T^2 p(1-p) - beta(1-beta), p=r/m (main text, Sec. C3),
plus the D6 factor 2025/524288 and the FCL-120 quartic at E~52.4033740715007."""
import json, re
from fractions import Fraction as F
ROOT = '/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/'
cat = {e['id']: e for e in json.load(open(ROOT + 'experiments/lab_scientific_review_20261014/catalogue_english.json'))['entries']}
def factor(m, T, r):
    p = F(r, m); k = (T * r) // m; beta = T * p - k
    g = T * p * (1 - p); V = T * T * p * (1 - p) - beta * (1 - beta); c = g / V
    return c * c / (2 * m)
cases = [  # (claim, m, T, r, E, C) transcribed from statements printed below
    ('FCL-145', 12, 4, 4, F(8, 3), F(16, 2025)), ('FCL-145', 8, 5, 3, F(275, 184), F(1546875, 398688256)),
    ('FCL-145', 8, 6, 3, F(21, 11), F(4725, 1362944)), ('FCL-160', 7, 3, 3, F(88, 49), F(14256, 823543)),
]
for k in ['FCL-121', 'FCL-160', 'FCL-166', 'FCL-175', 'FCL-229', 'FCL-231', 'FCL-145']:
    print(k, cat[k]['statement_en'][:420])
def num(s): a, b = s.split('/'); return F(int(a), int(b))
extra = []
s = cat['FCL-160']['statement_en']; mm = re.search(r'm=11,T=3,r=4.*?E=(\d+/\d+) and C=(\d+/\d+)', s)
if mm: extra.append(('FCL-160', 11, 3, 4, num(mm.group(1)), num(mm.group(2))))
s = cat['FCL-166']['statement_en']; mm = re.search(r'energy (\d+/\d+) and coefficient (\d+/\d+)', s)
if mm: extra.append(('FCL-166', 22, 3, 8, num(mm.group(1)), num(mm.group(2))))
s = cat['FCL-229']['statement_en']; mm = re.search(r'E=(\d+/\d+) and C_IG=(\d+/\d+)', s)
if mm: extra.append(('FCL-229', 9, 4, 5, num(mm.group(1)), num(mm.group(2))))
for (k, m, T, r, E, C) in cases + extra:
    print(f"{k} (m,T,r)=({m},{T},{r}): c^2/(2m)={factor(m,T,r)}  c^2E/(2m)==C: {factor(m,T,r)*E == C}")
print('D6 factor (16,3,10):', factor(16, 3, 10), '== 2025/524288:', factor(16, 3, 10) == F(2025, 524288))
from decimal import Decimal as D, getcontext
getcontext().prec = 40
E = D('52.4033740715007')
print('FCL-120 quartic at E:', 2025 * E ** 4 - 406701 * E ** 3 + 30389427 * E ** 2 - 999141867 * E + 12161336473, '(relative to terms ~', 2025 * E ** 4, ')')
for (k, m, T, r, E, C) in [('FCL-175', 28, 3, 10, F(2486187, 450938), F(45310758075, 3880404462592)),
                           ('FCL-231', 23, 5, 10, F(704326304, 218700093), F(37197232930000, 12668659314119091))]:
    print(f"{k} (m,T,r)=({m},{T},{r}): c^2E/(2m)==C: {factor(m,T,r)*E == C}")
for (m, r, C) in [(11, 4, F(63438732, 5486524417)), (12, 5, F(848578325, 72370962432))]:
    print(f"FCL-121 (m,T,r)=({m},3,{r}): implied E = C/(c^2/2m) = {C / factor(m, 3, r)}")
