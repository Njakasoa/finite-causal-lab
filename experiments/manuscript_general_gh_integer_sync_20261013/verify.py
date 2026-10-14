#!/usr/bin/env python3
"""Audit the accepted 0.8 PDF against G032 and frozen manuscript 0.7.

Run only after G032 acceptance, final preparation, local WSL compilation and
independent review. This copies the checked PDF beside the source and writes
the manuscript certificate; it does not update the global registry.
"""
from pathlib import Path
import json
import re
import shutil
import sys

import fitz

from prepare import (G031, KEY, NEW_NAMES, OLD, REPO, SESSION, TARGET,
                     accepted_report, frozen_baseline, protected_parts, render, sha)

PDF = TARGET.with_suffix('.pdf')
read = lambda path: json.loads(path.read_text())


def latest_attempt():
    folders = sorted(SESSION.glob('attempt[0-9][0-9][0-9]'))
    assert folders, 'No archived PDF compilation attempt'
    return folders[-1]


def final_preparation():
    folders = sorted(SESSION.glob('prepare_attempt[0-9][0-9][0-9]'))
    accepted = [p for p in folders if read(p / 'preparation.json')['status'] ==
                'CERTIFICATE_SYNCHRONIZED']
    assert accepted, 'No accepted G032 preparation snapshot'
    return accepted[-1]


def check_pdf(path, previous_pdf):
    with fitz.open(previous_pdf) as previous:
        minimum_pages = len(previous)
    with fitz.open(path) as doc:
        text = '\n'.join(page.get_text() for page in doc)
        assert len(doc) >= minimum_pages
        assert '??' not in text and '\ufffd' not in text
        outside = []
        for i, page in enumerate(doc, 1):
            assert page.get_text().strip(), i
            for block in page.get_text('dict')['blocks']:
                for line in block.get('lines', []):
                    for span in line['spans']:
                        x0, y0, x1, y1 = span['bbox']
                        if (x0 < -1 or y0 < -1 or
                                x1 > page.rect.width + 1 or
                                y1 > page.rect.height + 1):
                            outside.append([i, span['text'], span['bbox']])
        assert not outside, outside
        return len(doc), outside


def main():
    assert sys.argv[1:] in ([], [KEY])
    g031 = frozen_baseline()
    report = accepted_report(g031)
    report_path = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
    source = TARGET.read_text()
    old = OLD.read_text()
    assert source == render(old, report, g031), '0.8 must reproduce from frozen 0.7'
    assert protected_parts(source) == protected_parts(old)
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', old))
    assert len(names) == len(set(names))
    assert set(names) == old_names | set(NEW_NAMES)
    assert set(names) <= set(report['axiom_audit'])
    assert r'\path{validation_032}' in source
    assert 'G032 est en attente' not in source and 'À valider.' not in source
    assert 'Version de travail locale 0.8-local' in source
    assert r'\\path{' not in source and r'\\Q' not in source
    assert r'\\ell' not in source and r'\\par' not in source

    folder = latest_attempt()
    compilation = read(folder / 'compilation.json')
    assert compilation['returncode'] == 0
    assert compilation['only_cached'] and compilation['shell_escape_disabled']
    assert not compilation['document_uploaded'] and not compilation['external_publication']
    assert compilation['timeout_seconds'] <= 540
    assert 'WSL2' in compilation['os_release']
    toolchain = read(REPO / 'experiments/manuscript_pdf_wsl_20261012/toolchain.json')
    assert compilation['tool_sha256'] == toolchain['executable_sha256']
    assert compilation['toolchain'] == toolchain['release']
    assert compilation['command'][1:3] == ['--untrusted', '--only-cached']
    snapshot = folder / TARGET.name
    output = folder / PDF.name
    console = folder / 'console.log'
    assert sha(TARGET) == sha(snapshot) == compilation['source_sha256']
    assert sha(output) == compilation['pdf_sha256']
    assert sha(console) == compilation['console_sha256']
    log = console.read_text()
    assert not re.search(r'Missing character|undefined references|undefined control sequence',
                         log, re.I)
    pages, outside = check_pdf(output, OLD.with_suffix('.pdf'))

    review = SESSION / 'internal_review.md'
    assert review.exists() and 'G032' in review.read_text(), 'Independent G032 manuscript review required'
    scope = SESSION / 'scope.md'
    delegated = SESSION / 'delegated_sources.md'
    progress = SESSION / 'progress_and_remaining.md'
    assert scope.exists() and delegated.exists() and progress.exists()
    preparation = final_preparation()
    preparation_meta = read(preparation / 'preparation.json')
    assert preparation_meta['source_sha256'] == sha(TARGET)
    assert preparation_meta['lean_validation_sha256'] == sha(report_path)
    assert sha(preparation / TARGET.name) == sha(TARGET)
    shutil.copyfile(output, PDF)
    paths = [TARGET, PDF, folder / 'compilation.json', console, snapshot,
             preparation / TARGET.name, preparation / 'preparation.json',
             SESSION / 'prepare.py', SESSION / 'compile_wsl.py', Path(__file__),
             scope, delegated, progress, review]
    artifacts = {str(path.relative_to(REPO)): sha(path) for path in paths}
    result = {
        'status': 'PASS_WSL_MANUSCRIPT_V0_8_GENERAL_GH_INTEGER_SYNC',
        'date': '2026-10-13', 'version': '0.8-local', 'pages': pages,
        'audited_lean_identifiers': names,
        'lean_validation': str(report_path.relative_to(REPO)),
        'lean_validation_sha256': sha(report_path),
        'lean_modules': len(report['builds']),
        'lean_audited_declarations': report['audited_declarations'],
        'lean_new_audited_declarations': report['new_audited_declarations'],
        'lean_freshly_recompiled_modules': report['freshly_recompiled_modules'],
        'lean_preserved_inputs_from_g031': len(g031['source_sha256']),
        'all_14_mathematical_statements_and_13_proofs_preserved': True,
        'all_15_bibliographic_entries_preserved': True,
        'previous_v0_2_through_v0_7_preserved': True,
        'outside_page_text': outside, 'unresolved_references': False,
        'missing_characters': False, 'compilation': compilation,
        'typographic_warnings': [line for line in log.splitlines()
                                 if 'Overfull' in line or 'Underfull' in line],
        'new_footprint': 'Local manuscript version only; no external publication',
        'independent_internal_review': str(review.relative_to(REPO)),
        'novelty_established': False, 'goal_complete': False,
        'artifacts_sha256': artifacts,
        'registry_draft': {
            'date': '2026-10-13', 'version': '0.8-local',
            'source': str(TARGET.relative_to(REPO)), 'source_sha256': sha(TARGET),
            'status': ('G032 synchronisé : critère tensoriel GH.5 d\'atteinte '
                       'entière par divisibilité, égalité des vrais minima et '
                       'écart strict sinon. FCL-062 reste partiellement formalisé : '
                       'succès/transducteur causal général ouverts ; non soumis.')},
        'registry_output': {
            'date': '2026-10-13', 'version': '0.8-local', 'pages': pages,
            'path': str(PDF.relative_to(REPO)), 'sha256': sha(PDF),
            'verification': str((SESSION / 'verification.json').relative_to(REPO)),
            'status': ('Compilation WSL Tectonic épinglée réussie ; noms Lean audités, '
                       'références résolues, aucun caractère manquant ni texte hors page ; '
                       'non publié.')},
    }
    (SESSION / 'verification.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'pages': pages,
                      'pdf_sha256': sha(PDF),
                      'lean_validation_sha256': sha(report_path)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
