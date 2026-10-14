"""Heuristic cross-check of formalization / refutation / conditionality markers
between catalogue_english.json (== supplement catalogue text) and the French
registry reports/claims.json, for all 262 claims.  Flags are leads for manual
review, not verdicts."""
import json, re
ROOT = '/home/njakasoa/.openclaw/workspace/projects/github/finite-causal-lab/'
cat = {e['id']: e for e in json.load(open(ROOT + 'experiments/lab_scientific_review_20261014/catalogue_english.json'))['entries']}
reg = {c['id']: c for c in json.load(open(ROOT + 'reports/claims.json'))['claims']}

def reg_lean(s):
    s = s.lower()
    neg = bool(re.search(r"(aucune|pas de|sans) formalisation|aucun théorème lean|non compil|aucune preuve .*lean", s))
    partial = 'partielle' in s or 'partiel' in s
    pos = bool(re.search(r"formalisation lean|lean compil|compilé|g0[0-9]{2}|formalisé", s))
    return neg, partial, pos

def cat_lean(s):
    t = s.lower()
    neg = bool(re.search(r"no (compiled|complete compiled|general compiled|universal compiled)|no compiled|not .*compiled|no lean|no .*lean (theorem|statement|scope)|no .*formalization", t))
    lp = bool(re.search(r"\blp\b|partial(ly)? formaliz|partial formalization", t))
    pos = bool(re.search(r"\b(a/x/l|a/l|l)\b|compiled lean formalization|is compiled|compiles|are compiled|lean compiles|formalized|compiled g0", t))
    return neg, lp, pos

rows = []
for k in sorted(cat):
    e = cat[k]; r = reg[k]
    rs = ' | '.join(r['status']); cs = e['status_en']
    rn, rp, rpos = reg_lean(rs); cn, clp, cpos = cat_lean(cs)
    flags = []
    if cpos and not cn and not rpos: flags.append('CAT_claims_Lean_REG_silent')
    if cpos and not cn and rn and not rpos: flags.append('CAT_Lean_vs_REG_none')
    if rpos and not rn and cn and not cpos: flags.append('REG_Lean_vs_CAT_none')
    if rp and not clp and cpos and 'partial' not in cs.lower(): flags.append('REG_partial_vs_CAT_full?')
    if ('réfut' in rs.lower()) != ('refut' in cs.lower() or 'refuted' in cs.lower() or 'ce' in cs.lower().split(':')[0].lower()):
        if 'réfut' in rs.lower() or 'refuted' in cs.lower(): flags.append('REFUTATION_marker_mismatch')
    if ('conditionnel' in rs.lower()) and ('conditional' not in (cs + e['hypotheses_en'] + e['statement_en']).lower()):
        flags.append('REG_conditional_CAT_not')
    if flags:
        rows.append((k, e['family'], flags, cs[:260], rs[:400]))
for row in rows:
    print('==', row[0], row[1], row[2]); print('   CAT:', row[3]); print('   REG:', row[4])
print('flagged', len(rows), 'of', len(cat))
