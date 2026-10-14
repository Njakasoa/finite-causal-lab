#!/usr/bin/env python3
"""Verify and install the accepted, reviewed local manuscript 0.16 PDF."""
from pathlib import Path
import json
import re
import shutil
import sys

import fitz

from prepare import (G038, KEY, NEW_NAMES, OLD, OLD_VERIFICATION,
                     OLD_VERIFICATION_SHA256, REPO, REPORT, SESSION, TARGET,
                     accepted_report, audit_render, frozen_baseline, render,
                     sha)

PDF = TARGET.with_suffix('.pdf')


def read(path):
    return json.loads(path.read_text())


def latest_attempt():
    folders = sorted(SESSION.glob('attempt[0-9][0-9][0-9]'))
    assert folders, 'No archived 0.16 PDF compilation attempt'
    return folders[-1]


def final_preparation():
    folders = sorted(SESSION.glob('prepare_attempt[0-9][0-9][0-9]'))
    accepted = [p for p in folders if (p / 'preparation.json').exists() and
                read(p / 'preparation.json')['status'] == 'CERTIFICATE_SYNCHRONIZED']
    assert accepted, 'No accepted G039 preparation snapshot'
    return accepted[-1]


def check_pdf(path):
    with fitz.open(OLD.with_suffix('.pdf')) as previous:
        minimum_pages = len(previous)
    with fitz.open(path) as doc:
        text = '\n'.join(page.get_text() for page in doc)
        assert len(doc) >= minimum_pages
        assert '??' not in text and '\ufffd' not in text
        assert '0.16-local' in doc[0].get_text()
        assert 'G039' in text and 'FCL-073' in text and 'FCL-075' in text
        assert 'liminf' in text and 'régularisation' in text and 'G039' in text
        normalized = re.sub(r'\s+', '', text)
        for name in read(OLD_VERIFICATION)['audited_lean_identifiers'] + list(NEW_NAMES):
            assert name in normalized, name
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


def overfull_signatures(log):
    return set(re.findall(r'Overfull \\hbox \([^)]+\)', log))


def main():
    assert sys.argv[1:] == [KEY], 'Accepted G039 validation required'
    previous_report, prior, manuscripts = frozen_baseline()
    report = accepted_report(previous_report)
    source = TARGET.read_text()
    previous = OLD.read_text()
    assert source == render(previous, report), '0.16 must reproduce from frozen 0.15'
    names = audit_render(source, previous, report)
    assert len(names) == 139 + len(NEW_NAMES)

    folder = latest_attempt()
    compilation = read(folder / 'compilation.json')
    assert compilation['returncode'] == 0
    assert compilation['source_unchanged_during_compilation']
    assert compilation['only_cached'] and compilation['shell_escape_disabled']
    assert not compilation['document_uploaded'] and not compilation['external_publication']
    assert compilation['timeout_seconds'] <= 540
    assert 'WSL2' in compilation['os_release']
    toolchain = read(REPO / 'experiments/manuscript_pdf_wsl_20261012/toolchain.json')
    assert toolchain['release'] == 'tectonic@0.17.0'
    assert toolchain['executable_sha256'] == 'a98aa59ad5c1df39a6c9e56cbfc5088f2b11d6c179c0130b97998e4bd46a46da'
    assert compilation['tool_sha256'] == toolchain['executable_sha256']
    assert compilation['toolchain'] == toolchain['release']
    assert compilation['command'][1:3] == ['--untrusted', '--only-cached']
    snapshot = folder / TARGET.name
    output = folder / PDF.name
    console = folder / 'console.log'
    tex_log = folder / TARGET.with_suffix('.log').name
    assert sha(TARGET) == sha(snapshot) == compilation['source_sha256']
    assert sha(output) == compilation['pdf_sha256']
    assert sha(console) == compilation['console_sha256']
    assert sha(tex_log) == compilation['tex_log_sha256']
    log = console.read_text() + tex_log.read_text()
    assert not re.search(r'Missing character|undefined references|undefined control sequence',
                         log, re.I)
    pages, outside = check_pdf(output)
    old_folder = REPO / 'experiments/manuscript_general_singular_regularization_sync_20261013/attempt001'
    old_log = (old_folder / 'console.log').read_text() + (old_folder / 'main_v0_15.log').read_text()
    assert overfull_signatures(log) <= overfull_signatures(old_log), 'New overfull warning'

    review = SESSION / 'internal_review.md'
    assert review.exists() and 'REVUE_FINALE_G039_MANUSCRIT_ACHEVEE' in review.read_text()
    assert sha(TARGET) in review.read_text() and sha(output) in review.read_text()
    scope = SESSION / 'scope.md'
    progress = SESSION / 'progress_and_remaining.md'
    assert scope.exists() and progress.exists()
    preparation = final_preparation()
    preparation_meta = read(preparation / 'preparation.json')
    assert preparation_meta['source_sha256'] == sha(TARGET)
    assert preparation_meta['lean_validation_sha256'] == sha(REPORT)
    assert sha(preparation / TARGET.name) == sha(TARGET)
    assert not (SESSION / 'verification.json').exists(), 'Existing 0.16 certificate is immutable'
    if PDF.exists():
        assert sha(PDF) == sha(output), 'Existing 0.16 PDF differs from checked build'
    shutil.copyfile(output, PDF)
    paths = [TARGET, PDF]
    paths.extend(p for p in SESSION.rglob('*') if p.is_file() and p.name != 'verification.json')
    artifacts = {str(path.relative_to(REPO)): sha(path) for path in paths}
    assert len(manuscripts) == 28
    assert len(prior['artifacts_sha256']) == 27
    assert len(prior['frozen_previous_verification_artifacts_sha256']) == 18
    assert len(prior['frozen_v0_13_verification_artifacts_sha256']) == 17
    assert len(prior['frozen_v0_12_verification_artifacts_sha256']) == 35
    assert len(prior['frozen_v0_11_verification_artifacts_sha256']) == 25
    assert len(prior['frozen_v0_10_verification_artifacts_sha256']) == 33
    result = {
        'status': 'PASS_WSL_MANUSCRIPT_V0_16_GENERAL_CLASS_LIMIT_SYNC',
        'date': '2026-10-14', 'version': '0.16-local', 'pages': pages,
        'audited_lean_identifiers': names,
        'lean_validation': str(REPORT.relative_to(REPO)),
        'lean_validation_sha256': sha(REPORT),
        'previous_local_verification': str(OLD_VERIFICATION.relative_to(REPO)),
        'previous_local_verification_sha256': OLD_VERIFICATION_SHA256,
        'lean_modules': len(report['builds']),
        'lean_audited_declarations': report['audited_declarations'],
        'lean_new_audited_declarations': report['new_audited_declarations'],
        'lean_freshly_recompiled_modules': report['freshly_recompiled_modules'],
        'all_14_mathematical_statements_and_13_proofs_preserved': True,
        'all_15_bibliographic_entries_preserved': True,
        'all_139_previous_lean_identifiers_preserved': True,
        'previous_v0_2_through_v0_15_preserved': True,
        'frozen_previous_manuscript_artifacts_sha256': manuscripts,
        'frozen_previous_verification_artifacts_sha256': prior['artifacts_sha256'],
        'frozen_v0_14_verification_artifacts_sha256':
            prior['frozen_previous_verification_artifacts_sha256'],
        'frozen_v0_13_verification_artifacts_sha256':
            prior['frozen_v0_13_verification_artifacts_sha256'],
        'frozen_v0_12_verification_artifacts_sha256':
            prior['frozen_v0_12_verification_artifacts_sha256'],
        'frozen_v0_11_verification_artifacts_sha256':
            prior['frozen_v0_11_verification_artifacts_sha256'],
        'frozen_v0_10_verification_artifacts_sha256':
            prior['frozen_v0_10_verification_artifacts_sha256'],
        'outside_page_text': outside, 'unresolved_references': False,
        'missing_characters': False, 'compilation': compilation,
        'typographic_warnings': [line for line in log.splitlines()
                                 if 'Overfull' in line or 'Underfull' in line],
        'new_overfull_warnings': [],
        'new_footprint': 'Local documentary coverage of G039 only; no external publication',
        'author_internal_review': str(review.relative_to(REPO)),
        'novelty_established': False, 'goal_complete': False,
        'artifacts_sha256': artifacts,
        'registry_draft': {
            'date': '2026-10-14', 'version': '0.16-local',
            'source': str(TARGET.relative_to(REPO)), 'source_sha256': sha(TARGET),
            'status': ('G039 synchronisé : densité rationnelle et énergétique exacte, '
                       'approximation positive, majorant de la vraie norme bords inclus '
                       'et limite entière par classe vers le minimum effectivement ensemencé. '
                       'Critère complet du noyau, positivité des classes obstructives, '
                       'conséquences D6/opérationnelles, causal général et antériorité ouverts ; non soumis.')},
        'registry_output': {
            'date': '2026-10-14', 'version': '0.16-local', 'pages': pages,
            'path': str(PDF.relative_to(REPO)), 'sha256': sha(PDF),
            'verification': str((SESSION / 'verification.json').relative_to(REPO)),
            'status': (f'Compilation WSL Tectonic épinglée réussie ; {len(names)} noms Lean '
                       'audités, références résolues, aucun nouvel overfull ni '
                       'texte hors page ; non publié.')},
    }
    (SESSION / 'verification.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'pages': pages,
                      'pdf_sha256': sha(PDF),
                      'source_sha256': sha(TARGET),
                      'lean_validation_sha256': sha(REPORT)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
