"""Parse supplement claim catalogue (lines 1540-4232) and compare with
catalogue_english.json and reports/claims.json. Read-only on sources."""
import json, re, sys, hashlib
ROOT = '/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/'
tex = open(ROOT + 'manuscripts/lab_review/supplement_v0_1.tex', encoding='utf-8').read().split('\n')
cat = json.load(open(ROOT + 'experiments/lab_scientific_review_20261014/catalogue_english.json'))
reg = json.load(open(ROOT + 'reports/claims.json'))
entries = {e['id']: e for e in cat['entries']}
regc = {c['id']: c for c in reg['claims']}

def untex(s):
    s = s.replace('\\textasciicircum{}', '^').replace('$\\equiv$', '≡').replace('$\\to$', '→')
    s = s.replace('\\par', '').replace('\\_', '_').replace('\\%', '%').replace('\\&', '&')
    s = s.replace('$\\leq$', '<=').replace('$\\geq$', '>=').replace('\\#','#')
    s = re.sub(r'\$\\(\w+)\$', r'\1', s)
    return s.strip()

def norm(s):
    s = s.replace('≡', '').replace('→', '').replace('$', '')
    return re.sub(r'[^A-Za-z0-9]', '', s).lower()

cur = None; out = {}; section = None
for i, line in enumerate(tex[1539:4232], start=1540):
    m = re.match(r'\\section\{(.*)\}', line)
    if m: section = m.group(1)
    m = re.match(r'.*\\texttt\{(FCL-\d+)\}', line)
    if m:
        cur = m.group(1); out[cur] = {'line': i, 'section': section}
        continue
    for key, lab in (('stmt', 'Statement.'), ('hyp', 'Hypotheses.'), ('status', 'Scientific status.'), ('ev', 'Evidence.')):
        tag = '\\noindent\\textbf{' + lab + '}'
        if cur and line.startswith(tag):
            out[cur][key] = untex(line[len(tag):])
            out[cur][key + '_line'] = i

missing = [k for k in entries if k not in out]
extra = [k for k in out if k not in entries]
print('parsed', len(out), 'missing', missing, 'extra', extra)
mism = []
for k, v in out.items():
    e = entries.get(k)
    if not e: continue
    for key, ek in (('stmt', 'statement_en'), ('hyp', 'hypotheses_en'), ('status', 'status_en')):
        if norm(v.get(key, '')) != norm(e[ek]):
            mism.append((k, key, v.get(key + '_line'), v.get(key, '')[:300], e[ek][:300]))
    # section vs family
fam = {f['code']: f['name_en'] for f in cat['families']}
secmis = [(k, v['section'], fam[entries[k]['family']]) for k, v in out.items() if k in entries and v['section'] != fam[entries[k]['family']]]
print('text mismatches:', len(mism))
for m in mism: print(json.dumps(m, ensure_ascii=False))
print('section/family mismatches:', len(secmis))
for s in secmis: print(s)
# registry status for reference
json.dump({k: {**v, 'registry_status': regc[k]['status'] if k in regc else None,
               'family': entries[k]['family'] if k in entries else None} for k, v in out.items()},
          open(ROOT + 'experiments/independent_review_opus_20261014/supplement/parsed_catalogue.json', 'w'), ensure_ascii=False, indent=1)
# families count
from collections import Counter
print(Counter(entries[k]['family'] for k in out if k in entries))
print([ (f['code'], f['count']) for f in cat['families']])
