#!/usr/bin/env python3
"""Check the local WSL PDF and exact manuscript/formal coverage correspondence."""
from pathlib import Path
import hashlib
import json
import re
import shutil
import fitz

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
SOURCE = REPO / 'manuscripts/degree_six/main_v0_3.tex'
PDF = SOURCE.with_suffix('.pdf')
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
read = lambda p: json.loads(p.read_text())


def main():
    folder = SESSION / 'attempt003'
    compilation = read(folder / 'compilation.json')
    assert compilation['returncode'] == 0 and compilation['only_cached']
    assert 'WSL2' in compilation['os_release'] and compilation['shell_escape_disabled']
    assert sha(SOURCE) == compilation['source_sha256'] == sha(folder / SOURCE.name)
    assert sha(folder / 'main_v0_3.pdf') == compilation['pdf_sha256']
    assert sha(folder / 'console.log') == compilation['console_sha256']
    old_source = REPO / 'manuscripts/degree_six/main.tex'
    old_pdf = old_source.with_suffix('.pdf')
    assert sha(old_source) == 'dc6887f4039cf09717bef408256824a7448a8dd63c74e3f31f52385af5dba2dd'
    assert sha(old_pdf) == 'fc20b411668baed787fb9f7f1685e5a433efdc2bb27287ee4cc767b8d06f3b12'
    source = SOURCE.read_text(); old = old_source.read_text()
    pattern = r'\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}'
    assert re.findall(pattern, source, re.S) == re.findall(pattern, old, re.S)
    assert source.split(r'\begin{thebibliography}', 1)[1] == old.split(r'\begin{thebibliography}', 1)[1]
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    report_path = REPO / 'experiments/lean_global_20261012/validation_026/verification.json'
    report = read(report_path)
    assert report['status'] == 'PASS_LEAN_GENERAL_PB_FOUNDATIONS_AND_ARITHMETIC_COROLLARIES'
    assert sha(report_path) == 'f8f82fd6c8158e0990dc6e1b33e8e67f7af0412f388ee86870dbee8c1b57da82'
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    assert len(names) == len(set(names)) == 33
    assert set(names) <= set(report['axiom_audit'])
    log = (folder / 'console.log').read_text()
    assert not re.search(r'Missing character|undefined references|undefined control sequence', log, re.I)
    doc = fitz.open(folder / 'main_v0_3.pdf')
    text = '\n'.join(page.get_text() for page in doc)
    assert len(doc) == 23 and '??' not in text and '\ufffd' not in text
    outside = []
    for i, page in enumerate(doc):
        assert page.get_text().strip()
        for block in page.get_text('dict')['blocks']:
            for line in block.get('lines', []):
                for span in line['spans']:
                    x0, y0, x1, y1 = span['bbox']
                    if x0 < -1 or y0 < -1 or x1 > page.rect.width+1 or y1 > page.rect.height+1:
                        outside.append([i+1, span['text'], span['bbox']])
    assert not outside
    shutil.copyfile(folder / 'main_v0_3.pdf', PDF)
    paths = [SOURCE, PDF, folder / 'compilation.json', folder / 'console.log',
             folder / SOURCE.name, SESSION / 'compile_wsl.py', Path(__file__)]
    result = {
        'status': 'PASS_WSL_MANUSCRIPT_V0_3_LEAN_SYNC', 'date': '2026-10-13',
        'version': '0.3-local', 'pages': len(doc), 'audited_lean_identifiers': names,
        'lean_validation': str(report_path.relative_to(REPO)), 'lean_validation_sha256': sha(report_path),
        'all_14_mathematical_statements_and_proofs_preserved': True,
        'all_15_bibliographic_entries_preserved': True, 'previous_v0_2_preserved': True,
        'outside_page_text': outside, 'unresolved_references': False, 'missing_characters': False,
        'compilation': compilation, 'typographic_warnings': [s for s in log.splitlines() if 'Overfull' in s or 'Underfull' in s],
        'independent_internal_review': 'Sol, effort Max; 33 Lean identifiers, exact statement/proof preservation and visual review of coverage pages; no scientific issue found',
        'new_footprint': 'New version only; local rendering, no external compilation or publication',
        'novelty_established': False, 'goal_complete': False,
        'artifacts_sha256': {str(p.relative_to(REPO)): sha(p) for p in paths},
        'registry_draft': {
            'date': '2026-10-13', 'version': '0.3-local', 'source': str(SOURCE.relative_to(REPO)),
            'source_sha256': sha(SOURCE),
            'status': 'Carte des preuves Lean jusqu’à026 synchronisée; PB général et conséquences NP53 complètes explicitement ouverts; non soumis.'},
        'registry_output': {
            'date': '2026-10-13', 'version': '0.3-local', 'pages': len(doc),
            'path': str(PDF.relative_to(REPO)), 'sha256': sha(PDF),
            'verification': str((SESSION / 'verification.json').relative_to(REPO)),
            'status': 'Compilation WSL Tectonic épinglée réussie; 33 noms Lean contrôlés, références résolues, aucun caractère manquant ou texte hors page; non publié.'}}
    (SESSION / 'verification.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
    print(json.dumps({'status': result['status'], 'pages': len(doc), 'pdf_sha256': sha(PDF),
                      'coverage_identifiers': len(names), 'lean_validation_sha256': sha(report_path)}))


if __name__ == '__main__':
    main()
