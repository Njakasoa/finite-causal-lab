#!/usr/bin/env python3
"""Render v0.7 reproducibly from frozen v0.6 and, when accepted, G031.

``--draft`` creates a clearly provisional local source before G031 exists.
``validation_031`` requires the accepted Lean report. This script never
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
OLD = REPO / 'manuscripts/degree_six/main_v0_6.tex'
TARGET = OLD.with_name('main_v0_7.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_gh_sync_20261013/verification.json'
G030 = REPO / 'experiments/lean_global_20261012/validation_030/verification.json'
KEY = 'validation_031'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

NEW_NAMES = (
    'DegreeSix.GeneralTensor.positive_maximizer_weighted_margins',
    'DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_between_margins',
    'DegreeSix.GeneralTensor.exists_row_high_groups',
    'DegreeSix.GeneralTensor.zero_chord_defect_forces_support',
    'DegreeSix.GeneralTensor.all_relaxed_minimizers_scalar_structure',
    'DegreeSix.GeneralTensor.finite_gh_minimizer_margin_rigidity',
    'DegreeSix.GeneralTensor.row_two_layer_degrees_of_stationary',
    'DegreeSix.GeneralTensor.finite_gh_row_layer_certificate',
    'DegreeSix.GeneralTensor.finite_gh_all_relaxed_minimizers_iff',
)
REQUIRED_NEW_SOURCES = (
    'formal/degree_six/DegreeSix/GeneralGHMinimizersAudit.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHBounds.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHMarginRigidity.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHMinimizerEquality.lean',
    'formal/degree_six/DegreeSix/GeneralTensorGHMinimizers.lean',
    'formal/degree_six/DegreeSix/GeneralTensorPositiveStationarity.lean',
    'formal/degree_six/DegreeSix/GeneralTensorRowLayerCertificate.lean',
    'formal/degree_six/DegreeSix/GeneralTensorRowLayers.lean',
    'formal/degree_six/DegreeSix/GeneralTensorStrictChord.lean',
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
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_6_GENERAL_GH_SYNC'
    assert old_ver['previous_v0_2_through_v0_5_preserved'] is True
    assert old_ver['lean_validation'] == str(G030.relative_to(REPO))
    assert sha(G030) == old_ver['lean_validation_sha256']
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    assert sha(OLD) == old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))]
    old_pdf = OLD.with_suffix('.pdf')
    assert sha(old_pdf) == old_ver['artifacts_sha256'][str(old_pdf.relative_to(REPO))]
    g030 = json.loads(G030.read_text())
    assert g030['status'] == 'PASS_LEAN_GENERAL_GH_RELAXED_MINIMUM'
    assert len(g030['builds']) == 331
    assert len(g030['source_sha256']) == 526
    return g030


def accepted_report(key, g030):
    assert key == KEY
    report = json.loads(REPORT.read_text())
    assert report['status'] == 'PASS_LEAN_GENERAL_GH_ALL_MINIMIZERS'
    assert report['manuscript_versions_0_2_through_0_6_preserved'] is True
    assert report['prior_validation'] == str(G030.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G030)
    assert len(report['builds']) == 340
    assert len(report['source_sha256']) >= 526
    assert report['preserved_compiled_modules'] == 331
    assert report['freshly_recompiled_modules'] == 9
    assert report['audited_declarations'] == len(report['axiom_audit']) == 2162
    assert report['new_audited_declarations'] == 57
    assert len(report['generation']) == 38
    assert len(report['dependencies']) == 9
    assert set(g030['builds']) <= set(report['builds'])
    for name, old_build in g030['builds'].items():
        new_build = report['builds'][name]
        assert new_build['returncode'] == old_build['returncode'] == 0, name
        assert new_build['olean_sha256'] == old_build['olean_sha256'], name
        assert new_build['log_sha256'] == old_build['log_sha256'], name
        assert new_build['preserved_from'] == str(G030.relative_to(REPO)), name
        assert new_build['preserved_report_sha256'] == sha(G030), name
    for name, axioms in g030['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g030['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for relative in REQUIRED_NEW_SOURCES:
        assert report['source_sha256'].get(relative) == sha(REPO / relative), relative
    assert report['source_preservation']
    assert report['allowed_logical_axioms'] == g030['allowed_logical_axioms']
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


def render(source, report, key, g030):
    validated = report is not None
    tag = 'G031' if validated else 'G031 (en attente)'
    source = replace_once(source, 'Version de travail locale 0.6-local',
                          'Version de travail locale 0.7-local')
    status = (
        'Cette version 0.7-local conserve intégralement les quatorze énoncés, '
        'treize preuves et quinze références de 0.6. Dans la relaxation '
        'tensorielle GH.1 à cellules réelles non négatives et marges entières, '
        'FCL-061 est désormais formalisé dans les deux sens pour '
        '$m,T\\ge2$, $q\\ge1$, $0<r<m$: tous les minimiseurs ont, dans '
        'leurs coordonnées originales, les marges $q/q+1$, le support sur '
        'deux couches, leurs masses et leurs quatre degrés GH; ces conditions '
        'suffisent aussi. L\'équilibre, le support, la symétrie et la '
        'connexité ne sont pas supposés au départ. Les cas $b=0$, $k=0$ '
        'et $k=T-1$ sont inclus, ainsi que les bornes strictes '
        '$q<\\lambda<q+1$ et la stationnarité dérivée du vrai maximum '
        'sur toutes les coordonnées positives. PB FCL-140 reste clos '
        'seulement dans la portée G028 éventuellement CP et asymptotique. '
        'GH.5 entier/FCL-062, FCL-071/072, le causal IG général, '
        'NP53.3--6, la réalisation du degré minimal du témoin et les '
        'questions de hauteur, rayon, Presburger et antériorité restent ouverts. ' +
        ('Le certificat global G031 accepté est détaillé à la section~\\ref{sec:lean}. '
         if validated else
         'G031 est encore attendu; seules les compilations individuelles GH '
         'sont revendiquées à ce stade. ') +
        'Aucune publication ni antériorité nouvelle n\'est revendiquée.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)

    old_first = source[source.index('Le certificat accepté le plus récent est G030:'):
        source.index('\n', source.index('Le certificat accepté le plus récent est G030:'))]
    if validated:
        fresh = len(report['builds']) - len(g030['builds'])
        first = (
            f'Le certificat accepté le plus récent est {tag}: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouvelles déclarations depuis G030. '
            f'Les ${len(g030["builds"])}$ modules et '
            f'${len(g030["source_sha256"])}$ entrées gelées de G030 sont conservés; '
            f'les ${fresh}$ nouveaux modules sont fraîchement recompilés. '
            f'Les ${len(report["generation"])}$ commandes de génération et '
            f'${len(report["dependencies"])}$ dépendances sont contrôlées. '
            'Le rapport accepté contient les empreintes et axiomes des '
            'déclarations; les anciens modules ne sont pas présentés comme '
            'intégralement recompilés.')
    else:
        first = (
            'Le certificat global le plus récent reste G030, avec le vrai '
            'minimum relaxé GH.1. Les modules de classification ont des '
            'compilations locales archivées; leur intégration dans G031 '
            'est attendue. Aucun compte de modules ou de déclarations G031 '
            'n\'est présumé.')
    source = replace_once(source, old_first, first)

    row_label = 'G031.' if validated else 'À valider.'
    row = r'''\\[1ex]
FCL-061, GH.1 pour $m,T\ge2$, $q\ge1$, $0<r<m$: classification si et seulement si de tous les minimiseurs réels à marges entières. Groupes hauts indépendants par mode, marges $q/q+1$, support $k/k+1$, masses $a,b$ et quatre degrés de couche sont déduits, puis suffisent; $q<\lambda<q+1$, stationnarité positive sur chaque coordonnée. Cas $b=0$, $k=0$, $k=T-1$ inclus; GH.5 entier ouvert.
&
\path{DegreeSix.GeneralTensor.positive_maximizer_weighted_margins}\par
\path{DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_between_margins}\par
\path{DegreeSix.GeneralTensor.exists_row_high_groups}\par
\path{DegreeSix.GeneralTensor.zero_chord_defect_forces_support}\par
\path{DegreeSix.GeneralTensor.all_relaxed_minimizers_scalar_structure}\par
\path{DegreeSix.GeneralTensor.finite_gh_minimizer_margin_rigidity}\par
\path{DegreeSix.GeneralTensor.row_two_layer_degrees_of_stationary}\par
\path{DegreeSix.GeneralTensor.finite_gh_row_layer_certificate}\par
\path{DegreeSix.GeneralTensor.finite_gh_all_relaxed_minimizers_iff}
&
''' + row_label + '\n'
    anchor = 'G030.\n' + r'\\[1ex]' + '\nFCL-083:'
    source = replace_once(source, anchor,
                          'G030.\n' + row + r'\\[1ex]' + '\nFCL-083:')
    if validated:
        source = replace_once(source,
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028, G029 et G030 renvoient',
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028, G029, G030 et G031 renvoient')
        source = replace_once(source,
            r'\path{validation_029} et \path{validation_030}, sous',
            r'\path{validation_029}, \path{validation_030} et \path{validation_031}, sous')
    explanation = (
        'FCL-061 caractérise tous les minimiseurs de la relaxation GH.1 '
        'à cellules réelles non négatives et marges naturelles. À partir '
        'd\'un minimiseur arbitraire, la sélection des groupes hauts se '
        'fait indépendamment dans chaque mode; l\'égalité dans la borne '
        'scalaire force leurs sommes et le support $k/k+1$. Les bornes '
        'strictes $q<\\lambda<q+1$ et l\'intégralité des marges imposent '
        '$q/q+1$ individuellement. La variation de la vraie norme en '
        'chaque coordonnée d\'un maximiseur positif puis le double '
        'comptage donnent les quatre degrés. Le certificat réciproque '
        'prouve la vraie minimalité globale, même si $b=0$ ou $k=0$. '
        'Cette équivalence ne détermine ni la réalisation entière GH.5 '
        'ni le succès causal général.')
    start = source.index('Pour la version générale GH.1,')
    end = source.index('\n\nLa clé ALG001', start)
    source = source[:start] + explanation + source[end:]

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
    start = frontier.index('Pour GH.1,')
    end = frontier.index('Les contre-exemples historiques', start)
    frontier = (
        frontier[:start] +
        'Pour GH.1, le vrai minimum relaxé, la racine GH.4, l\'unique '
        'maximum scalaire positif, les bornes strictes '
        '$q<\\lambda<q+1$, la stationnarité positive de toutes les '
        'coordonnées et la classification réciproque FCL-061 de tous '
        'les minimiseurs réels à marges entières sont compilés pour '
        '$m,T\\ge2$, $q\\ge1$, $0<r<m$, y compris $b=0$, $k=0$ et '
        '$k=T-1$. Les groupes hauts sont propres à chaque mode; ni '
        'balance, ni support, ni symétrie, ni connexité ne sont supposés '
        'pour un minimiseur initial. PB FCL-140 est clos seulement dans '
        'la portée G028 éventuellement CP et asymptotique. GH.5 entier '
        '(FCL-062), FCL-071/072, le causal IG général, NP53.3--6, le '
        'degré minimal du témoin, la hauteur, le rayon, Presburger et '
        'l\'antériorité restent ouverts. ' + frontier[end:])
    source = replace_next_line(source,
        r'\subsection{Frontière de la formalisation et antériorité}', frontier)
    source = replace_once(source,
        'La classification de tous les minimiseurs, les limites de l\'écart '
        'entier et les résultats opérationnels généraux hors D6 restent ouverts. '
        'Les exigences pondérées et le rattrapage historique restent ouverts.',
        'La classification des optima PB généraux à petit $q$, les limites '
        'de l\'écart entier et les résultats opérationnels généraux hors D6 '
        'restent ouverts. Les exigences pondérées et le rattrapage historique '
        'restent ouverts.')
    return source


def main():
    args = sys.argv[1:]
    assert args in (['--draft'], [KEY])
    g030 = frozen_baseline()
    report = None if args == ['--draft'] else accepted_report(KEY, g030)
    previous = OLD.read_text()
    source = render(previous, report, KEY, g030)
    assert protected_parts(source) == protected_parts(previous)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(names) == len(set(names)) and set(names) == old_names | set(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
        assert 'G031 (en attente)' not in source and 'À valider.' not in source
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
              'status': 'CERTIFICATE_SYNCHRONIZED' if report else 'DRAFT_AWAITING_G031',
              'lean_names': len(names),
              'mathematical_statements': 14, 'proofs': 13,
              'bibliographic_entries': 15}
    (folder / 'preparation.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
