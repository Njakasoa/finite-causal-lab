#!/usr/bin/env python3
"""Reproduce local manuscript 0.9 from frozen 0.8 and accepted G033.

Only coverage prose and the Lean coverage table change. The fourteen
mathematical statements, thirteen proofs, and fifteen references are frozen.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_8.tex'
TARGET = OLD.with_name('main_v0_9.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_gh_integer_sync_20261013/verification.json'
G032 = REPO / 'experiments/lean_global_20261012/validation_032/verification.json'
KEY = 'validation_033'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()

NEW_NAMES = (
    'DegreeSix.GeneralTensor.finite_gh_quantitative_root',
    'DegreeSix.GeneralTensor.finite_gh_constant_integer_reference',
    'DegreeSix.GeneralTensor.finite_gh_index_stabilizes',
    'DegreeSix.GeneralTensor.finite_gh_weighted_hgraph',
    'DegreeSix.GeneralTensor.finite_gh_eventual_constant_upper_regular',
    'DegreeSix.GeneralTensor.finite_gh_matrix_integer_minimum_eq',
    'DegreeSix.GeneralTensor.finite_gh_eventual_integer_upper',
    'DegreeSix.GeneralTensor.finite_gh_eventual_near_minimizers',
    'DegreeSix.GeneralTensor.finite_gh_eventual_integer_minimizers',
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


def replace_line_start(source, prefix, replacement):
    assert source.count(prefix) == 1, prefix
    start = source.index(prefix)
    assert start == 0 or source[start - 1] == '\n'
    end = source.index('\n', start)
    return source[:start] + replacement + source[end:]


def frozen_baseline():
    old_ver = json.loads(OLD_VERIFICATION.read_text())
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_8_GENERAL_GH_INTEGER_SYNC'
    assert old_ver['lean_validation'] == str(G032.relative_to(REPO))
    assert old_ver['lean_validation_sha256'] == sha(G032)
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    assert sha(OLD) == old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))]
    old_pdf = OLD.with_suffix('.pdf')
    assert sha(old_pdf) == old_ver['artifacts_sha256'][str(old_pdf.relative_to(REPO))]
    g032 = json.loads(G032.read_text())
    assert g032['status'] == 'PASS_LEAN_GENERAL_GH_INTEGER_ATTAINMENT'
    assert len(g032['builds']) == 345
    assert len(g032['source_sha256']) == 576
    return g032


def accepted_report(g032):
    report = json.loads(REPORT.read_text())
    assert report['status'] == 'PASS_LEAN_GENERAL_EVENTUAL_INTEGER_STRUCTURE'
    assert report['prior_validation'] == str(G032.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G032)
    assert report['preserved_compiled_modules'] == len(g032['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(g032['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == len(report['axiom_audit']) - len(g032['axiom_audit'])
    assert len(report['dependencies']) == len(g032['dependencies'])
    assert report['allowed_logical_axioms'] == g032['allowed_logical_axioms']
    assert set(g032['builds']) <= set(report['builds'])
    for name, old_build in g032['builds'].items():
        new_build = report['builds'][name]
        assert new_build['returncode'] == old_build['returncode'] == 0, name
        assert new_build['olean_sha256'] == old_build['olean_sha256'], name
        assert new_build['log_sha256'] == old_build['log_sha256'], name
        assert new_build['preserved_from'] == str(G032.relative_to(REPO)), name
        assert new_build['preserved_report_sha256'] == sha(G032), name
    for name, axioms in g032['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g032['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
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


def render(source, report, g032):
    source = replace_once(source, 'Version de travail locale 0.8-local',
                          'Version de travail locale 0.9-local')
    status = (
        'Cette version 0.9-local conserve littéralement les quatorze énoncés, '
        'treize preuves et quinze références de 0.8. Elle synchronise la carte '
        'de couverture Lean avec G033 : pour tout format tensoriel fixé '
        '$m,T\\ge2$, $0<r<m$, une borne éventuelle inverse-cubique du vrai '
        'écart entier et la structure de tous ses minimiseurs naturels sont '
        'compilées. Une référence optimale constante par couche et un tenseur '
        'entier proche donnent cette borne dans les formats réguliers; le cas '
        'matriciel exceptionnel a un écart nul. Les constantes historiques '
        'EC.1 et le seuil de FCL-071 ne sont pas reproduits. Ce paragraphe '
        'décrit une couverture formelle, sans ajouter de nouvel énoncé '
        'mathématique. FCL-062 causal, le pont causal IG général, NP53 '
        'complet et l\'antériorité restent ouverts; aucune publication '
        'n\'est revendiquée.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)

    first = (
        f'Le certificat accepté le plus récent est G033: il couvre '
        f'${len(report["builds"])}$ modules et '
        f'${report["audited_declarations"]}$ déclarations auditées, dont '
        f'${report["new_audited_declarations"]}$ nouvelles depuis G032. '
        f'Les ${len(g032["builds"])}$ modules et '
        f'${len(g032["source_sha256"])}$ entrées gelées de G032 sont conservés; '
        f'${report["freshly_recompiled_modules"]}$ nouveaux modules '
        f'sont fraîchement recompilés. Les ${len(report["generation"])}$ '
        f'commandes de génération et ${len(report["dependencies"])}$ '
        'dépendances sont contrôlées. Le rapport contient les empreintes et '
        'axiomes des déclarations; les anciens modules ne sont pas présentés '
        'comme intégralement recompilés.')
    source = replace_next_line(source,
        r'\subsection{Compagnon Lean accepté et carte de couverture}\label{sec:lean}', first)
    doc_r2 = (
        'L\'audit G033 exclut les avertissements, \\texttt{sorry}, '
        '\\texttt{admit}, \\texttt{native\\_decide} et tout nouvel axiome '
        'mathématique. Ses trois dépendances logiques déclarées sont '
        '\\texttt{Classical.choice}, \\texttt{Quot.sound} et '
        '\\texttt{propext}. Lean 4.34.1 et les neuf dépendances locales, '
        'dont mathlib, sont épinglés dans le certificat. Les anciennes lignes '
        'du tableau restent des repères de provenance et non des compteurs '
        'du rejeu G033.')
    source = replace_line_start(source, 'Le certificat G026, accepté', doc_r2)
    source = replace_once(source,
        'L\'égalité spectrale suppose une racine positive de GH.4; FCL-071/072 restent ouverts.',
        'L\'égalité spectrale suppose une racine positive de GH.4; FCL-071/072 étaient encore ouverts au jalon G029.')

    row_summary = (
        r'G033, portée tensorielle éventuelle pour chaque format fixé '
        r'$m,T\ge2$, $0<r<m$: dans la branche régulière, une référence GH '
        r'optimale C constante sur chaque couche et le même tenseur naturel '
        r'arrondi A proche de C satisfont '
        r'$\lambda_q\le\nu(A)\le\lambda_q+C_{m,T,r}/q^3$. '
        r'Pour tout format, $0\le\lambda_q^{\mathrm{ent}}-\lambda_q'
        r'\le C_{m,T,r}/q^3$ dès $q\ge Q_{m,T,r}$. '
        r'Tout minimiseur naturel du domaine entier complet a alors marges '
        r'$q/q+1$, support aux couches $k=\lfloor Tr/m\rfloor$ et $k+1$, '
        r'et masses $mq+r-b,b$ avec $b=Tr(q+1)-k(mq+r)$. '
        r"Le cas matriciel exceptionnel établit séparément l'égalité des "
        r'minima; constantes historiques EC.1 de FCL-071 non reproduites.')
    row = (r'\\[1ex]' + '\n' + row_summary + '\n&\n' +
           '\\par\n'.join(r'\path{' + name + '}' for name in NEW_NAMES) +
           '\n&\nG033.\n')
    source = replace_once(source, 'G032.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G032.\n' + row + r'\\[1ex]' + '\nFCL-083:')

    explanation = (
        'Dans G033, pour tout format fixé $m,T\\ge2$ et $0<r<m$, '
        'en notant $\\lambda_q^{\\mathrm{ent}}$ son vrai minimum entier, '
        'la construction donne un seuil et un coefficient dépendant du format '
        'tels que le vrai minimum entier dépasse le minimum relaxé d\'au plus '
        '$C/q^3$ pour tout $q$ au-delà du seuil. Dans les formats réguliers, '
        'la même référence réelle est constante sur chaque couche GH et le '
        'même tenseur entier arrondi lui est proche cellule par cellule; '
        'l\'activité, le contrôle de graphe pondéré et le résidu sont '
        'dérivés. Au cas $T=2$, $m=2r$, les minima sont égaux exactement. '
        'Le résultat de structure s\'applique ensuite à tous les minimiseurs '
        'naturels du domaine entier complet, sans supposer au départ '
        'symétrie, marges équilibrées ni support central : leurs marges '
        'sont $q/q+1$, leur support est dans les couches '
        '$k=\\lfloor Tr/m\\rfloor,k+1$, et les masses de couche sont '
        '$mq+r-b,b$, avec $b=Tr(q+1)-k(mq+r)$. Le seuil global de structure '
        'inclut un témoin existentiel; les constantes historiques EC.1 et '
        'le seuil de FCL-071 ne sont pas identifiés à ces constantes '
        'grossières. Il ne s\'agit ni d\'une limite exacte de '
        '$q^3(\\lambda_q^{\\mathrm{ent}}-\\lambda_q)$, ni d\'une '
        'classification interne des tenseurs ayant cette structure.')
    source = replace_once(source,
        'Cette conclusion est tensorielle : elle ne construit pas le transducteur causal ni le succès robuste général.\n\nLa clé ALG001',
        'Cette conclusion est tensorielle : elle ne construit pas le transducteur causal ni le succès robuste général.\n\n'
        + explanation + '\n\nLa clé ALG001')
    source = replace_once(source,
        'G030, G031 et G032 renvoient',
        'G030, G031, G032 et G033 renvoient')
    source = replace_once(source,
        r'\path{validation_031} et \path{validation_032}, sous',
        r'\path{validation_031}, \path{validation_032} et \path{validation_033}, sous')
    old_frontier = (
        'FCL-071/072, les limites de l\'écart entier IG général, le causal IG, '
        'NP53.3--6, le degré minimal du témoin, la hauteur, le rayon, '
        'Presburger et l\'antériorité restent ouverts.')
    new_frontier = (
        'G033 formalise la borne éventuelle inverse-cubique du minimum '
        'entier tensoriel et la structure de tous ses minimiseurs naturels, '
        'pour chaque format fixé $m,T\\ge2$, $0<r<m$, avec coefficient et '
        'seuil dépendant du format. La référence constante par couche et '
        'l\'arrondi proche sont prouvés dans la branche régulière; le cas '
        'matriciel exceptionnel a un écart nul. Les constantes historiques '
        'EC.1 et le seuil original de FCL-071, la limite exacte de l\'écart '
        'entier, le causal IG, NP53.3--6, le degré minimal du témoin, la '
        'hauteur, le rayon, Presburger et l\'antériorité restent ouverts.')
    source = replace_once(source, old_frontier, new_frontier)
    return source


def main():
    assert sys.argv[1:] in ([], [KEY])
    g032 = frozen_baseline()
    report = accepted_report(g032)
    previous = OLD.read_text()
    source = render(previous, report, g032)
    assert protected_parts(source) == protected_parts(previous)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(names) == len(set(names)) and set(names) == old_names | set(NEW_NAMES)
    assert set(names) <= set(report['axiom_audit'])
    assert r'\path{validation_033}' in source
    assert 'FCL-071/072 restent ouverts' not in source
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
              'lean_validation': str(REPORT.relative_to(REPO)),
              'lean_validation_sha256': sha(REPORT),
              'status': 'CERTIFICATE_SYNCHRONIZED',
              'lean_names': len(names),
              'mathematical_statements': 14, 'proofs': 13,
              'bibliographic_entries': 15}
    (folder / 'preparation.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
