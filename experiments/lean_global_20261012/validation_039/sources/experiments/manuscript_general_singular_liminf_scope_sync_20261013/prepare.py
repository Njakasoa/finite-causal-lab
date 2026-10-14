#!/usr/bin/env python3
"""Reproduce the documentary-only 0.13 amendment from frozen 0.12."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys
import traceback

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_12.tex'
OLD_SHA256 = '14cb9222b04eb34fee16a06ab0803d3c296cb68499d44d0dffdfe9b8859e2f9c'
TARGET = OLD.with_name('main_v0_13.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_singular_liminf_sync_20261013/verification.json'
OLD_VERIFICATION_SHA256 = 'ce40ea1ddce7e3fb5327b1f9ff8f1bb2c2ede3ccea6b01466b802792e6e3a1b8'
KEY = 'validation_036'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
REPORT_SHA256 = '081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def replace_once(source, old, new):
    assert source.count(old) == 1, (old, source.count(old))
    return source.replace(old, new, 1)


def protected_parts(source):
    pattern = r'\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}'
    pieces = re.findall(pattern, source, re.S)
    counts = Counter(kind for kind, _ in pieces)
    assert sum(counts[k] for k in ('theorem', 'proposition', 'lemma', 'corollary')) == 14
    assert counts['proof'] == 13
    bibliography = source.split(r'\begin{thebibliography}', 1)[1]
    assert bibliography.count(r'\bibitem{') == 15
    return pieces, bibliography


def frozen_baseline():
    assert sha(OLD) == OLD_SHA256
    assert sha(OLD_VERIFICATION) == OLD_VERIFICATION_SHA256
    assert sha(REPORT) == REPORT_SHA256
    prior = read(OLD_VERIFICATION)
    assert prior['status'] == 'PASS_WSL_MANUSCRIPT_V0_12_GENERAL_SINGULAR_LIMINF_SYNC'
    assert prior['version'] == '0.12-local'
    assert prior['lean_validation'] == str(REPORT.relative_to(REPO))
    assert prior['lean_validation_sha256'] == REPORT_SHA256
    assert len(prior['audited_lean_identifiers']) == 114
    assert len(set(prior['audited_lean_identifiers'])) == 114
    assert len(prior['artifacts_sha256']) == 35
    assert len(prior['frozen_previous_manuscript_artifacts_sha256']) == 20
    assert len(prior['frozen_previous_verification_artifacts_sha256']) == 25
    assert len(prior['frozen_v0_10_verification_artifacts_sha256']) == 33
    for mapping in (prior['artifacts_sha256'],
                    prior['frozen_previous_manuscript_artifacts_sha256'],
                    prior['frozen_previous_verification_artifacts_sha256'],
                    prior['frozen_v0_10_verification_artifacts_sha256']):
        for relative, digest in mapping.items():
            assert sha(REPO / relative) == digest, relative
    manuscript_files = dict(prior['frozen_previous_manuscript_artifacts_sha256'])
    for extension in ('tex', 'pdf'):
        relative = f'manuscripts/degree_six/main_v0_12.{extension}'
        manuscript_files[relative] = prior['artifacts_sha256'][relative]
    assert len(manuscript_files) == 22
    for relative, digest in manuscript_files.items():
        assert sha(REPO / relative) == digest, relative
    assert prior['artifacts_sha256'][str(OLD.relative_to(REPO))] == OLD_SHA256
    report = read(REPORT)
    assert report['status'] == 'PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF'
    assert len(report['builds']) == prior['lean_modules'] == 395
    assert len(report['axiom_audit']) == prior['lean_audited_declarations'] == 2538
    assert report['new_audited_declarations'] == prior['lean_new_audited_declarations'] == 82
    assert set(prior['audited_lean_identifiers']) <= set(report['axiom_audit'])
    return report, prior, manuscript_files


def render(previous, report):
    """Change only version markers and the two missing G036 hypotheses."""
    assert previous == OLD.read_text() and sha(OLD) == OLD_SHA256
    assert report['status'] == 'PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF'
    assert previous.count('0.12-local') == 3
    source = previous.replace('0.12-local', '0.13-local')
    source = replace_once(
        source,
        'Pour une suite GH à orientation haute fixée le long du filtre',
        'Pour une suite GH avec $q\\to\\infty$, à orientation haute fixée le long du filtre')
    source = replace_once(
        source,
        'Les limites $A_q/q\\to B$ et $\\delta_q\\to\\delta$ sont des hypothèses explicites du théorème de suite',
        'La condition $q\\to\\infty$ et les limites $A_q/q\\to B$ et $\\delta_q\\to\\delta$ sont des hypothèses explicites du théorème de suite')
    source = replace_once(
        source,
        'avec $c=g/V$, le coefficient de pente GH, et',
        'avec $p=r/m$, $\\beta=Tr/m-\\lfloor Tr/m\\rfloor$, $g=Tp(1-p)$, '
        '$V=T^2p(1-p)-\\beta(1-\\beta)>0$ et $c=g/V$, coefficient de pente GH; de plus,')
    assert protected_parts(source) == protected_parts(previous)
    return source


def audit_render(source, previous, report):
    assert source == render(previous, report)
    assert protected_parts(source) == protected_parts(previous)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    assert names == read(OLD_VERIFICATION)['audited_lean_identifiers']
    assert len(names) == len(set(names)) == 114
    assert set(names) <= set(report['axiom_audit'])
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert source.count('0.13-local') == 3
    assert '\ufffd' not in source and '\t' not in source
    assert r'\\path{' not in source and r'\\Q' not in source
    return names


def next_folder(prefix):
    ids = [int(p.name[len(prefix):]) for p in SESSION.glob(prefix + '[0-9][0-9][0-9]')]
    folder = SESSION / f'{prefix}{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] == [KEY], 'Accepted G036 validation required'
    try:
        report, prior, manuscript_files = frozen_baseline()
        previous = OLD.read_text()
        source = render(previous, report)
        names = audit_render(source, previous, report)
        assert not (SESSION / 'verification.json').exists(), 'Verified 0.13 is immutable'
        if TARGET.exists() and TARGET.read_text() != source:
            old_sha = sha(TARGET)
            assert any(sha(p) == old_sha for p in
                       SESSION.glob('prepare_attempt[0-9][0-9][0-9]/main_v0_13.tex'))
        folder = next_folder('prepare_attempt')
        snapshot = folder / TARGET.name
        snapshot.write_text(source)
        TARGET.write_text(source)
        result = {
            'status': 'CERTIFICATE_SYNCHRONIZED',
            'source': str(TARGET.relative_to(REPO)), 'source_sha256': sha(TARGET),
            'source_snapshot': str(snapshot.relative_to(REPO)),
            'baseline_sha256': sha(OLD),
            'lean_validation': str(REPORT.relative_to(REPO)),
            'lean_validation_sha256': sha(REPORT),
            'lean_names': len(names), 'old_lean_names': 114,
            'mathematical_statements': 14, 'proofs': 13,
            'bibliographic_entries': 15,
            'frozen_previous_manuscript_artifacts': len(manuscript_files),
            'frozen_previous_verification_artifacts': len(prior['artifacts_sha256']),
            'frozen_v0_11_verification_artifacts':
                len(prior['frozen_previous_verification_artifacts_sha256']),
            'frozen_v0_10_verification_artifacts':
                len(prior['frozen_v0_10_verification_artifacts_sha256']),
        }
        (folder / 'preparation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False) + '\n')
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        folder = next_folder('prepare_failure')
        result = {'status': 'PREPARATION_FAILED', 'error': repr(exc),
                  'command': sys.argv, 'baseline': str(OLD.relative_to(REPO)),
                  'baseline_sha256': sha(OLD) if OLD.exists() else None,
                  'lean_validation': str(REPORT.relative_to(REPO)),
                  'lean_validation_sha256': sha(REPORT) if REPORT.exists() else None}
        (folder / 'failure.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        (folder / 'console.log').write_text(traceback.format_exc())
        raise


if __name__ == '__main__':
    main()
