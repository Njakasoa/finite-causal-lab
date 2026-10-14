#!/usr/bin/env python3
"""Render local manuscript 0.8 from frozen 0.7 and the accepted G032 report.

``--draft`` is explicitly provisional and needs no G032 report. The accepted
mode reads all Lean counters from validation_032 rather than guessing them.
Neither mode compiles a PDF, edits 0.7, or publishes anything.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_7.tex'
TARGET = OLD.with_name('main_v0_8.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_gh_minimizers_sync_20261013/verification.json'
G031 = REPO / 'experiments/lean_global_20261012/validation_031/verification.json'
KEY = 'validation_032'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()

# Names to display, not a claim that G032 has accepted them in draft mode.
# Accepted mode verifies every identifier against the actual G032 axiom audit.
NEW_NAMES = (
    'DegreeSix.GeneralTensor.integer_domain_finite',
    'DegreeSix.GeneralTensor.integer_minimum_attained',
    'DegreeSix.GeneralTensor.finite_gh_integer_minimizer_divisibilities',
    'DegreeSix.GeneralTensor.finite_gh_integer_attainment_necessary',
    'DegreeSix.GeneralTensor.finite_gh_integer_realization',
    'DegreeSix.GeneralTensor.finite_gh_integer_attainment_iff',
    'DegreeSix.GeneralTensor.finite_gh_integer_minimum_eq_iff',
    'DegreeSix.GeneralTensor.finite_gh_integer_gap_pos_iff',
    'DegreeSix.GeneralTensor.finite_gh_binary_integer_criterion_iff',
)


def replace_once(source, old, new):
    assert source.count(old) == 1, old[:120]
    return source.replace(old, new, 1)


def replace_next_line(source, marker, replacement):
    assert source.count(marker) == 1, marker
    start = source.index(marker) + len(marker)
    assert source[start] == '\n'
    end = source.index('\n', start + 1)
    return source[:start + 1] + replacement + source[end:]


def frozen_baseline():
    old_ver = json.loads(OLD_VERIFICATION.read_text())
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_7_GENERAL_GH_MINIMIZERS_SYNC'
    assert old_ver['lean_validation'] == str(G031.relative_to(REPO))
    assert old_ver['lean_validation_sha256'] == sha(G031)
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    assert sha(OLD) == old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))]
    old_pdf = OLD.with_suffix('.pdf')
    assert sha(old_pdf) == old_ver['artifacts_sha256'][str(old_pdf.relative_to(REPO))]
    g031 = json.loads(G031.read_text())
    assert g031['status'] == 'PASS_LEAN_GENERAL_GH_ALL_MINIMIZERS'
    assert len(g031['builds']) == 340
    assert len(g031['source_sha256']) == 554
    return g031


def accepted_report(g031):
    report = json.loads(REPORT.read_text())
    assert report['status'] == 'PASS_LEAN_GENERAL_GH_INTEGER_ATTAINMENT'
    assert report['prior_validation'] == str(G031.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G031)
    assert report['preserved_compiled_modules'] == len(g031['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(g031['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == len(report['axiom_audit']) - len(g031['axiom_audit'])
    assert len(report['dependencies']) == len(g031['dependencies'])
    assert report['allowed_logical_axioms'] == g031['allowed_logical_axioms']
    assert set(g031['builds']) <= set(report['builds'])
    for name, old_build in g031['builds'].items():
        new_build = report['builds'][name]
        assert new_build['returncode'] == old_build['returncode'] == 0, name
        assert new_build['olean_sha256'] == old_build['olean_sha256'], name
        assert new_build['log_sha256'] == old_build['log_sha256'], name
        assert new_build['preserved_from'] == str(G031.relative_to(REPO)), name
        assert new_build['preserved_report_sha256'] == sha(G031), name
    for name, axioms in g031['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g031['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for relative in ('formal/degree_six/DegreeSix/GeneralTensorGHIntegerDomain.lean',
                     'formal/degree_six/DegreeSix/GeneralTensorGHIntegerArithmetic.lean',
                     'formal/degree_six/DegreeSix/GeneralTensorGHIntegerConstruction.lean',
                     'formal/degree_six/DegreeSix/GeneralTensorGHIntegerMinimum.lean'):
        assert report['source_sha256'].get(relative) == sha(REPO / relative), relative
    assert report['source_preservation']
    return report


def protected_parts(source):
    pattern = r'\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}'
    pieces = re.findall(pattern, source, re.S)
    counts = Counter(kind for kind, _ in pieces)
    assert sum(counts[k] for k in ('theorem', 'proposition', 'lemma', 'corollary')) == 14
    assert counts['proof'] == 13
    bibliography = source.split(r'\begin{thebibliography}', 1)[1]
    assert bibliography.count(r'\bibitem{') == 15
    return pieces, bibliography


def render(source, report, g031):
    validated = report is not None
    source = replace_once(source, 'Version de travail locale 0.7-local',
                          'Version de travail locale 0.8-local')
    if validated:
        status = (
            'Cette version 0.8-local conserve les quatorze énoncés, treize '
            'preuves et quinze références de 0.7. Dans le problème purement '
            'tensoriel GH.5 pour $m,T\\ge2$, $q\\ge1$, $0<r<m$, il existe '
            'un tenseur naturel de masse $n=mq+r$ atteignant la valeur '
            'relaxée $\\lambda$ '
            'si et seulement si $Tr\\mid ka$ et $T(m-r)\\mid(T-k)a$. '
            'Le vrai minimum entier égale $\\lambda$ exactement dans ces '
            'cas; sinon son écart à $\\lambda$ est strictement positif. '
            'Le domaine entier initial n\'impose ni équilibre des marges ni '
            'support sur deux couches. Les cas $b=0$, $k=0$ et $k=T-1$ sont '
            'inclus. FCL-062 reste partiellement formalisé car son succès '
            'robuste et son transducteur causal général ne sont pas raccordés. '
            'PB/FCL-140 et FCL-061 conservent leurs seules portées G028 et '
            'G031; FCL-071/072, les limites de l\'écart IG général, le pont '
            'causal et NP53 complet restent ouverts. Le certificat G032 '
            'accepté est détaillé à la section~\\ref{sec:lean}. Aucune '
            'publication ni antériorité nouvelle n\'est revendiquée.')
    else:
        status = (
            'Cette version 0.8-local est un brouillon de synchronisation '
            'qui conserve les quatorze énoncés, treize preuves et quinze '
            'références de 0.7. Le programme GH.5 purement tensoriel vise '
            'le critère $Tr\\mid ka$ et $T(m-r)\\mid(T-k)a$ pour l\'égalité '
            'du minimum entier et de la valeur relaxée. G032 est en attente; '
            'aucune clôture Lean de GH.5 ou de FCL-062 n\'est revendiquée '
            'ici. PB/FCL-140 et FCL-061 gardent leurs portées G028 et G031. '
            'FCL-071/072, les limites et le causal IG général, ainsi que '
            'NP53 complet restent ouverts. Aucun PDF 0.8, publication ou '
            'priorité historique n\'est revendiqué.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)

    start = source.index('Le certificat accepté le plus récent est G031:')
    end = source.index('\n', start)
    if validated:
        first = (
            f'Le certificat accepté le plus récent est G032: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouvelles depuis G031. '
            f'Les ${len(g031["builds"])}$ modules et '
            f'${len(g031["source_sha256"])}$ entrées gelées de G031 sont conservés; '
            f'${report["freshly_recompiled_modules"]}$ nouveaux modules '
            f'sont fraîchement recompilés. Les ${len(report["generation"])}$ '
            f'commandes de génération et ${len(report["dependencies"])}$ '
            'dépendances sont contrôlées. Le rapport contient les empreintes '
            'et axiomes des déclarations; les anciens modules ne sont pas '
            'présentés comme intégralement recompilés.')
    else:
        first = (
            'Le certificat accepté le plus récent demeure G031, avec la '
            'classification des minimiseurs de la relaxation réelle. Le '
            'rejeu G032 du critère GH.5 entier est en attente; aucun compte '
            'de modules ou de déclarations G032 n\'est présumé.')
    source = source[:start] + first + source[end:]

    row_label = 'G032.' if validated else 'À valider.'
    row_summary = (
        r'GH.5 tensoriel pour $m,T\ge2$, $q\ge1$, $0<r<m$: domaine naturel '
        r'sans marges initiales imposées; atteinte de $\lambda$ et égalité '
        r'des vrais minima si et seulement si $Tr\mid ka$ et '
        r'$T(m-r)\mid(T-k)a$; sinon écart strict. Cas $b=0$, $k=0$, '
        r'$k=T-1$ inclus. FCL-062 reste partiel pour le succès causal général.'
        if validated else
        r'Programme GH.5 tensoriel pour $m,T\ge2$, $q\ge1$, $0<r<m$: '
        r'domaine naturel sans marges initiales imposées; critère de '
        r'divisibilité et écart strict visés, encore à valider dans G032. '
        r'FCL-062 causal général reste ouvert.')
    row = (r'\\[1ex]' + '\n' + row_summary + '\n&\n' +
           '\\par\n'.join(r'\path{' + name + '}' for name in NEW_NAMES) +
           '\n&\n' + row_label + '\n')
    source = replace_once(source, 'G031.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G031.\n' + row + r'\\[1ex]' + '\nFCL-083:')
    if validated:
        source = replace_once(source,
            'vrai minimum relaxé et supremum scalaire; GH.5 entier reste ouvert.',
            'vrai minimum relaxé et supremum scalaire; GH.5 entier restait ouvert au jalon G030.')
        source = replace_once(source,
            'Cas $b=0$, $k=0$, $k=T-1$ inclus; GH.5 entier ouvert.',
            'Cas $b=0$, $k=0$, $k=T-1$ inclus; GH.5 entier restait ouvert au jalon G031.')

    explanation = (
        'Le domaine entier GH.5 est celui des tenseurs naturels de masse '
        '$n=mq+r$, sans restriction initiale de marges ou de support. Son '
        'plongement réel appartient au domaine relaxé; le minimum entier '
        'existe par finitude. Le critère arithmétique découle de la '
        'classification de tous les minimiseurs relaxés et de la '
        'divisibilité des quatre degrés de couche. Une construction entière '
        'réalise les cas divisibles; hors de ces cas, la finitude donne '
        'un écart strict. Pour $m=2$ et $r=1$, le même critère se réduit '
        'à $T\\mid nk(k+1)$, avec les paramètres finis ci-dessus. Cette '
        'conclusion est tensorielle : elle ne '
        'construit pas le transducteur causal ni le succès robuste général.') if validated else (
        'Le nouveau domaine entier GH.5 est le domaine naturel de masse '
        '$n=mq+r$, sans hypothèse initiale de marges équilibrées ou de '
        'support central. L\'existence du minimum est compilée localement; '
        'le critère de divisibilité, sa réalisation et son intégration '
        'dans G032 sont encore en attente dans ce brouillon. La '
        'spécialisation binaire $T\\mid nk(k+1)$ attend le même audit. Aucune '
        'conclusion opérationnelle générale n\'est inférée.')
    source = replace_once(source,
        'Cette équivalence ne détermine ni la réalisation entière GH.5 ni le succès causal général.\n\nLa clé ALG001',
        'Cette équivalence ne détermine ni la réalisation entière GH.5 ni le succès causal général.\n\n'
        + explanation + '\n\nLa clé ALG001')

    if validated:
        source = replace_once(source,
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028, G029, G030 et G031 renvoient',
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028, G029, G030, G031 et G032 renvoient')
        source = replace_once(source,
            r'\path{validation_030} et \path{validation_031}, sous',
            r'\path{validation_030}, \path{validation_031} et \path{validation_032}, sous')
    old_frontier = ('GH.5 entier (FCL-062), FCL-071/072, le causal IG général, '
                    'NP53.3--6, le degré minimal du témoin, la hauteur, le rayon, '
                    'Presburger et l\'antériorité restent ouverts.')
    if validated:
        new_frontier = (
            'GH.5 est compilé pour l\'atteinte de la valeur relaxée par un '
            'tenseur naturel et pour le critère de divisibilité, y compris '
            'l\'écart strict hors critère. FCL-062 reste partiel : son '
            'succès robuste et sa réalisation causale générale ne sont pas '
            'formalisés. FCL-071/072, les limites de l\'écart entier IG '
            'général, le causal IG, NP53.3--6, le degré minimal du témoin, '
            'la hauteur, le rayon, Presburger et l\'antériorité restent ouverts.')
    else:
        new_frontier = old_frontier + ' G032 est en attente pour GH.5 tensoriel.'
    source = replace_once(source, old_frontier, new_frontier)
    return source


def main():
    assert sys.argv[1:] in (['--draft'], [KEY])
    g031 = frozen_baseline()
    report = None if sys.argv[1:] == ['--draft'] else accepted_report(g031)
    previous = OLD.read_text()
    source = render(previous, report, g031)
    assert protected_parts(source) == protected_parts(previous)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(names) == len(set(names)) and set(names) == old_names | set(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
        assert 'G032 est en attente' not in source and 'À valider.' not in source
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    TARGET.write_text(source)
    ids = [int(p.name[15:]) for p in SESSION.glob('prepare_attempt[0-9][0-9][0-9]')]
    folder = SESSION / f'prepare_attempt{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    snapshot = folder / TARGET.name
    snapshot.write_bytes(TARGET.read_bytes())
    result = {'source': str(TARGET.relative_to(REPO)),
              'source_sha256': sha(TARGET),
              'source_snapshot': str(snapshot.relative_to(REPO)),
              'baseline_sha256': sha(OLD),
              'lean_validation': str(REPORT.relative_to(REPO)) if report else None,
              'lean_validation_sha256': sha(REPORT) if report else None,
              'status': 'CERTIFICATE_SYNCHRONIZED' if report else 'DRAFT_AWAITING_G032',
              'lean_names': len(names),
              'mathematical_statements': 14, 'proofs': 13,
              'bibliographic_entries': 15}
    (folder / 'preparation.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
