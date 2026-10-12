"""Cross-check manuscript mathematics, references and frozen pre-existing files.

Standard library only. This is not a TeX compiler or a formal proof checker.
Run the historical scientific replays separately, with --report to this folder.
"""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import collections
import json
import re
import signal
import subprocess
import time

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
BASE = 'fbd5376784a88f3665f4662bb1b9056820ec832a'
ALLOWED_UPDATES = {'README.md', 'STATE.md', 'RESEARCH_QUESTION.md', 'reports/claims.json', 'manuscripts/degree_six/main.tex', 'manuscripts/degree_six/README.md'}


def read_json(path):
    return json.loads((ROOT / path).read_text())


def section(text, start, end):
    return text.split(start, 1)[1].split(end, 1)[0]


def polynomial(text, variable='X'):
    text = re.sub(r'\\frac\{(-?\d+)\}\{(\d+)\}', r'\1/\2', text)
    text = text.replace('\\notag', '').replace('\\theta', 'X').replace('\\tau', 'X')
    text = re.sub(r'[\s&\\{}$]', '', text).strip('.,')
    text = re.sub(r'([+-]?\d+)' + variable + r'/(\d+)', r'\1/\2' + variable, text)
    terms = re.findall(r'[+-]?\d+(?:/\d+)?(?:' + variable + r'(?:\^\d+)?)?|[+-]?' + variable + r'(?:\^\d+)?', text)
    assert ''.join(terms) == text, ('unparsed polynomial', text, terms)
    result = []
    for term in terms:
        if variable in term:
            coefficient, suffix = term.split(variable)
            degree = int(suffix[1:]) if suffix else 1
            value = F(coefficient if coefficient not in ('', '+', '-') else coefficient + '1')
        else:
            degree, value = 0, F(term)
        while len(result) <= degree:
            result.append(F(0))
        result[degree] += value
    while len(result) > 1 and result[-1] == 0:
        result.pop()
    return result


def main():
    signal.alarm(540)
    started = time.monotonic()
    tex = (ROOT / 'manuscripts/degree_six/main.tex').read_text()
    algebra = read_json('experiments/round52_candidate/algebra.json')
    exact = read_json('experiments/round52_candidate/verification.json')
    independent = read_json('experiments/round52_candidate_review/verification.json')
    claims = read_json('reports/claims.json')
    historical = json.loads(subprocess.check_output(['git', 'show', BASE + ':reports/claims.json'], cwd=ROOT, text=True))
    for key, value in historical.items():
        assert claims[key] == value, ('historical registry changed', key)
    assert len(claims['claims']) == 262
    assert len(claims['external_source_audits']) == 8
    assert claims['manuscript_drafts'][-1]['audit_id'] == 'MS-D6-STAB-20261012'

    baseline = read_json('experiments/manuscript_stability_20261012/baseline_sha256.json')
    changed = []
    for name, digest in baseline.items():
        path = ROOT / name
        assert path.is_file(), ('missing pre-existing file', name)
        if sha256(path.read_bytes()).hexdigest() != digest:
            changed.append(name)
            assert name in ALLOWED_UPDATES, ('frozen file changed', name)

    theta_block = section(tex, 'f(X)={}&', '\\end{align}')
    theta_poly = polynomial(theta_block)
    assert theta_poly == list(map(F, algebra['theta_polynomial']))
    energy_block = section(tex, 'P_E(Y)={}&', '\\end{align*}')
    energy_poly = polynomial(energy_block, 'Y')
    assert energy_poly == list(map(F, exact['energy_minimal_polynomial']))
    for name, key in [('D', 'determinant'), ('N', 'energy_numerator')]:
        block = section(tex, name + '(X)={}&', '\\\\' if name == 'D' else '.\n\\end{align*}')
        assert polynomial(block.rstrip(',')) == list(map(F, algebra[key])), key

    pencil = section(tex, 'P(X)=\\begin{pmatrix}', '\\end{pmatrix}')
    rows = [r.strip() for r in pencil.split('\\\\') if r.strip()]
    assert len(rows) == 4
    retained = [0, 2, 3, 4]
    for i, row in enumerate(rows):
        entries = row.split('&')
        assert len(entries) == 4
        for j, value in enumerate(entries):
            assert polynomial(value) == list(map(F, algebra['M0'][retained[i]][retained[j]])), (i, j)
    rhs = section(tex, 'b=\\begin{pmatrix}', '\\end{pmatrix}')
    assert [F(v) for v in rhs.split('\\\\')] == [F(algebra['b'][i]) for i in retained]

    table_rows = re.findall(r'^\$(C_1|D_1)\(([^)]+)\)\$&([^&]+)&\$(C_2|D_2)\(([^)]+)\)\$&([^\n]+)', tex, re.M)
    assert len(table_rows) == 7
    for index, row in enumerate(table_rows):
        first_name, first_indices, first_mass, second_name, second_indices, second_mass = row
        hard, soft = algebra['hard'][index], algebra['soft'][index]
        assert ('cube' if first_name == 'C_1' else 'line') == hard[0]
        assert list(map(int, first_indices.split(','))) == hard[1]
        assert polynomial(first_mass) == list(map(F, hard[2]))
        assert ('cube' if second_name == 'C_2' else 'line') == soft[0]
        assert list(map(int, second_indices.split(','))) == soft[1]
        expected = [F(soft[2]), F(soft[3])]
        while len(expected) > 1 and expected[-1] == 0:
            expected.pop()
        assert polynomial(second_mass.replace('\\\\', '')) == expected
    assert 'Masse divisée par $2/3$' in tex and 'Masse divisée par $14/3$' in tex

    populations = section(tex, '\\label{eq:populations}', '\\end{equation}')
    a = tuple(map(int, re.search(r'n_A=\(([^)]+)\)', populations).group(1).split(',')))
    s = tuple(map(int, re.search(r'n_S=\(([^)]+)\)', populations).group(1).split(',')))
    assert a == (3, 3, 9, 1) and s == (4, 2, 8, 2)
    charges = [F(v) for v in re.search(r'\\dd=\(([^)]+)\)', populations).group(1).split(',')]
    assert charges == list(map(F, ('-4/9', '5/9', '-2/15', '13/15')))
    assert all(sum(n * d for n, d in zip(pop, charges)) == 0 for pop in (a, s))
    assert sum(pop[2] * charges[2] + pop[3] * charges[3] for pop in (a, a, s)) == 0
    assert [q for q in range(45) if F(2*q-10, 9) % 1 == F(4,9) and F(q-5, 15) % 1 == F(2,15)] == [7]
    c_ig = F(45,128)
    gamma = c_ig ** 2 / 32
    assert gamma == F(independent['C_over_E']) == F(2025,524288)
    assert '\\newcommand{\\Gm}{\\frac{2025}{524288}}' in tex
    assert '(4N)^{270}' in tex
    lower = F(2651617505, 10**11)
    upper = F(2651617507, 10**11)
    assert [lower, upper] == list(map(F, exact['theta_interval']))
    assert '3008137596435651957' in tex and '1504068798217825979' in tex

    labels = re.findall(r'\\label\{([^}]+)\}', tex)
    references = re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', tex)
    bibliography = re.findall(r'\\bibitem\{([^}]+)\}', tex)
    citations = [key for value in re.findall(r'\\cite\{([^}]+)\}', tex) for key in value.split(',')]
    assert len(labels) == len(set(labels)) and set(references) <= set(labels)
    assert len(bibliography) == len(set(bibliography)) and set(citations) <= set(bibliography)
    for name in re.findall(r'\\path\{([^}]+)\}', tex):
        assert (ROOT / name).exists(), name
    environments = []
    for event, name in re.findall(r'\\(begin|end)\{([^}]+)\}', tex):
        if event == 'begin':
            environments.append(name)
        else:
            assert environments and environments.pop() == name, name
    assert not environments
    depth = 0
    for index, char in enumerate(tex):
        if index and tex[index - 1] == '\\':
            continue
        if char == '{':
            depth += 1
        elif char == '}':
            depth -= 1
            assert depth >= 0
    assert depth == 0

    audit = read_json('manuscripts/degree_six/prior_art_audit.json')
    assert len(audit['verified_primary_sources']) == 15
    assert set(bibliography) == {source['id'] for source in audit['verified_primary_sources']}
    assert len(audit['unverified_or_partial_sources']) == 8
    assert audit['new_mathematical_claims'] == 0
    for name, count in [('round52', 5), ('round53', 2)]:
        replay = read_json(f'experiments/manuscript_stability_20261012/{name}_replay.json')
        assert replay['status'] == 'PASS' and replay['scientific_replays'] == count
        assert (replay.get('energy_degree') or replay.get('field_degree')) == 6
    assert independent['connected_support'] and independent['labeled_margin_identities'] == 96
    assert independent['labeled_stationarity_identities'] == 48
    assert independent['strict_orbit_slacks'] == independent['zero_orbit_slacks'] == 14
    compiler = read_json('experiments/manuscript_stability_20261012/compiler.json')
    assert compiler['status'] == 'UNAVAILABLE'
    previous_registry = json.loads(subprocess.check_output(
        ['git', 'show', '0214b188dd7c0f6cdb244789600405df61f2b6a1:reports/claims.json'],
        cwd=ROOT, text=True))
    assert claims['manuscript_drafts'][:-1] == previous_registry['manuscript_drafts']
    stability = read_json('experiments/manuscript_stability_20261012/stability_verification.json')
    assert stability['status'] == 'PASS_EXACT_IDENTITIES_AND_INTEGER_CONSTRUCTION'
    assert stability['integer_construction']['residues_checked'] == 2700
    assert stability['constants']['upper_C0'] == '26488523603312640000'
    required = {'lem:scalar', 'eq:monomial_derivatives', 'lem:curvature',
                'eq:global_curvature', 'prop:upper', 'eq:integer_upper',
                'eq:weighted_gradient', 'lem:near', 'eq:hessian_limit',
                'eq:finite_profiles', 'eq:positive_limit', 'prop:IG'}
    assert required <= set(labels)
    assert tex.index('lem:scalar') < tex.index('lem:curvature') < tex.index('prop:upper') < tex.index('lem:near') < tex.index('prop:IG')
    assert 'Preuve condensée' not in tex and "aujourd'hui condensées" not in tex
    report = dict(status='PASS_CONTENT_AND_FROZEN_HISTORY',base_commit='0214b188dd7c0f6cdb244789600405df61f2b6a1',
                  theta_and_energy_polynomials=True,pencil_rhs_and_fourteen_masses=True,
                  determinant_and_energy_numerator=True,profile_and_congruences=True,
                  scalar_normalization=True,local_references_checked=len(references),labels=len(labels),
                  bibliography_sources=len(bibliography),partial_or_unverified_sources=8,
                  existing_claims_unchanged=262,existing_source_audits_unchanged=8,previous_draft_entries_unchanged=True,
                  stability_integer_residues=2700,proof_obligations_present=sorted(required),
                  preexisting_tracked_files=len(baseline),preexisting_files_unchanged=len(baseline)-len(changed),
                  allowed_preexisting_updates=sorted(changed),scientific_replays=7,
                  analytical_proofs_formalized=False,tex_compilation='UNAVAILABLE',
                  tex_checks='Reference, environment and brace consistency only; no compiler.',
                  elapsed_seconds=time.monotonic()-started,
                  manuscript_sha256=sha256((ROOT/'manuscripts/degree_six/main.tex').read_bytes()).hexdigest())
    (HERE/'verification.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps(report,indent=2,ensure_ascii=False))


if __name__ == '__main__':
    main()
