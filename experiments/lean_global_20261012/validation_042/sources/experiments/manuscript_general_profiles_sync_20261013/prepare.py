#!/usr/bin/env python3
"""Reproduce local manuscript 0.10 from frozen 0.9 and accepted G034.

Only coverage prose and the Lean coverage table change. The fourteen
mathematical statements, thirteen proofs and fifteen references stay literal.
Each preparation attempt is archived; no older manuscript is rewritten.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_9.tex'
TARGET = OLD.with_name('main_v0_10.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_eventual_sync_20261013/verification.json'
ARCHIVED_VERIFICATION = SESSION / 'verification_attempt002.json'
ARCHIVED_VERIFICATION_SHA256 = '7349a67e1e48975adc7ba9a40f7666c3fa2efbe11bb41a6bfa58f2d121f81b06'
G033 = REPO / 'experiments/lean_global_20261012/validation_033/verification.json'
KEY = 'validation_034'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
sha = lambda path: hashlib.sha256(path.read_bytes()).hexdigest()

MODULES = (
    'GeneralTensorProfileResidualBound',
    'GeneralTensorLayerDegreeBound',
    'GeneralTensorCenteredProfileLattice',
    'GeneralTensorFiniteLayerProfiles',
    'GeneralTensorScalarParameters',
    'GeneralTensorScalarRootLimit',
    'GeneralTensorInversePowerBounds',
    'GeneralTensorIGRecovery',
)
NEW_NAMES = (
    'DegreeSix.GeneralTensor.tangent_residual_bound_from_inverse_cube',
    'DegreeSix.GeneralTensor.finite_gh_eventual_near_minimizer_layer_degree_bound',
    'DegreeSix.GeneralTensor.finite_gh_eventual_integer_minimizer_layer_profiles',
    'DegreeSix.GeneralTensor.centered_layer_deviation_eq_div',
    'DegreeSix.GeneralTensor.centered_layer_profile_family_finite',
    'DegreeSix.GeneralTensor.scalar_variance_pos',
    'DegreeSix.GeneralTensor.scalar_parameters_d6',
    'DegreeSix.GeneralTensor.finite_gh_positive_root_slope_limit',
    'DegreeSix.GeneralTensor.finite_gh_eventual_tensor_inverse_power_deficits',
    'DegreeSix.GeneralTensor.ig_recovery_full_residue_class',
)
VERSION_REPORTS = {
    3: 'manuscript_lean_sync_20261013',
    4: 'manuscript_pb_return_sync_20261013',
    5: 'manuscript_followthrough_sync_20261013',
    6: 'manuscript_general_gh_sync_20261013',
    7: 'manuscript_general_gh_minimizers_sync_20261013',
    8: 'manuscript_general_gh_integer_sync_20261013',
    9: 'manuscript_general_eventual_sync_20261013',
}
VERSION_02 = {
    'manuscripts/degree_six/main.tex':
        'dc6887f4039cf09717bef408256824a7448a8dd63c74e3f31f52385af5dba2dd',
    'manuscripts/degree_six/main.pdf':
        'fc20b411668baed787fb9f7f1685e5a433efdc2bb27287ee4cc767b8d06f3b12',
}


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
    assert sha(ARCHIVED_VERIFICATION) == ARCHIVED_VERIFICATION_SHA256
    old_ver = json.loads(OLD_VERIFICATION.read_text())
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_9_GENERAL_EVENTUAL_SYNC'
    assert old_ver['lean_validation'] == str(G033.relative_to(REPO))
    assert old_ver['lean_validation_sha256'] == sha(G033)
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    for relative, digest in VERSION_02.items():
        assert sha(REPO / relative) == digest, relative
    for version, folder in VERSION_REPORTS.items():
        verification = json.loads((REPO / 'experiments' / folder / 'verification.json').read_text())
        for extension in ('tex', 'pdf'):
            relative = f'manuscripts/degree_six/main_v0_{version}.{extension}'
            assert sha(REPO / relative) == verification['artifacts_sha256'][relative], relative
    g033 = json.loads(G033.read_text())
    assert g033['status'] == 'PASS_LEAN_GENERAL_EVENTUAL_INTEGER_STRUCTURE'
    assert len(g033['builds']) == 364
    assert len(g033['source_sha256']) == 638
    return g033


def accepted_report(g033):
    report = json.loads(REPORT.read_text())
    assert report['status'].startswith('PASS_LEAN_')
    assert report['prior_validation'] == str(G033.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G033)
    assert report['preserved_compiled_modules'] == len(g033['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(g033['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == len(report['axiom_audit']) - len(g033['axiom_audit'])
    assert report['allowed_logical_axioms'] == g033['allowed_logical_axioms']
    assert report['dependencies'] == g033['dependencies']
    assert report['source_preservation']
    assert report['novelty_established'] is False
    assert report['external_publication'] is False
    assert set(g033['builds']) <= set(report['builds'])
    for name, old_build in g033['builds'].items():
        new_build = report['builds'][name]
        assert old_build['returncode'] == new_build['returncode'] == 0, name
        assert old_build['olean_sha256'] == new_build['olean_sha256'], name
        assert old_build['log_sha256'] == new_build['log_sha256'], name
    for name, axioms in g033['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g033['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    for module in MODULES:
        name = f'DegreeSix.{module}'
        path = f'formal/degree_six/DegreeSix/{module}.lean'
        assert name in report['builds'], name
        assert report['builds'][name]['returncode'] == 0, name
        assert report['source_sha256'][path] == sha(REPO / path), path
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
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


def render(source, report, g033):
    source = replace_once(source, 'Version de travail locale 0.9-local',
                          'Version de travail locale 0.10-local')
    status = (
        'Cette version 0.10-local conserve littéralement les quatorze énoncés, '
        'treize preuves et quinze références de 0.9. La carte Lean G034 ajoute, '
        'pour chaque format fixé, une borne uniforme des degrés GH de chaque '
        'couche pour tous les minimiseurs entiers assez grands et une famille '
        'finie de profils centrés indépendante de $q$, non une famille finie '
        r'de tenseurs. Elle couvre aussi la limite $q(z_q-1)\to g/V$ pour les '
        'racines construites, $V>0$ et ses paramètres D6, les déficits '
        'tensoriels inverse-puissance et une récupération entière conditionnelle '
        'à une vraie graine et deux incréments. FCL-073 et FCL-075 restent '
        'partiels; les constantes historiques FCL-071, le pont causal général '
        'et l\'antériorité restent ouverts. Cette carte n\'ajoute aucun '
        'nouvel énoncé mathématique ni revendication de nouveauté ou de publication.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)

    first = (
        f'Le certificat accepté le plus récent est G034: il couvre '
        f'${len(report["builds"])}$ modules et '
        f'${report["audited_declarations"]}$ déclarations auditées, dont '
        f'${report["new_audited_declarations"]}$ nouvelles depuis G033. '
        f'Les ${len(g033["builds"])}$ modules et '
        f'${len(g033["source_sha256"])}$ entrées gelées de G033 sont conservés; '
        f'${report["freshly_recompiled_modules"]}$ nouveaux modules '
        f'sont fraîchement recompilés. Les ${len(report["generation"])}$ '
        f'commandes de génération et ${len(report["dependencies"])}$ '
        'dépendances sont contrôlées. Le rapport contient les empreintes et '
        'axiomes des déclarations; les anciens modules ne sont pas présentés '
        'comme intégralement recompilés.')
    source = replace_next_line(source,
        r'\subsection{Compagnon Lean accepté et carte de couverture}\label{sec:lean}', first)
    audit = (
        'L\'audit G034 exclut les avertissements, \\texttt{sorry}, '
        '\\texttt{admit}, \\texttt{native\\_decide} et tout nouvel axiome '
        'mathématique. Ses trois dépendances logiques déclarées sont '
        '\\texttt{Classical.choice}, \\texttt{Quot.sound} et '
        '\\texttt{propext}. Lean 4.34.1 et les dépendances locales, '
        'dont mathlib, sont épinglés dans le certificat. Les anciennes lignes '
        'du tableau restent des repères de provenance et non des compteurs '
        'du rejeu G034.')
    source = replace_line_start(source, "L'audit G033 exclut", audit)

    row_summary = (
        r'G034, format fixé $m,T\ge2$, $0<r<m$: pour tout $C\ge0$, des '
        r'constantes $D,Q$ bornent les écarts des degrés GH de chaque '
        r'tenseur entier à écart $\le C/q^3$ dès $q\ge Q$. Tous les vrais '
        r'minimiseurs éventuels ont donc un profil de degrés centrés dans '
        r'une famille finie indépendante de $q$; ni les tenseurs ni leurs '
        r'degrés absolus ne sont ainsi bornés. Pour les racines GH construites, '
        r'$q(z_q-1)\to g/V$ avec $V>0$ et, en D6, $V=2$, $g=45/64$. '
        r'Les déficits inverse-puissance tensoriels sont $O(q^{-4})$ et '
        r'$O(q^{-(T+4)})$. Une graine et deux incréments naturels satisfaisant '
        r'les prémisses Lean donnent un retour entier conditionnel au-delà '
        r'de la graine; la limite IG générale reste ouverte.')
    row = (r'\\[1ex]' + '\n' + row_summary + '\n&\n' +
           '\\par\n'.join(r'\path{' + name + '}' for name in NEW_NAMES) +
           '\n&\nG034.\n')
    source = replace_once(source, 'G033.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G033.\n' + row + r'\\[1ex]' + '\nFCL-083:')

    explanation = (
        'Dans G034, les quantificateurs de la borne de profil placent '
        '$m,T,r,C$ avant $D,Q$, puis $q$ et tout tenseur du domaine entier '
        'complet dans la bande $C/q^3$. Les orientations hautes sont choisies '
        'séparément dans les modes; les marges exactes, le support central et '
        'les masses de couches viennent de G033. La borne uniforme porte sur '
        'chaque degré GH inférieur et supérieur. Le numérateur entier des '
        'écarts inférieurs a l\'échelle fixe $Tr(m-r)$, ce qui fournit une '
        'famille finie de profils centrés commune à tous les minimiseurs '
        'assez grands. Ce résultat ne classe pas les tenseurs internes de '
        'chaque profil. Les identités $V>0$ et D6 sont algébriques; la limite '
        '$q(z_q-1)\\to g/V$ concerne les racines stationnaires GH choisies '
        'par Lean pour la vraie valeur relaxée. Les deux estimations '
        'inverse-puissance concernent $\\lambda_q$ et $M_q$ tensoriels, '
        'sans identification à un succès minimax causal général. Le retour '
        'entier IG formalise une implication: une vraie graine, deux vrais '
        'incréments naturels, leurs masses, marges, supports, pentes et '
        'identités d\'échelle sont fournis; alors toute la classe à partir '
        'de la graine est récupérée avec le profil centré constant et une '
        'limite cellule par cellule. Il ne construit ni période canonique, '
        'ni graine pour toute classe, ni optimum de la classe.')
    source = replace_once(source, 'La clé ALG001 renvoie à', explanation + '\n\nLa clé ALG001 renvoie à')
    source = replace_once(source,
        'G030, G031, G032 et G033 renvoient',
        'G030, G031, G032, G033 et G034 renvoient')
    source = replace_once(source,
        r'\path{validation_032} et \path{validation_033}, sous',
        r'\path{validation_032}, \path{validation_033} et \path{validation_034}, sous')
    frontier = (
        'G034 ajoute le contrôle uniforme des degrés GH de tous les '
        'minimiseurs entiers éventuels et la finitude des profils centrés, '
        'ainsi que la première limite des racines construites, la positivité '
        'des paramètres scalaires et les déficits inverse-puissance '
        'tensoriels. La récupération entière d\'une classe est '
        'conditionnelle à une graine et à deux incréments vérifiant les '
        'prémisses du théorème Lean. FCL-073 reste partiel : les expansions '
        'de $\\lambda_q$ et $M_q$ et le pont causal général ne sont pas '
        'formalisés. FCL-075 reste partiel : la limite entière générale par '
        'classe, les cas singuliers, la régularisation et la période '
        'canonique restent ouverts. ')
    source = replace_once(source,
        'Les contre-exemples historiques FCL-083 et FCL-135 sont formalisés',
        frontier + 'Les contre-exemples historiques FCL-083 et FCL-135 sont formalisés')
    return source


def main():
    assert sys.argv[1:] in ([], [KEY])
    g033 = frozen_baseline()
    report = accepted_report(g033)
    previous = OLD.read_text()
    source = render(previous, report, g033)
    assert protected_parts(source) == protected_parts(previous)
    assert '\t' not in source
    assert r'$q(z_q-1)\to g/V$' in source
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(names) == len(set(names)) and set(names) == old_names | set(NEW_NAMES)
    assert set(names) <= set(report['axiom_audit'])
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert r'\path{validation_034}' in source
    if TARGET.exists() and TARGET.read_text() != source:
        assert not (SESSION / 'verification.json').exists(), 'Verified 0.10 source is frozen'
        assert any(p.name == TARGET.name for p in SESSION.glob('prepare_attempt*/main_v0_10.tex'))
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
              'bibliographic_entries': 15,
              'frozen_previous_manuscript_artifacts': 16}
    (folder / 'preparation.json').write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + '\n')
    (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False) + '\n')
    print(json.dumps(result, ensure_ascii=False))


if __name__ == '__main__':
    main()
