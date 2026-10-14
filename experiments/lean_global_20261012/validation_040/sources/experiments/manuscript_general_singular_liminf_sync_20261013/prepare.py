#!/usr/bin/env python3
"""Reproduce manuscript 0.12 from frozen 0.11 after accepted G036.

This script is prepared before G036 acceptance, but its main entry point must
not be run until the root agent announces the accepted validation certificate.
Every actual preparation is archived; old manuscripts and reports are read-only.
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
OLD = REPO / 'manuscripts/degree_six/main_v0_11.tex'
OLD_SHA256 = 'e91e26d1bd9a1ae8ab5759f16af38e6ac11aaf297752ed712e25e3fad40b651a'
TARGET = OLD.with_name('main_v0_12.tex')
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_scalar_second_order_sync_20261013/verification.json'
OLD_VERIFICATION_SHA256 = 'b4429084117bc928762bf461dbf5becda0d7e64c226ebf056f40c0b09802596e'
G035 = REPO / 'experiments/lean_global_20261012/validation_035/verification.json'
KEY = 'validation_036'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
NEW_NAMES = (
    'DegreeSix.GeneralTensor.amplitude_raw_scaled_limit',
    'DegreeSix.GeneralTensor.normalized_amplitude_test_mem',
    'DegreeSix.GeneralTensor.amplitude_test_normalizer_scaled_limit',
    'DegreeSix.GeneralTensor.amplitude_normalized_scaled_limit',
    'DegreeSix.GeneralTensor.ig_profile_energy_eq_amplitude_energy',
    'DegreeSix.GeneralTensor.singular_ig_finite_cluster_bound',
    'DegreeSix.GeneralTensor.gh_amplitude_evaluate_exact',
    'DegreeSix.GeneralTensor.gh_amplitude_residual_limit',
    'DegreeSix.GeneralTensor.gh_singular_ig_finite_cluster_bound',
    'DegreeSix.GeneralTensor.gh_singular_ig_infinite_energy_diverges',
)
NAME_MODULES = {
    NEW_NAMES[0]: 'GeneralTensorAmplitudeRawLimit',
    NEW_NAMES[1]: 'GeneralTensorAmplitudeNormalization',
    NEW_NAMES[2]: 'GeneralTensorAmplitudeNormalization',
    NEW_NAMES[3]: 'GeneralTensorAmplitudeNormalizedLimit',
    NEW_NAMES[4]: 'GeneralTensorIGEnergyCoordinates',
    NEW_NAMES[5]: 'GeneralTensorSingularIGLiminf',
    NEW_NAMES[6]: 'GeneralTensorGHAmplitudeBridge',
    NEW_NAMES[7]: 'GeneralTensorGHAmplitudeBridge',
    NEW_NAMES[8]: 'GeneralTensorGHSingularIGLiminf',
    NEW_NAMES[9]: 'GeneralTensorGHSingularIGLiminf',
}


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


def protected_parts(source):
    pattern = r'\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}'
    pieces = re.findall(pattern, source, re.S)
    counts = Counter(kind for kind, _ in pieces)
    assert sum(counts[k] for k in ('theorem', 'proposition', 'lemma', 'corollary')) == 14
    assert counts['proof'] == 13
    bibliography = source.split(r'\begin{thebibliography}', 1)[1]
    assert bibliography.count(r'\bibitem{') == 15
    return pieces, bibliography


def frozen_baseline():
    """Recheck 20 older manuscript files and both tiers of older artifacts."""
    assert sha(OLD) == OLD_SHA256
    assert sha(OLD_VERIFICATION) == OLD_VERIFICATION_SHA256
    old_ver = read(OLD_VERIFICATION)
    assert old_ver['status'] == 'PASS_WSL_MANUSCRIPT_V0_11_GENERAL_SCALAR_SECOND_ORDER_SYNC'
    assert old_ver['version'] == '0.11-local'
    assert old_ver['lean_validation'] == str(G035.relative_to(REPO))
    assert old_ver['lean_validation_sha256'] == sha(G035)
    assert len(old_ver['audited_lean_identifiers']) == 104
    assert len(set(old_ver['audited_lean_identifiers'])) == 104
    assert len(old_ver['frozen_previous_manuscript_artifacts_sha256']) == 18
    assert len(old_ver['frozen_previous_verification_artifacts_sha256']) == 33
    assert len(old_ver['artifacts_sha256']) == 25
    for relative, digest in old_ver['artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    for relative, digest in old_ver['frozen_previous_verification_artifacts_sha256'].items():
        assert sha(REPO / relative) == digest, relative
    manuscripts = dict(old_ver['frozen_previous_manuscript_artifacts_sha256'])
    for extension in ('tex', 'pdf'):
        relative = f'manuscripts/degree_six/main_v0_11.{extension}'
        manuscripts[relative] = old_ver['artifacts_sha256'][relative]
    assert len(manuscripts) == 20
    for relative, digest in manuscripts.items():
        assert sha(REPO / relative) == digest, relative
    assert old_ver['artifacts_sha256'][str(OLD.relative_to(REPO))] == OLD_SHA256
    g035 = read(G035)
    assert g035['status'] == 'PASS_LEAN_GENERAL_SECOND_ORDER_AND_IG_RECOVERY'
    assert len(g035['builds']) == old_ver['lean_modules']
    assert len(g035['axiom_audit']) == old_ver['lean_audited_declarations']
    return g035, old_ver, manuscripts


def accepted_report(g035):
    """Use measured G036 counts only; never predict them from local modules."""
    report = read(REPORT)
    assert report['status'].startswith('PASS_LEAN_')
    assert report['prior_validation'] == str(G035.relative_to(REPO))
    assert report['prior_validation_sha256'] == sha(G035)
    assert report['preserved_compiled_modules'] == len(g035['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(g035['builds'])
    assert report['audited_declarations'] == len(report['axiom_audit'])
    assert report['new_audited_declarations'] == len(report['axiom_audit']) - len(g035['axiom_audit'])
    assert report['allowed_logical_axioms'] == g035['allowed_logical_axioms']
    assert report['dependencies'] == g035['dependencies']
    assert report['source_preservation']
    assert report['novelty_established'] is False
    assert report['external_publication'] is False
    assert set(g035['builds']) <= set(report['builds'])
    for name, old_build in g035['builds'].items():
        new_build = report['builds'][name]
        assert old_build['returncode'] == new_build['returncode'] == 0, name
        assert old_build['olean_sha256'] == new_build['olean_sha256'], name
        assert old_build['log_sha256'] == new_build['log_sha256'], name
    for name, axioms in g035['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in g035['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert len(NEW_NAMES) == len(set(NEW_NAMES)) == len(NAME_MODULES) == 10
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for module in set(NAME_MODULES.values()):
        name = f'DegreeSix.{module}'
        path = f'formal/degree_six/DegreeSix/{module}.lean'
        assert name in report['builds'], name
        assert report['builds'][name]['returncode'] == 0, name
        assert report['source_sha256'][path] == sha(REPO / path), path
    return report


def render(previous, report=None):
    """Create only prose and table additions outside all protected blocks."""
    assert sha(OLD) == OLD_SHA256 and previous == OLD.read_text()
    source = replace_once(previous, 'Version de travail locale 0.11-local',
                          'Version de travail locale 0.12-local')
    if report is None:
        status_prefix = ('Version 0.12-local en préparation : le lot Lean G036 '
                         'attend son certificat global accepté. ')
        certificate = ('G036 est en attente de validation globale; ses compteurs '
                       'de modules et de déclarations ne sont pas encore indiqués. ')
        audit = ('La portée G036 décrite ci-dessous reste celle de modules locaux '
                 'en attente du certificat de validation globale. ')
    else:
        status_prefix = ('Cette version 0.12-local est synchronisée avec le '
                         'certificat Lean G036 accepté. ')
        certificate = (
            f'Le certificat accepté le plus récent est G036: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouvelles depuis G035. '
            f'Les ${report["preserved_compiled_modules"]}$ modules de G035 '
            f'sont conservés avec leurs objets et journaux; '
            f'${report["freshly_recompiled_modules"]}$ nouveaux modules ont '
            f'été recompilés. Les ${len(report["generation"])}$ commandes '
            f'de génération et ${len(report["dependencies"])}$ dépendances '
            'sont contrôlées. Les anciens modules ne sont pas présentés comme '
            'intégralement recompilés. ')
        audit = ('L\'audit G036 exclut les avertissements, '
                 '\\texttt{sorry}, \\texttt{admit}, \\texttt{native\\_decide} '
                 'et tout nouvel axiome mathématique. Les dépendances logiques '
                 'et versions épinglées figurent dans le certificat. ')
    status = (status_prefix +
        'Les quatorze énoncés, treize preuves et quinze références de 0.11 '
        'sont conservés littéralement. Le nouveau passage G036 décrit le '
        'liminf IG singulier conditionnel, un test réellement normalisé et '
        'l\'énergie étendue, sans annoncer la limite complète du minimum '
        'entier par classe. FCL-073, FCL-075 intégral, le raccord causal '
        'général et l\'antériorité restent ouverts. Il n\'ajoute aucun '
        'nouvel énoncé mathématique ni revendication de nouveauté ou de '
        'publication.')
    source = replace_next_line(source, r'\paragraph{Statut de cette version.}', status)
    source = replace_next_line(source,
        r'\subsection{Compagnon Lean accepté et carte de couverture}\label{sec:lean}',
        certificate + 'Le rapport contient les empreintes et les axiomes de chaque déclaration.')
    source = replace_once(source, "L'audit G035 exclut", audit + "L'audit G035 exclut")

    row_summary = (
        'G036, format fixé $m,T\\ge2$, $0<r<m$: le test d\'amplitude '
        'centré est rendu admissible par une vraie racine $T$-ième dans '
        'chaque mode. Pour le normaliseur $N_q$, la limite '
        '$q^4(N_q-1)$ donne sa correction quadratique; un reste de produit fini cubique donne le gain '
        'brut, puis la limite du test réellement normalisé. L\'objectif '
        'IG physique $\\Phi(B,\\delta)$ est un supremum étendu sur les directions centrées et les '
        'coordonnées physiques sont reliées par une égalité exacte. '
        'Pour une suite GH à orientation haute fixée le long du filtre et '
        'choisie indépendamment dans chaque mode, structure centrale '
        'éventuelle, $A_q/q\\to B$ cellule par cellule et écarts de degrés '
        'centrés $\\to\\delta$, chaque cluster fini $L$ de '
        '$q^3(\\nu(A_q)-\\lambda_q)$ satisfait $\\Phi(B,\\delta)\\le L$; '
        'si $\\Phi(B,\\delta)=+\\infty$, l\'écart scalé diverge. '
        'La valeur GH de référence et son résidu sont exacts; les marges '
        'unitaires de $B$ sont dérivées. Aucune connexité, positivité '
        'stricte de cellules, extraction globale, borne limsup ni limite '
        'complète par classe ne sont affirmées.')
    row = (r'\\[1ex]' + '\n' + row_summary + '\n&\n' +
           '\\par\n'.join(r'\path{' + name + '}' for name in NEW_NAMES) +
           '\n&\nG036.\n')
    source = replace_once(source, 'G035.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G035.\n' + row + r'\\[1ex]' + '\nFCL-083:')

    explanation = (
        'G036 isole un noyau de minoration asymptotique, même sur les '
        'supports singuliers. Le produit fini a un reste cubique borné '
        'uniformément sur les cellules du format fixé; le déplacement '
        '$q^{-2}$ est centré dans chaque mode avant la normalisation. La '
        'masse modale positive est ramenée exactement à un par sa vraie '
        'racine, y compris lorsque le point de référence possède des '
        'coordonnées nulles. La limite de $q^4$ fois le normaliseur moins '
        'un provient d\'une identité géométrique, et le gain normalisé '
        'combine ce terme avec la limite brute. Le raccord GH n\'utilise '
        'la stationnarité que pour la racine scalaire construite, jamais '
        'pour le tenseur entier. Ses marges naturelles et sa structure à '
        'deux couches identifient exactement l\'évaluateur de référence à '
        '$\\lambda_q$ et le résidu au profil centré. Les limites '
        '$A_q/q\\to B$ et $\\delta_q\\to\\delta$ sont des hypothèses '
        'explicites du théorème de suite; les marges unitaires de $B$ et '
        'les degrés inférieurs limites se déduisent des identités finies. '
        'En coordonnées physiques, $\\Phi(B,\\delta)$ désigne le '
        'supremum étendu, sur $\\sum_i x_{ti}=0$ pour chaque mode, de '
        '$-(c/T)\\sum_{t,i}\\delta_{ti}x_{ti}'
        '-m\\operatorname{Graph}_B(x)/(2T^2)$, avec '
        '$c=g/V$, le coefficient de pente GH, et '
        '$\\operatorname{Graph}_B(x)=\\sum_e B_e\\sum_{s<t}'
        '(x_{s,e_s}-x_{t,e_t})^2$, somme sur les paires non ordonnées '
        'de modes. L\'énergie $\\Phi$ peut valoir $+\\infty$ sans hypothèse de '
        'connexité : tout cluster fini domine $\\Phi$, et une énergie '
        'infinie force la divergence. L\'extraction simultanée de '
        'minimiseurs et d\'orientations, le majorant limsup, les graines '
        'pour toute classe, la régularisation, l\'atteinte et la limite '
        'intégrale FCL-075 restent à établir; le pont causal général '
        'FCL-073 reste ouvert.')
    source = replace_once(source, 'La clé ALG001 renvoie à',
                          explanation + '\n\nLa clé ALG001 renvoie à')
    provenance = (' Le lot G036, après validation, renvoie à '
                  r'\path{validation_036} dans le même dossier; le texte '
                  '0.12-local n\'attribue pas cette clé aux résultats '
                  'antérieurs. ')
    source = replace_once(source, 'Les sources se trouvent sous '
                          r'\path{formal/degree_six/DegreeSix/}.',
                          'Les sources se trouvent sous '
                          r'\path{formal/degree_six/DegreeSix/}.' + provenance)
    frontier = (
        '\n\nLe jalon G036 ajoute précisément le liminf conditionnel de '
        'l\'énergie IG étendue et le cas de divergence singulière sur une '
        'suite GH à orientation haute fixée le long du filtre, mais '
        'indépendante entre modes, et limites $B,\\delta$ données. '
        'Il ne ferme ni FCL-073 ni FCL-075 : extraction pour tous les '
        'minimiseurs, limsup, graines par classe, régularisation, atteinte '
        'et énoncé complet restent ouverts.')
    source = replace_once(source,
        'Les contre-exemples historiques FCL-083 et FCL-135 sont formalisés',
        frontier + '\n\nLes contre-exemples historiques FCL-083 et FCL-135 sont formalisés')
    assert protected_parts(source) == protected_parts(previous)
    return source


def audit_render(source, previous, report=None):
    assert protected_parts(source) == protected_parts(previous)
    assert '\t' not in source and '\ufffd' not in source
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    old_names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', previous)
    assert len(old_names) == len(set(old_names)) == 104
    assert len(names) == len(set(names)) == 104 + len(NEW_NAMES)
    assert set(names) == set(old_names) | set(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert 'Version de travail locale 0.12-local' in source
    assert r'\path{validation_036}' in source
    assert r'\\path{' not in source and r'\\Q' not in source
    assert r'\\ell' not in source and r'\\par' not in source
    assert "\\'" not in source
    return names


def next_folder(prefix):
    ids = [int(p.name[len(prefix):]) for p in SESSION.glob(prefix + '[0-9][0-9][0-9]')]
    folder = SESSION / f'{prefix}{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] == [KEY], 'Run only after root signals accepted G036'
    try:
        g035, old_ver, manuscripts = frozen_baseline()
        report = accepted_report(g035)
        previous = OLD.read_text()
        source = render(previous, report)
        names = audit_render(source, previous, report)
        assert not (SESSION / 'verification.json').exists(), 'Verified 0.12 is immutable'
        if TARGET.exists() and TARGET.read_text() != source:
            old_sha = sha(TARGET)
            assert any(sha(p) == old_sha for p in
                       SESSION.glob('prepare_attempt[0-9][0-9][0-9]/main_v0_12.tex'))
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
            'lean_names': len(names), 'old_lean_names': 104,
            'mathematical_statements': 14, 'proofs': 13,
            'bibliographic_entries': 15,
            'frozen_previous_manuscript_artifacts': len(manuscripts),
            'frozen_previous_verification_artifacts': len(old_ver['artifacts_sha256']),
            'frozen_v0_10_verification_artifacts':
                len(old_ver['frozen_previous_verification_artifacts_sha256']),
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
