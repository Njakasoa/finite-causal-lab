#!/usr/bin/env python3
"""Verify the local WSL v0.4 PDF against the accepted PB theorem audit."""
from pathlib import Path
import hashlib
import json
import re
import shutil
import fitz

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
SOURCE = REPO / 'manuscripts/degree_six/main_v0_4.tex'
PDF = SOURCE.with_suffix('.pdf')
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())


def main():
    folder = sorted(SESSION.glob('attempt[0-9][0-9][0-9]'))[-1]
    compilation = read(folder / 'compilation.json')
    assert compilation['returncode'] == 0 and compilation['only_cached']
    assert 'WSL2' in compilation['os_release'] and compilation['shell_escape_disabled']
    assert sha(SOURCE) == compilation['source_sha256'] == sha(folder / SOURCE.name)
    output = folder / PDF.name
    assert sha(output) == compilation['pdf_sha256']
    assert sha(folder / 'console.log') == compilation['console_sha256']
    base = read(REPO / 'experiments/lean_global_20261012/general_pb_return_baseline.json')
    assert all(sha(REPO / p) == h for p, h in base['preserved_manuscript_artifacts'].items())
    source = SOURCE.read_text(); previous = SOURCE.with_name('main_v0_3.tex').read_text()
    pattern = r'\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}'
    assert re.findall(pattern, source, re.S) == re.findall(pattern, previous, re.S)
    assert source.split(r'\begin{thebibliography}', 1)[1] == previous.split(r'\begin{thebibliography}', 1)[1]
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    report_path = REPO / (SESSION / 'lean_report_path.txt').read_text().strip()
    report = read(report_path)
    assert report['status'] == 'PASS_LEAN_GENERAL_PB_CANONICAL_RETURN_AND_CP'
    assert report['general_pb_claim_fcl140_closed']
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    assert len(names) == len(set(names)) == 37
    assert set(names) <= set(report['axiom_audit'])
    log = (folder / 'console.log').read_text()
    assert not re.search(r'Missing character|undefined references|undefined control sequence', log, re.I)
    doc = fitz.open(output)
    text = '\n'.join(page.get_text() for page in doc)
    assert len(doc) >= 23 and '??' not in text and '\ufffd' not in text
    outside = []
    for i, page in enumerate(doc):
        assert page.get_text().strip()
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line['spans']:
                    x0, y0, x1, y1 = span['bbox']
                    if x0 < -1 or y0 < -1 or x1 > page.rect.width + 1 or y1 > page.rect.height + 1:
                        outside.append([i + 1, span['text'], span['bbox']])
    assert not outside
    shutil.copyfile(output, PDF)
    paths = [SOURCE, PDF, folder / 'compilation.json', folder / 'console.log',
             folder / SOURCE.name, SESSION / 'compile_wsl.py', SESSION / 'prepare.py',
             SESSION / 'lean_report_path.txt', SESSION / 'internal_review.md', Path(__file__)]
    assert (SESSION / 'internal_review.md').exists()
    result = {
        'status': 'PASS_WSL_MANUSCRIPT_V0_4_PB_SYNC', 'date': '2026-10-13',
        'version': '0.4-local', 'pages': len(doc), 'audited_lean_identifiers': names,
        'lean_validation': str(report_path.relative_to(REPO)), 'lean_validation_sha256': sha(report_path),
        'all_14_mathematical_statements_and_proofs_preserved': True,
        'all_15_bibliographic_entries_preserved': True, 'previous_v0_2_and_v0_3_preserved': True,
        'outside_page_text': outside, 'unresolved_references': False, 'missing_characters': False,
        'compilation': compilation,
        'typographic_warnings': [s for s in log.splitlines() if 'Overfull' in s or 'Underfull' in s],
        'new_footprint': 'New local version only; no external compilation or publication',
        'independent_internal_review': 'experiments/manuscript_pb_return_sync_20261013/internal_review.md',
        'novelty_established': False, 'goal_complete': False,
        'artifacts_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
        'registry_draft': {
            'date': '2026-10-13', 'version': '0.4-local', 'source': str(SOURCE.relative_to(REPO)),
            'source_sha256': sha(SOURCE),
            'status': 'PB général sur une classe CP admissible non vide synchronisé avec Lean; autres résultats généraux et NP53 complets ouverts; non soumis.'},
        'registry_output': {
            'date': '2026-10-13', 'version': '0.4-local', 'pages': len(doc),
            'path': str(PDF.relative_to(REPO)), 'sha256': sha(PDF),
            'verification': str((SESSION / 'verification.json').relative_to(REPO)),
            'status': 'Compilation WSL Tectonic épinglée réussie; 37 noms Lean vérifiés, références résolues, aucun caractère manquant ou texte hors page; non publié.'}}
    (SESSION / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps({'status': result['status'], 'pages': len(doc), 'pdf_sha256': sha(PDF),
                      'lean_validation_sha256': sha(report_path)}))


if __name__ == '__main__':
    main()
