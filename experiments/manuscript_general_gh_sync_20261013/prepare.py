#!/usr/bin/env python3
"""Render v0.6 reproducibly from frozen v0.5 and, when accepted, G030.

``--draft`` creates a clearly provisional local source before G030 exists.
``validation_030`` requires the accepted Lean report. This script never
compiles or publishes a PDF and never edits any earlier manuscript version.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_5.tex'
TARGET = OLD.with_name('main_v0_6.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_followthrough_sync_20261013/verification.json'
G029 = REPO / 'experiments/lean_global_20261012/validation_029/verification.json'
KEY = 'validation_030'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

NEW_NAMES = (
    'DegreeSix.GeneralTensor.finite_gh_cp_reference',
    'DegreeSix.GeneralTensor.integral_margins_scalar_lower',
    'DegreeSix.GeneralTensor.gh_root_exists_gt_one',
    'DegreeSix.GeneralTensor.gh_root_unique_positive',
    'DegreeSix.GeneralTensor.gh_scalar_maximizer_stationary',
    'DegreeSix.GeneralTensor.gh_scalar_unique_maximizer',
    'DegreeSix.GeneralTensor.finite_gh_unique_scalar_maximizer',
    'DegreeSix.GeneralTensor.finite_gh_relaxed_minimum',
    'DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup',
    'DegreeSix.GeneralTensor.relaxed_minimum_attained',
    'DegreeSix.GeneralTensor.balanced_relaxed_minimum_attained',
)
REQUIRED_NEW_SOURCES = (
    'formal/degree_six/DegreeSix/GeneralTensorGHRoot.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHMasses.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHFiniteMasses.lean',
    'formal/degree_six/DegreeSix/GeneralTensorScalarLower.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHMinimum.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHScalarMaximum.lean',
    'formal/degree_six/DegreeSix/GeneralTensorRelaxedDomain.lean',
    'formal/degree_six/DegreeSix/GeneralTensorMarginBalancing.lean',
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
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_5_FOLLOWTHROUGH_SYNC'
    assert old_ver['lean_validation'] == str(G029.relative_to(REPO))
    assert sha(G029) == old_ver['lean_validation_sha256']
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    assert sha(OLD) == old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))]
    old_pdf = OLD.with_suffix('.pdf')
    assert sha(old_pdf) == old_ver['artifacts_sha256'][str(old_pdf.relative_to(REPO))]
    g029 = json.loads(G029.read_text())
    assert g029['status'].startswith('PASS_LEAN_')
    return g029


def accepted_report(key, g029):
    assert key == KEY
    report = json.loads(REPORT.read_text())
    assert report['status'].startswith('PASS_LEAN_'), report['status']
    assert report['prior_validation'] == str(G029.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G029)
    assert len(report['builds']) > len(g029['builds'])
    assert set(g029['builds']) <= set(report['builds'])
    assert report['preserved_compiled_modules'] >= len(g029['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(g029['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == (
        report['audited_declarations'] - g029['audited_declarations'])
    for name, axioms in g029['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g029['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for relative in REQUIRED_NEW_SOURCES:
        assert report['source_sha256'].get(relative) == sha(REPO / relative), relative
    assert report['source_preservation']
    assert report['allowed_logical_axioms'] == g029['allowed_logical_axioms']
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


def render(source, report, key, g029):
    validated = report is not None
    tag = 'G030' if validated else 'G030 (en attente)'
    source = replace_once(source, 'Version de travail locale 0.5-local',
                          'Version de travail locale 0.6-local')
    status = (
        'Cette version 0.6-local conserve intégralement les quatorze énoncés, '
        'treize preuves et quinze références de 0.5. Les résultats D6, PB '
        'général et NP53.1 conservent leurs hypothèses et certificats. Pour '
        'GH.1, la formalisation établit le vrai minimum de la relaxation à '
        'marges entières sur tous les paramètres $m,T\\ge2$, $0<r<m$ et '
        '$q\\ge1$, à partir d\'un candidat CP, d\'une borne contre chaque '
        'concurrent et d\'une racine positive de GH.4. Le quotient scalaire '
        'a un unique maximiseur positif; la masse supérieure nulle est '
        'incluse. La classification de tous les minimiseurs, GH.5 '
        'entier, FCL-071/072 et le causal IG général restent ouverts. Les '
        'obligations NP53.3--6, dont la hauteur rationnelle, les rayons '
        'entiers et Presburger, ne sont pas closes. ' +
        ('Le certificat global G030 accepté est détaillé à la section~\\ref{sec:lean}. '
         if validated else
         'G030 est encore attendu; seules les compilations individuelles GH '
         'sont revendiquées à ce stade. ') +
        'Aucune publication ni antériorité nouvelle n\'est revendiquée.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)

    old_first = source[source.index('Le certificat accepté le plus récent est G029:'):
        source.index('\n', source.index('Le certificat accepté le plus récent est G029:'))]
    if validated:
        fresh = len(report['builds']) - len(g029['builds'])
        first = (
            f'Le certificat accepté le plus récent est {tag}: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouvelles déclarations depuis G029. '
            f'Les ${len(g029["builds"])}$ modules et '
            f'${len(g029["source_sha256"])}$ entrées gelées de G029 sont conservés; '
            f'les ${fresh}$ nouveaux modules sont fraîchement recompilés. '
            'Le rapport accepté contient les empreintes et les axiomes de '
            'chaque déclaration; les anciennes sources ne sont pas présentées '
            'comme intégralement recompilées.')
    else:
        first = (
            'Le certificat global le plus récent reste G029, avec ses '
            'résultats D6, PB général et NP53.1. Les nouveaux modules GH ont '
            'des compilations locales archivées; leur intégration dans G030 '
            'est attendue. Aucun compte de modules ou de déclarations G030 '
            'n\'est présumé.')
    source = replace_once(source, old_first, first)

    row_label = 'G030.' if validated else 'À valider.'
    row = r'''\\[1ex]
GH.1 général pour $m,T\ge2$, $0<r<m$, $q\ge1$: $n=mq+r$, $H=r(q+1)$, $k=\lfloor TH/n\rfloor$, $b=TH\bmod n$, $a=n-b$, y compris $b=0$. Racine GH.4 et unique maximum scalaire positif, témoin CP à marges $q/q+1$, borne contre tout tenseur réel non négatif à marges entières, vrai minimum relaxé et supremum scalaire; GH.5 entier reste ouvert.
&
\path{DegreeSix.GeneralTensor.finite_gh_cp_reference}\par
\path{DegreeSix.GeneralTensor.integral_margins_scalar_lower}\par
\path{DegreeSix.GeneralTensor.gh_root_exists_gt_one}\par
\path{DegreeSix.GeneralTensor.gh_root_unique_positive}\par
\path{DegreeSix.GeneralTensor.gh_scalar_maximizer_stationary}\par
\path{DegreeSix.GeneralTensor.gh_scalar_unique_maximizer}\par
\path{DegreeSix.GeneralTensor.finite_gh_unique_scalar_maximizer}\par
\path{DegreeSix.GeneralTensor.finite_gh_relaxed_minimum}\par
\path{DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_eq_scalar_sup}\par
\path{DegreeSix.GeneralTensor.relaxed_minimum_attained}\par
\path{DegreeSix.GeneralTensor.balanced_relaxed_minimum_attained}
&
''' + row_label + '\n'
    anchor = (r'\path{DegreeSix.GeneralTensor.exists_gh_reference_norm}' +
              '\n&\nG029.\n')
    source = replace_once(source, anchor, anchor + row)
    if validated:
        source = replace_once(source,
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028 et G029 renvoient',
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028, G029 et G030 renvoient')
        source = replace_once(source,
            r'\path{validation_028} et \path{validation_029}, sous',
            r'\path{validation_028}, \path{validation_029} et \path{validation_030}, sous')
    explanation = (
        'Pour la version générale GH.1, $n=mq+r$ et $H=r(q+1)$ fixent '
        '$k=\\lfloor TH/n\\rfloor$, $b=TH\\bmod n$ et $a=n-b$. La couche '
        'supérieure peut avoir masse nulle. Pour tout $q\\ge1$, le témoin '
        'CP normalisé a les marges $q$ ou $q+1$, la racine GH.4 est '
        'strictement supérieure à $1$, et sa vraie norme est le quotient '
        'scalaire. Le maximum du quotient sur $z>0$ est unique, par la '
        'dérivée réelle et l\'unicité de la racine positive de GH.4. '
        'Une sélection indépendante de $r$ marges de somme au moins '
        '$r(q+1)$ dans chaque mode fournit une borne pour tous les tenseurs réels '
        'non négatifs à marges entières. Ainsi le minimum relaxé égale le '
        'supremum scalaire positif. Cette assertion n\'est pas le minimum '
        'sur les seuls tenseurs à cellules entières et ne classe pas tous '
        'les minimiseurs.')
    source = replace_once(source,
        r'\end{longtable}' + '\n}\n\nLa clé ALG001',
        r'\end{longtable}' + '\n}\n\n' + explanation + '\n\nLa clé ALG001')

    frontier = (
        'Le noyau conditionnel du théorème~\\ref{thm:field} est compilé: '
        'sur tout profil D6 éventuellement CP de la classe et tout couplage '
        'faisable dont l\'énergie est exactement $E_*$, le corps des $4096$ '
        'cellules spatiales contient $\\Q(E_*)$; une cellule est irrationnelle, '
        'et l\'algébricité de toutes les cellules entraîne une dimension '
        'multiple de six. L\'égalité énergétique et la faisabilité restent '
        'des hypothèses de cette signature. La séparation uniforme '
        '$\\kappa/\\operatorname{den}(x)^6$ est prouvée avec une constante '
        'existentielle positive. La séparation à l\'échelle $N^{-270}$ '
        'suppose encore $\\operatorname{den}(x)\\le2025(4N)^{45}$; '
        'sa preuve pour les vraies énergies de couplage et la constante '
        'explicite du théorème~\\ref{thm:height} restent ouvertes. La '
        'rigidité affine formalisée n\'établit ni le liminf strict du '
        'théorème~\\ref{thm:ray}, ni l\'absence semilinéaire du '
        'théorème~\\ref{thm:presburger}. Pour GH.1, le minimum véritable '
        'sur les tenseurs réels non négatifs à marges entières, l\'existence '
        'de la racine GH.4, l\'unicité du maximum scalaire positif et '
        'l\'égalité au supremum scalaire sont formalisés '
        'pour $m,T\\ge2$, $0<r<m$ et tout $q\\ge1$. La classification de '
        'tous les minimiseurs, GH.5 sur les tenseurs entiers, FCL-071/072, '
        'le causal IG général et NP53.3--6 restent ouverts. Les '
        'contre-exemples historiques FCL-083 et FCL-135 sont formalisés '
        'dans leurs signatures de couplage et de profil CP, sans nouvelle '
        'conclusion de minimum opérationnel.')
    source = replace_next_line(source,
        r'\subsection{Frontière de la formalisation et antériorité}', frontier)
    source = replace_once(source,
        'Les résultats spectraux et opérationnels généraux hors D6, les exigences '
        'pondérées et le rattrapage historique restent ouverts.',
        'La classification de tous les minimiseurs, les limites de l\'écart '
        'entier et les résultats opérationnels généraux hors D6 restent ouverts. '
        'Les exigences pondérées et le rattrapage historique restent ouverts.')
    return source


def main():
    args = sys.argv[1:]
    assert args in (['--draft'], [KEY])
    g029 = frozen_baseline()
    report = None if args == ['--draft'] else accepted_report(KEY, g029)
    previous = OLD.read_text()
    source = render(previous, report, KEY, g029)
    assert protected_parts(source) == protected_parts(previous)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(names) == len(set(names)) and set(names) == old_names | set(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
        assert 'G030 (en attente)' not in source and 'À valider.' not in source
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    TARGET.write_text(source)
    print(json.dumps({'source': str(TARGET.relative_to(REPO)),
                      'source_sha256': sha(TARGET),
                      'status': 'CERTIFICATE_SYNCHRONIZED' if report else 'DRAFT_AWAITING_G030',
                      'lean_names': len(names),
                      'mathematical_statements': 14, 'proofs': 13,
                      'bibliographic_entries': 15}, ensure_ascii=False))


if __name__ == '__main__':
    main()
