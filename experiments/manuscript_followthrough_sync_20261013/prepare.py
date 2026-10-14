#!/usr/bin/env python3
"""Derive v0.5 from frozen v0.4; certify G029 only when its audit exists.

Run ``prepare.py --draft`` before G029 to create an explicitly provisional
source. Run ``prepare.py validation_029`` after the accepted Lean certificate
exists to replace it with the final synchronized source. No PDF is built here.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_4.tex'
TARGET = OLD.with_name('main_v0_5.tex')
G028 = REPO / 'experiments/lean_global_20261012/validation_028/verification.json'
V04 = REPO / 'experiments/manuscript_pb_return_sync_20261013/verification.json'
SCOPE = REPO / 'experiments/lean_general_followthrough_20261013/scope.json'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

NEW_NAMES = (
    'DegreeSix.Arithmetic.eventual_cp_optimal_spatial_field',
    'DegreeSix.Arithmetic.pencil_energy_uniform_rational_separation',
    'DegreeSix.Arithmetic.pencil_energy_height_separation',
    'DegreeSix.Tensor.near_affine_ray_fixed_structure',
    'DegreeSix.GeneralTensor.probability_sup_eq_norm',
    'DegreeSix.GeneralTensor.exists_gh_reference_norm',
    'DegreeSix.HistoricalVarianceCounterexample.integer_variance_lower',
    'DegreeSix.HistoricalVarianceCounterexample.energy_exact',
    'DegreeSix.HistoricalOrbitalCounterexample.profile_eventually_feasible_mod_42',
    'DegreeSix.HistoricalOrbitalCounterexample.no_cp_minimal_profile_in_orbitope_mod_42',
)


def replace_once(source, old, new):
    assert source.count(old) == 1, old[:100]
    return source.replace(old, new, 1)


def replace_next_line(source, marker, replacement):
    assert source.count(marker) == 1, marker
    start = source.index(marker) + len(marker)
    assert source[start] == '\n'
    end = source.index('\n', start + 1)
    return source[:start + 1] + replacement + source[end:]


def frozen_baseline():
    old_ver = json.loads(V04.read_text())
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_4_PB_SYNC'
    assert sha(OLD) == old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))]
    old_pdf = OLD.with_suffix('.pdf')
    assert sha(old_pdf) == old_ver['artifacts_sha256'][str(old_pdf.relative_to(REPO))]
    base = json.loads((REPO / 'experiments/lean_global_20261012/general_pb_return_baseline.json').read_text())
    assert all(sha(REPO / p) == h for p, h in base['preserved_manuscript_artifacts'].items())
    g028 = json.loads(G028.read_text())
    assert g028['status'].startswith('PASS_LEAN_')
    return g028


def accepted_report(key, g028):
    assert re.fullmatch(r'validation_\d{3}', key), key
    path = REPO / 'experiments/lean_global_20261012' / key / 'verification.json'
    report = json.loads(path.read_text())
    assert report['status'].startswith('PASS_LEAN_'), report['status']
    assert report['general_pb_claim_fcl140_closed']
    assert len(report['builds']) > len(g028['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == (
        report['audited_declarations'] - g028['audited_declarations'])
    assert set(g028['axiom_audit']) <= set(report['axiom_audit'])
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    scope = json.loads(SCOPE.read_text())
    assert scope['status'] == 'REVIEWED_GENERAL_FOLLOWTHROUGH'
    assert scope['np53_1']['theorem'] == NEW_NAMES[0]
    for relative, digest in scope['reviewed_source_sha256'].items():
        assert sha(REPO / relative) == digest, relative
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


def render(source, report, key, g028):
    validated = report is not None
    tag = 'G' + key.split('_')[1] if validated else 'G029 (en attente)'
    source = replace_once(source, 'Version de travail locale 0.4-local',
                          'Version de travail locale 0.5-local')
    status = (
        'Cette version 0.5-local conserve intégralement les quatorze énoncés, '
        'treize preuves et quinze références de 0.4. Le noyau D6 et le retour '
        'PB général restent ceux des certificats acceptés précédents. Le '
        'raccord NP53.1 pour un profil éventuellement CP et un couplage '
        'optimal faisable est compilé sous ses hypothèses explicites; la vraie '
        'norme générale et deux contre-exemples historiques ont aussi des '
        'certificats Lean distincts. La racine stationnaire positive et la '
        'réduction du minimum général restent ouvertes, ainsi que FCL-071/072. '
        'La hauteur des énergies rationnelles, le liminf strict des rayons '
        'entiers et les conséquences Presburger ne sont pas clos par ces '
        'certificats. ' +
        (f'Le certificat global {tag} est accepté et détaillé à la section~\\ref{{sec:lean}}. '
         if validated else
         'La validation globale G029 est encore attendue; seules les compilations '
         'individuelles des nouveaux modules sont revendiquées ici. ') +
        'Aucune publication ni antériorité nouvelle n\'est revendiquée.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)
    field = (
        'Le noyau conditionnel du théorème~\\ref{thm:field} est désormais '
        'formalisé pour tout profil réellement CP éventuel et tout couplage '
        'faisable dont l\'énergie égale explicitement $E_*$. Lean prouve '
        '$\\Q(E_*)\\subseteq\\Q(B_e:e\\in[16]^3)$, l\'irrationalité d\'au moins '
        'une des $4096$ cellules spatiales et, si toutes sont algébriques, '
        'la divisibilité du degré du corps par six. Cette nécessité universelle '
        'est formalisée sous ces hypothèses; la réalisation du degré minimal '
        'par un témoin particulier reste ouverte dans ce module.')
    source = replace_next_line(source,
        r'\paragraph{Statut formel de la conséquence suivante.}', field)
    arithmetic = (
        'Les théorèmes~\\ref{thm:ray} et~\\ref{thm:height} restent '
        'analytiques dans leur signature complète. Lean prouve la structure '
        'd\'un rayon affine sous l\'hypothèse explicite de proximité et '
        'l\'identité cellule par cellule, ainsi qu\'une séparation de $E_*$ '
        'de tout rationnel à l\'échelle du dénominateur réduit puissance $-6$. '
        'La conséquence en $N^{-270}$ suppose encore '
        '$\\operatorname{den}(x)\\le2025(4N)^{45}$; cette borne de hauteur '
        'pour les véritables énergies finies n\'est pas démontrée ici. '
        'Le liminf strict et le corollaire Presburger restent ouverts en Lean.')
    source = replace_next_line(source,
        r'\paragraph{Statut formel des obstructions arithmétiques.}', arithmetic)
    source = replace_once(source,
        'La version 0.3-local ajoute la carte formelle suivante, sans attribuer à ces contrôles finis la portée des théorèmes Lean.',
        'Les versions 0.3-local et 0.4-local ont ajouté une carte formelle; 0.5-local la prolonge sous des hypothèses explicitement indiquées, sans attribuer aux contrôles finis la portée des théorèmes Lean.')
    previous_first = source[source.index('Le certificat accepté le plus récent est G028:'):
        source.index('\n', source.index('Le certificat accepté le plus récent est G028:'))]
    if validated:
        fresh = len(report['builds']) - len(g028['builds'])
        assert report.get('freshly_recompiled_modules', fresh) == fresh
        first = (
            f'Le certificat accepté le plus récent est {tag}: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouveaux théorèmes. '
            f'Les ${len(g028["builds"])}$ modules et '
            f'${len(g028["source_sha256"])}$ entrées gelées de G028 sont conservés; '
            f'les ${fresh}$ nouveaux modules sont fraîchement recompilés. '
            'Cette extension conserve le minimum PB général et ajoute '
            'exactement les portées conditionnelles précisées dans la table '
            'ci-dessous. Le rapport accepté contient les empreintes et '
            'l\'audit de chaque déclaration; les anciennes sources ne sont '
            'pas présentées comme intégralement recompilées.')
    else:
        first = (
            'Le dernier certificat global accepté reste G028. Son périmètre '
            'PB général est conservé. Les nouveaux modules ont des '
            'compilations locales sans diagnostic et des revues séparées; '
            'leur intégration au certificat global G029 est attendue. '
            'Aucun compte de modules ou de déclarations G029 n\'est présumé.')
    source = replace_once(source, previous_first, first)
    table_label = tag + '.' if validated else 'À valider.'
    rows = r'''\\[1ex]
Corps des $4096$ cellules spatiales d'un couplage D6 optimal: inclusion de $\\Q(E_*)$, cellule irrationnelle, divisibilité du degré sous algébricité de toutes les cellules; CP éventuel et égalité énergétique explicites.
&
\\path{DegreeSix.Arithmetic.eventual_cp_optimal_spatial_field}
&
''' + table_label + r'''
\\[1ex]
Séparation uniforme de degré six en dénominateur réduit; borne en $N^{-270}$ sous hauteur explicite. Rigidité d'un rayon de tenseurs naturels sous hypothèse d'affinité cellule par cellule; liminf strict non conclu.
&
\\path{DegreeSix.Arithmetic.pencil_energy_uniform_rational_separation}\\par
\\path{DegreeSix.Arithmetic.pencil_energy_height_separation}\\par
\\path{DegreeSix.Tensor.near_affine_ray_fixed_structure}
&
''' + table_label + r'''
\\[1ex]
Norme GH sur des modes indépendants et simplexes fermés; témoin réel obtenu de tenseurs CP naturels divisés par $S=T\\ell r$. L'égalité spectrale suppose une racine positive de GH.4; FCL-071/072 restent ouverts.
&
\\path{DegreeSix.GeneralTensor.probability_sup_eq_norm}\\par
\\path{DegreeSix.GeneralTensor.exists_gh_reference_norm}
&
''' + table_label + r'''
\\[1ex]
FCL-083: variance entière minimale pour toute loi finie de moyenne $6/5$, mais vrai supremum variationnel du couplage à $18$ cellules strictement supérieur au test de Rayleigh.
&
\\path{DegreeSix.HistoricalVarianceCounterexample.integer_variance_lower}\\par
\\path{DegreeSix.HistoricalVarianceCounterexample.energy_exact}
&
''' + table_label + r'''
\\[1ex]
FCL-135: témoin équilibré CP éventuel pour $q\\equiv29\\pmod{42}$, de norme $N_0+2$; aucun profil CP de norme $N_0$ de cette classe n'appartient à son orbitope complet.
&
\\path{DegreeSix.HistoricalOrbitalCounterexample.profile_eventually_feasible_mod_42}\\par
\\path{DegreeSix.HistoricalOrbitalCounterexample.no_cp_minimal_profile_in_orbitope_mod_42}
&
''' + table_label + '\n'
    for command in ('path', 'Q', 'par', 'ell', 'equiv', 'pmod'):
        rows = rows.replace('\\\\' + command, '\\' + command)
    table_start = source.index(r'\begin{longtable}', source.index(r'\subsection{Compagnon Lean accepté'))
    table_end = source.index(r'\end{longtable}', table_start)
    source = source[:table_end] + rows + source[table_end:]
    if validated:
        source = replace_once(source,
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026 et G028 renvoient',
            'Les clés G003, G009, G017, G022, G023, G024, G025, G026, G028 et ' + tag + ' renvoient')
        source = replace_once(source,
            r'\path{validation_025}, \path{validation_026} et \path{validation_028}, sous',
            r'\path{validation_025}, \path{validation_026}, \path{validation_028} et \path{' + key + '}, sous')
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
        'suppose encore la borne $\\operatorname{den}(x)\\le2025(4N)^{45}$; '
        'sa preuve pour les vraies énergies de couplage et la constante '
        'explicite du théorème~\\ref{thm:height} restent ouvertes. '
        'La rigidité affine formalisée n\'établit ni le liminf strict du '
        'théorème~\\ref{thm:ray}, ni l\'absence semilinéaire du '
        'théorème~\\ref{thm:presburger}. Les résultats GH construisent un '
        'témoin de vraie norme sur modes indépendants sous stationnarité '
        'positive explicite; l\'existence de cette racine, la réduction du '
        'minimum relaxé général, FCL-071 et FCL-072 restent ouvertes. '
        'Les contre-exemples historiques FCL-083 et FCL-135 sont formalisés '
        'dans leurs signatures de couplage et de profil CP, sans nouvelle '
        'conclusion de minimum opérationnel.')
    source = replace_next_line(source,
        r'\subsection{Frontière de la formalisation et antériorité}', frontier)
    return source


def main():
    args = sys.argv[1:]
    assert len(args) == 1 and (args[0] == '--draft' or
                              re.fullmatch(r'validation_\d{3}', args[0]))
    g028 = frozen_baseline()
    report = None if args[0] == '--draft' else accepted_report(args[0], g028)
    previous = OLD.read_text()
    source = render(previous, report, args[0], g028)
    assert protected_parts(source) == protected_parts(previous)
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(names) == len(set(names)) and set(names) == old_names | set(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
        assert 'G029 (en attente)' not in source and 'À valider.' not in source
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    TARGET.write_text(source)
    print(json.dumps({'source': str(TARGET.relative_to(REPO)),
                      'source_sha256': sha(TARGET),
                      'status': 'CERTIFICATE_SYNCHRONIZED' if report else 'DRAFT_AWAITING_G029',
                      'lean_names': len(names),
                      'mathematical_statements': 14, 'proofs': 13,
                      'bibliographic_entries': 15}, ensure_ascii=False))


if __name__ == '__main__':
    main()
