#!/usr/bin/env python3
"""Prepare local manuscript 0.11 only after the accepted G035 certificate exists.

The source is reproduced from frozen 0.10. Every preparation is snapshotted;
no earlier manuscript, certificate, experiment, registry or STATE is edited.
"""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys
import traceback

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_10.tex'
TARGET = OLD.with_name('main_v0_11.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_profiles_sync_20261013/verification.json'
OLD_VERIFICATION_SHA256 = 'ead058cc998a424c93b3549f47c2d869c5023557c9a789b4bf47d6860543bda6'
G034 = REPO / 'experiments/lean_global_20261012/validation_034/verification.json'
KEY = 'validation_035'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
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
MODULES = (
    'GeneralTensorGHRootSecondOrderBound',
    'GeneralTensorScalarCubicRemainder',
    'GeneralTensorGHScalarSecondOrderBound',
    'GeneralTensorGHScalarCompletion',
    'GeneralTensorGHIntegerSecondOrderBound',
    'GeneralTensorIGCanonicalIncrement',
    'GeneralTensorIGRationalRecovery',
)
NEW_NAMES = (
    'DegreeSix.GeneralTensor.finite_gh_positive_root_scaled_error_bound',
    'DegreeSix.GeneralTensor.finite_gh_centered_quotient_error',
    'DegreeSix.GeneralTensor.finite_gh_relaxed_second_order_bound',
    'DegreeSix.GeneralTensor.finite_gh_relaxed_second_order_scaled_limit',
    'DegreeSix.GeneralTensor.finite_gh_integer_second_order_scaled_limit',
    'DegreeSix.GeneralTensor.ig_canonical_increment_data',
    'DegreeSix.GeneralTensor.ig_canonical_increment_zero_upper',
    'DegreeSix.GeneralTensor.ig_recovery_from_rational_reference',
    'DegreeSix.GeneralTensor.ig_canonical_seed_ray',
)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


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
    """Independently recheck all 18 manuscript files and 33 prior artifacts."""
    assert sha(OLD_VERIFICATION) == OLD_VERIFICATION_SHA256
    old_ver = read(OLD_VERIFICATION)
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_10_GENERAL_PROFILES_SYNC'
    assert old_ver['lean_validation'] == str(G034.relative_to(REPO))
    assert old_ver['lean_validation_sha256'] == sha(G034)
    assert len(old_ver['artifacts_sha256']) == 33
    assert len(old_ver['audited_lean_identifiers']) == 95
    assert len(set(old_ver['audited_lean_identifiers'])) == 95
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    manuscripts = {}
    for relative, digest in VERSION_02.items():
        assert sha(REPO / relative) == digest, relative
        manuscripts[relative] = digest
    for version, folder in VERSION_REPORTS.items():
        verification = read(REPO / 'experiments' / folder / 'verification.json')
        for extension in ('tex', 'pdf'):
            relative = f'manuscripts/degree_six/main_v0_{version}.{extension}'
            digest = verification['artifacts_sha256'][relative]
            assert sha(REPO / relative) == digest, relative
            manuscripts[relative] = digest
    for extension in ('tex', 'pdf'):
        relative = f'manuscripts/degree_six/main_v0_10.{extension}'
        digest = old_ver['artifacts_sha256'][relative]
        assert sha(REPO / relative) == digest, relative
        manuscripts[relative] = digest
    assert len(manuscripts) == 18
    assert sha(OLD) == old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))]
    g034 = read(G034)
    assert g034['status'] == 'PASS_LEAN_GENERAL_CENTERED_LAYER_PROFILES'
    assert len(g034['builds']) == 373
    assert len(g034['axiom_audit']) == 2414
    assert len(g034['source_sha256']) == 666
    return g034, manuscripts


def accepted_report(g034):
    """Read G035 only after acceptance; no guessed module or audit counts."""
    report = read(REPORT)
    assert report['status'].startswith('PASS_LEAN_')
    assert report['prior_validation'] == str(G034.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G034)
    assert report['preserved_compiled_modules'] == len(g034['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(g034['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == len(report['axiom_audit']) - len(g034['axiom_audit'])
    assert report['allowed_logical_axioms'] == g034['allowed_logical_axioms']
    assert report['dependencies'] == g034['dependencies']
    assert report['source_preservation']
    assert report['novelty_established'] is False
    assert report['external_publication'] is False
    assert set(g034['builds']) <= set(report['builds'])
    for name, old_build in g034['builds'].items():
        new_build = report['builds'][name]
        assert old_build['returncode'] == new_build['returncode'] == 0, name
        assert old_build['olean_sha256'] == new_build['olean_sha256'], name
        assert old_build['log_sha256'] == new_build['log_sha256'], name
    for name, axioms in g034['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g034['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    for module in MODULES:
        name = f'DegreeSix.{module}'
        path = f'formal/degree_six/DegreeSix/{module}.lean'
        assert name in report['builds'], name
        assert report['builds'][name]['returncode'] == 0, name
        assert report['source_sha256'][path] == sha(REPO / path), path
    assert len(NEW_NAMES) == len(set(NEW_NAMES))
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


def render(source, report, g034):
    source = replace_once(source, 'Version de travail locale 0.10-local',
                          'Version de travail locale 0.11-local')
    status = (
        r'Cette version 0.11-local conserve littéralement les quatorze énoncés, '
        r'treize preuves et quinze références de 0.10. G035 compile, pour '
        r'chaque format fixé, le même coefficient de second ordre pour le vrai '
        r'minimum relaxé et le vrai minimum entier, avec une erreur contrôlée, et '
        r'construit des incréments naturels IG à partir du même groupe haut '
        r'dans chaque mode. Une graine naturelle centrale reste exigée; si '
        r'$h=0$, la masse supérieure finie demeure dans cette graine. '
        r'FCL-073 et FCL-075 intégraux, le pont causal général, les constantes '
        r'historiques FCL-071 et l\'antériorité restent ouverts. Cette carte '
        r'n\'ajoute aucun nouvel énoncé mathématique ni revendication de '
        r'nouveauté ou de publication.')
    status = status.replace("\\'", "'")
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)

    first = (
        f'Le certificat accepté le plus récent est G035: il couvre '
        f'${len(report["builds"])}$ modules et '
        f'${report["audited_declarations"]}$ déclarations auditées, dont '
        f'${report["new_audited_declarations"]}$ nouvelles depuis G034. '
        f'Les ${len(g034["builds"])}$ modules et '
        f'${len(g034["source_sha256"])}$ entrées gelées de G034 sont conservés; '
        f'${report["freshly_recompiled_modules"]}$ nouveaux modules sont '
        f'fraîchement recompilés. Les ${len(report["generation"])}$ commandes '
        f'de génération et ${len(report["dependencies"])}$ dépendances sont '
        'contrôlées. Le rapport contient les empreintes et axiomes des '
        'déclarations; les anciens modules ne sont pas présentés comme '
        'intégralement recompilés.')
    source = replace_next_line(source,
        r'\subsection{Compagnon Lean accepté et carte de couverture}\label{sec:lean}', first)
    audit = (
        r'L\'audit G035 exclut les avertissements, \texttt{sorry}, '
        r'\texttt{admit}, \texttt{native\_decide} et tout nouvel axiome '
        r'mathématique. Ses dépendances logiques déclarées sont '
        r'\texttt{Classical.choice}, \texttt{Quot.sound} et '
        r'\texttt{propext}. Lean 4.34.1 et les dépendances locales, dont '
        r'mathlib, sont épinglés dans le certificat. Les anciennes lignes '
        r'du tableau restent des repères de provenance et non des compteurs '
        r'du rejeu G035.')
    audit = audit.replace("\\'", "'")
    source = replace_line_start(source, "L'audit G034 exclut", audit)

    row_summary = (
        r'G035, format fixé $m,T\ge2$, $0<r<m$: pour la vraie valeur GH '
        r'relaxée $\lambda_q$, une racine positive construite et une borne '
        r'uniforme du quotient donnent '
        r'$\lambda_q=q+r/m+g^2/(2Vq)+O(q^{-2})$. Le vrai minimum entier '
        r'$M_q$ sur tous les tenseurs naturels possède le même coefficient '
        r'de second ordre, à l\'aide de l\'écart tensoriel $O(q^{-3})$. '
        r'Un incrément IG naturel explicite, avec période suffisante, utilise '
        r'un même groupe haut dans tous les modes; une graine centrale est '
        r'encore requise pour chaque rayon récupéré. Si $h=0$, la couche '
        r'supérieure a une masse finie dans la graine malgré sa contribution '
        r'nulle dans l\'incrément canonique. Les limites énergétiques IG '
        r'générales, les faces singulières et le pont causal restent ouverts.')
    row_summary = row_summary.replace("\\'", "'")
    row = (r'\\[1ex]' + '\n' + row_summary + '\n&\n' +
           '\\par\n'.join(r'\path{' + name + '}' for name in NEW_NAMES) +
           '\n&\nG035.\n')
    source = replace_once(source, 'G034.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G034.\n' + row + r'\\[1ex]' + '\nFCL-083:')

    explanation = (
        r'G035 distingue deux résultats. D\'une part, Lean construit la '
        r'racine GH positive qui atteint $\lambda_q$, puis majore son '
        r'déplacement et le reste du quotient centré. Pour $q\ge2mT$, '
        r'$\lambda_q=q+r/m+g^2/(2Vq)+O(q^{-2})$ à format fixé, avec une '
        r'constante explicite. Le vrai minimum naturel $M_q$, pris sur '
        r'tout le domaine des tenseurs naturels de masse $mq+r$, a le même '
        r'coefficient puisque $0\le M_q-\lambda_q=O(q^{-3})$ au-delà '
        r'd\'un seuil. Ce sont des valeurs tensorielles; aucun succès '
        r'causal général n\'en découle. D\'autre part, le même ensemble '
        r'\texttt{high} est utilisé dans chaque mode de la construction IG. '
        r'La période canonique fournie est suffisante, sans minimalité. '
        r'Pour toute graine naturelle centrale satisfaisant les marges '
        r'initiales, elle donne un rayon exact et sa limite cellulaire vers '
        r'la référence constante par couche. Une référence rationnelle '
        r'admissible peut également être convertie en incrément naturel '
        r'après effacement des dénominateurs. La graine n\'est pas construite '
        r'pour toute classe; lorsque $h=0$, sa couche supérieure peut avoir '
        r'la masse constante $r(T-k)>0$ et n\'est pas supprimée par '
        r'l\'incrément dont la masse supérieure proportionnelle à $q$ '
        r'est nulle. La limite de l\'énergie IG pour les vrais minima par '
        r'classe, les supports singuliers, la régularisation et le pont '
        r'causal général restent ouverts.')
    explanation = explanation.replace("\\'", "'")
    source = replace_once(source, 'La clé ALG001 renvoie à',
                          explanation + '\n\nLa clé ALG001 renvoie à')
    source = replace_once(source, 'G033 et G034 renvoient',
                          'G033, G034 et G035 renvoient')
    source = replace_once(source,
        r'\path{validation_033} et \path{validation_034}, sous',
        r'\path{validation_033}, \path{validation_034} et \path{validation_035}, sous')
    frontier_old = (
        r'FCL-073 reste partiel : les expansions de $\lambda_q$ et $M_q$ '
        r'et le pont causal général ne sont pas formalisés. FCL-075 reste '
        r'partiel : la limite entière générale par classe, les cas singuliers, '
        r'la régularisation et la période canonique restent ouverts.')
    frontier_new = (
        r'G035 formalise les expansions contrôlées du vrai minimum tensoriel '
        r'relaxé $\lambda_q$ et du minimum naturel entier $M_q$ au second '
        r'ordre, ainsi qu\'un '
        r'incrément IG naturel et des rayons récupérés sous vraie graine '
        r'centrale. FCL-073 reste partiel : le raccord causal général et '
        r'l\'énoncé intégral ne sont pas formalisés. FCL-075 reste partiel : '
        r'la limite énergétique des vrais minima par classe, les supports '
        r'singuliers, la régularisation et les autres obligations générales '
        r'restent ouverts.')
    frontier_new = frontier_new.replace("\\'", "'")
    source = replace_once(source, frontier_old, frontier_new)
    return source


def audit_render(source, previous, report):
    assert protected_parts(source) == protected_parts(previous)
    assert '\t' not in source and '\ufffd' not in source
    assert r'\lambda_q=q+r/m+g^2/(2Vq)+O(q^{-2})' in source
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = set(re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous))
    assert len(old_names) == 95
    assert len(names) == len(set(names))
    assert set(names) == old_names | set(NEW_NAMES)
    assert set(names) <= set(report['axiom_audit'])
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert r'\path{validation_035}' in source
    assert 'Version de travail locale 0.11-local' in source
    return names


def next_folder(prefix):
    ids = [int(p.name[len(prefix):]) for p in SESSION.glob(prefix + '[0-9][0-9][0-9]')]
    folder = SESSION / f'{prefix}{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] == [KEY], 'Run only after root signals accepted G035'
    try:
        g034, manuscripts = frozen_baseline()
        report = accepted_report(g034)
        previous = OLD.read_text()
        source = render(previous, report, g034)
        names = audit_render(source, previous, report)
        if TARGET.exists() and TARGET.read_text() != source:
            assert not (SESSION / 'verification.json').exists(), 'Verified 0.11 source is frozen'
            old_sha = sha(TARGET)
            assert any(sha(p) == old_sha for p in
                       SESSION.glob('prepare_attempt[0-9][0-9][0-9]/main_v0_11.tex'))
        folder = next_folder('prepare_attempt')
        snapshot = folder / TARGET.name
        snapshot.write_text(source)
        TARGET.write_text(source)
        result = {
            'status': 'CERTIFICATE_SYNCHRONIZED',
            'source': str(TARGET.relative_to(REPO)), 'source_sha256': sha(TARGET),
            'source_snapshot': str(snapshot.relative_to(REPO)),
            'baseline_sha256': sha(OLD),
            'lean_validation': str(REPORT.relative_to(REPO)),
            'lean_validation_sha256': sha(REPORT),
            'lean_names': len(names), 'old_lean_names': 95,
            'mathematical_statements': 14, 'proofs': 13,
            'bibliographic_entries': 15,
            'frozen_previous_manuscript_artifacts': len(manuscripts),
            'frozen_previous_verification_artifacts': 33,
        }
        (folder / 'preparation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False) + '\n')
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        folder = next_folder('prepare_failure')
        result = {'status': 'PREPARATION_FAILED', 'error': repr(exc),
                  'command': sys.argv, 'baseline': str(OLD.relative_to(REPO)),
                  'baseline_sha256': sha(OLD) if OLD.exists() else None,
                  'lean_validation': str(REPORT.relative_to(REPO)),
                  'lean_validation_sha256': sha(REPORT) if REPORT.exists() else None}
        (folder / 'failure.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n')
        (folder / 'console.log').write_text(traceback.format_exc())
        raise


if __name__ == '__main__':
    main()
