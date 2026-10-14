#!/usr/bin/env python3
"""Prepare manuscript 0.14 from immutable 0.13, after accepted G037 only.

The ``--draft`` mode writes an explicitly uncertified source in this session
directory.  It never installs a manuscript in manuscripts/degree_six.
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
OLD = REPO / 'manuscripts/degree_six/main_v0_13.tex'
OLD_SHA256 = 'ade188e2b0063cd38eb6d00f64fc6d28877919cf87ec3cda291196869e030ab0'
TARGET = OLD.with_name('main_v0_14.tex')
DRAFT = SESSION / 'draft_main_v0_14.tex'
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_singular_liminf_scope_sync_20261013/verification.json'
OLD_VERIFICATION_SHA256 = '8218f8b7ba0225c9c6769ffba41511b888aa44cc06240a0c0e8d0c019f39fd7f'
G036 = REPO / 'experiments/lean_global_20261012/validation_036/verification.json'
G036_SHA256 = '081b3272ab32d9b133ada111145dd85cafad29ea3f4e5e6cbaab8824fcaadab9'
KEY = 'validation_037'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
NEW_NAMES = (
    'DegreeSix.GeneralTensor.gh_integer_minimizer_joint_cluster',
    'DegreeSix.GeneralTensor.gh_integer_minimizer_joint_cluster_of_family',
    'DegreeSix.GeneralTensor.gh_integer_minimizer_ig_cluster_of_family',
    'DegreeSix.GeneralTensor.gh_integer_minimizer_class_seed_cluster',
    'DegreeSix.GeneralTensor.gh_class_seed_feasible_energy_bounded_on_ray',
    'DegreeSix.GeneralTensor.gh_ig_limit_feasible_compact',
    'DegreeSix.GeneralTensor.ig_profile_energy_joint_lowerSemicontinuous',
    'DegreeSix.GeneralTensor.gh_class_variational_finite_minimum_attained',
    'DegreeSix.GeneralTensor.gh_class_variational_le_liminf',
    'DegreeSix.GeneralTensor.gh_global_class_variational_lower',
)
NAME_MODULES = {
    NEW_NAMES[0]: 'GeneralTensorGHMinimizerExtraction',
    NEW_NAMES[1]: 'GeneralTensorGHMinimizerUniformExtraction',
    NEW_NAMES[2]: 'GeneralTensorGHMinimizerUniformIGCluster',
    NEW_NAMES[3]: 'GeneralTensorGHClassSeedCluster',
    NEW_NAMES[4]: 'GeneralTensorGHClassSeedCluster',
    NEW_NAMES[5]: 'GeneralTensorIGVariationalCompactness',
    NEW_NAMES[6]: 'GeneralTensorIGVariationalCompactness',
    NEW_NAMES[7]: 'GeneralTensorGHClassEnergyAttainment',
    NEW_NAMES[8]: 'GeneralTensorGHClassLiminf',
    NEW_NAMES[9]: 'GeneralTensorGHClassVariationalLower',
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def replace_once(source, old, new):
    assert source.count(old) == 1, (old[:120], source.count(old))
    return source.replace(old, new, 1)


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
    assert sha(OLD) == OLD_SHA256
    assert sha(OLD_VERIFICATION) == OLD_VERIFICATION_SHA256
    assert sha(G036) == G036_SHA256
    prior = read(OLD_VERIFICATION)
    assert prior['status'] == 'PASS_WSL_MANUSCRIPT_V0_13_GENERAL_SINGULAR_HYPOTHESES_SYNC'
    assert prior['version'] == '0.13-local'
    assert prior['lean_validation'] == str(G036.relative_to(REPO))
    assert prior['lean_validation_sha256'] == G036_SHA256
    assert len(prior['audited_lean_identifiers']) == 114
    assert len(set(prior['audited_lean_identifiers'])) == 114
    assert len(prior['artifacts_sha256']) == 17
    assert len(prior['frozen_previous_manuscript_artifacts_sha256']) == 22
    assert len(prior['frozen_previous_verification_artifacts_sha256']) == 35
    assert len(prior['frozen_v0_11_verification_artifacts_sha256']) == 25
    assert len(prior['frozen_v0_10_verification_artifacts_sha256']) == 33
    for mapping in (prior['artifacts_sha256'],
                    prior['frozen_previous_manuscript_artifacts_sha256'],
                    prior['frozen_previous_verification_artifacts_sha256'],
                    prior['frozen_v0_11_verification_artifacts_sha256'],
                    prior['frozen_v0_10_verification_artifacts_sha256']):
        for relative, digest in mapping.items():
            assert sha(REPO / relative) == digest, relative
    manuscripts = dict(prior['frozen_previous_manuscript_artifacts_sha256'])
    for extension in ('tex', 'pdf'):
        relative = f'manuscripts/degree_six/main_v0_13.{extension}'
        manuscripts[relative] = prior['artifacts_sha256'][relative]
    assert len(manuscripts) == 24
    for relative, digest in manuscripts.items():
        assert sha(REPO / relative) == digest, relative
    assert prior['artifacts_sha256'][str(OLD.relative_to(REPO))] == OLD_SHA256
    previous_report = read(G036)
    assert previous_report['status'] == 'PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF'
    assert len(previous_report['builds']) == prior['lean_modules'] == 395
    assert len(previous_report['axiom_audit']) == prior['lean_audited_declarations'] == 2538
    assert set(prior['audited_lean_identifiers']) <= set(previous_report['axiom_audit'])
    return previous_report, prior, manuscripts


def accepted_report(previous_report):
    assert REPORT.is_file(), 'Root G037 acceptance certificate is required'
    report = read(REPORT)
    assert report['status'].startswith('PASS_LEAN_')
    assert report['prior_validation'] == str(G036.relative_to(REPO))
    assert report['prior_validation_sha256'] == G036_SHA256
    assert len(report['builds']) == 410
    assert len(report['axiom_audit']) == report['audited_declarations'] == 2576
    assert report['new_audited_declarations'] == 38
    assert report['preserved_compiled_modules'] == 395
    assert report['freshly_recompiled_modules'] == 15
    assert report['allowed_logical_axioms'] == previous_report['allowed_logical_axioms']
    assert report['dependencies'] == previous_report['dependencies']
    assert report['source_preservation']
    assert report['novelty_established'] is False
    assert report['external_publication'] is False
    for module, old_build in previous_report['builds'].items():
        new_build = report['builds'][module]
        assert old_build['returncode'] == new_build['returncode'] == 0, module
        assert old_build['olean_sha256'] == new_build['olean_sha256'], module
        assert old_build['log_sha256'] == new_build['log_sha256'], module
    for name, axioms in previous_report['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in previous_report['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert len(NEW_NAMES) == len(set(NEW_NAMES)) == len(NAME_MODULES) == 10
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for module in set(NAME_MODULES.values()):
        name = f'DegreeSix.{module}'
        path = f'formal/degree_six/DegreeSix/{module}.lean'
        assert report['builds'][name]['returncode'] == 0
        assert report['source_sha256'][path] == sha(REPO / path), path
    return report


def table_row(description, names):
    middle = r'\par' + '\n'
    return (description + '\n&\n' + middle.join(r'\path{' + n + '}' for n in names) +
            '\n&\nG037.\n' + r'\\[1ex]' + '\n')


def render(previous, report=None):
    """Add documentary coverage only, outside all theorem and proof blocks."""
    assert previous == OLD.read_text() and sha(OLD) == OLD_SHA256
    source = replace_once(previous, 'Version de travail locale 0.13-local',
                          'Version de travail locale 0.14-local')
    source = replace_once(source,
        'Cette version 0.13-local est synchronisée avec le certificat Lean G036 accepté. '
        'Les quatorze énoncés, treize preuves et quinze références de 0.11 sont conservés '
        'littéralement. Le nouveau passage G036 décrit le liminf IG singulier conditionnel, '
        'un test réellement normalisé et l\'énergie étendue, sans annoncer la limite complète '
        'du minimum entier par classe. FCL-073, FCL-075 intégral, le raccord causal général '
        'et l\'antériorité restent ouverts. Il n\'ajoute aucun nouvel énoncé mathématique '
        'ni revendication de nouveauté ou de publication.',
        ('Cette version 0.14-local ' +
         ('reste en préparation avant le certificat Lean G037 global. ' if report is None else
          'est synchronisée avec le certificat Lean G037 accepté. ') +
         'Les quatorze énoncés, treize preuves et quinze références antérieurs sont '
         'conservés littéralement. G037 extrait des sous-suites de vrais minimiseurs '
         'et démontre un minorant variationnel du liminf dans chaque classe de résidus, '
         'avec une famille finie de profils choisie une fois pour le format. La borne '
         'limsup, la limite entière complète par classe, le raccord causal général et '
         'l\'antériorité restent ouverts. Aucun nouvel énoncé du corps historique ni '
         'revendication de nouveauté ou de publication n\'est ajouté.'))

    if report is None:
        certificate = ('G037 attend le rejeu global et son certificat; aucun compteur '
            'G037 n\'est encore attribué à un lot accepté. La couverture ci-dessous '
            'est un brouillon documentaire des modules localement compilés. ')
        audit = ('La validation globale G037 reste en attente; cette version brouillon '
            'ne tient pas lieu de certificat. ')
    else:
        certificate = (f'Le certificat accepté le plus récent est G037: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouvelles depuis G036. '
            f'Les ${report["preserved_compiled_modules"]}$ modules de G036 '
            f'sont conservés avec leurs objets et journaux; '
            f'${report["freshly_recompiled_modules"]}$ nouveaux modules ont '
            f'été recompilés. Les ${len(report["generation"])}$ commandes de '
            f'génération et ${len(report["dependencies"])}$ dépendances sont '
            'contrôlées. Les anciens modules ne sont pas présentés comme '
            'intégralement recompilés. ')
        audit = ('L\'audit G037 exclut les avertissements, '
            r'\texttt{sorry}, \texttt{admit}, \texttt{native\_decide}'
            ' et tout nouvel axiome mathématique; les empreintes et axiomes '
            'de chaque déclaration figurent dans le certificat. ')
    source = replace_once(source,
        'Le certificat accepté le plus récent est G036: il couvre $395$ modules et '
        '$2538$ déclarations auditées, dont $82$ nouvelles depuis G035. Les $381$ '
        'modules de G035 sont conservés avec leurs objets et journaux; $14$ nouveaux '
        'modules ont été recompilés. Les $43$ commandes de génération et $9$ '
        'dépendances sont contrôlées. Les anciens modules ne sont pas présentés '
        'comme intégralement recompilés. Le rapport contient les empreintes et '
        'les axiomes de chaque déclaration.',
        certificate + 'Le rapport contient les empreintes et les axiomes de chaque déclaration.')
    source = replace_once(source, "L'audit G036 exclut", audit + "L'audit G036 exclut")

    row1 = table_row(
        ('G037, extraction à format fixé: les vrais minimiseurs éventuels '
         'fournissent, après sous-suite strictement croissante, une orientation '
         'haute indépendante par mode et fixée, un profil exactement constant '
         'dans une famille finie, un tenseur limite faisable et un cluster réel '
         'du véritable écart scalé. La variante conserve un rayon uniforme $D$ '
         'et obtient une graine de la classe à partir du minimiseur extrait.'),
        NEW_NAMES[:4])
    row2 = table_row(
        ('G037, problème variationnel de classe: une vraie suite de minima '
         'sur chaque rayon donne un candidat d\'énergie finie. La fibre IG '
         'est compacte, l\'énergie étendue semi-continue inférieurement, '
         'et le minimum sur les paires effectivement ensemencées est fini et '
         'atteint. Il minore le liminf du vrai écart pour toute suite divergente '
         'finalement dans la classe; aucun limsup n\'est obtenu.'),
        NEW_NAMES[4:])
    source = replace_once(source, 'G036.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G036.\n' + r'\\[1ex]' + '\n' + row1 + row2 + 'FCL-083:')

    source = replace_once(source,
        "L'extraction simultanée de minimiseurs et d'orientations, le majorant limsup, "
        "les graines pour toute classe, la régularisation, l'atteinte et la limite "
        "intégrale FCL-075 restent à établir; le pont causal général FCL-073 reste ouvert.",
        "Au seul stade G036, l'extraction simultanée de minimiseurs et "
        "d'orientations, les graines par classe et l'atteinte variationnelle "
        "restaient à établir. Le majorant limsup, la régularisation complète, "
        "la limite intégrale FCL-075 et le pont causal général FCL-073 restent ouverts.")
    new_explanation = (
        r'\paragraph{Extraction globale et minorant de classe (G037).}' + '\n'
        "Fixons $m,T\\ge2$ et $0<r<m$. Pour toute suite $q_n\\to\\infty$, "
        "les vrais minimiseurs entiers existent et sont choisis pour chaque "
        "$q_n$; aucune convergence de leurs cellules, orientation, profil ou "
        "écart n'est demandée. L'estimation uniforme G034 donne un même "
        "$D\\ge0$ et une famille finie de profils centrés, choisis une seule "
        "fois pour $(m,T,r)$. Une première extraction fixe, indépendamment "
        "dans chaque mode, les $r$ labels hauts et fixe exactement le profil "
        "$\\delta$ sur une sous-suite strictement croissante. Une seconde "
        "extraction produit $B$ comme limite cellule par cellule de $A_n/q_n$ "
        "et un cluster réel $L$ du véritable écart "
        "$q_n^3(M_{q_n}-\\lambda_{q_n})$. La faisabilité IG de $B$, le "
        "centrage de $\\delta$ et $\\Phi(B,\\delta)\\le L$ sont alors "
        "déduits, sans positivité stricte des cellules ni connexité.\n\n"
        "Pour $P>0$ et $0\\le s<P$, soit $\\mathcal S_{P,s,D}$ l'ensemble "
        "fini des paires $(h,\\delta)$ où $\\delta$ appartient à cette "
        "famille et où un vrai tenseur naturel $A_0$ de taille "
        "$q_0\\ge2mT$, $q_0\\bmod P=s$, satisfait les marges, le support "
        "et le profil GH correspondant à $h,\\delta$. La graine n'est pas "
        "requise minimale. Posons, dans les réels étendus,\n"
        r'\[' + '\n'
        r'\mathcal C_{P,s,D}=' + '\n'
        r'\inf_{(h,\delta)\in\mathcal S_{P,s,D}}\ ' + '\n'
        r'\inf_{B\in\mathcal F_h}\Phi(B,\delta),' + '\n'
        r'\]' + '\n'
        "où $\\mathcal F_h$ impose $B\\ge0$, masse $m$, marges unitaires, "
        "support central et degrés de couche limites. Une fibre vide "
        "contribue $+\\infty$; elle ne reçoit aucun minimiseur fictif. "
        "Chaque fibre est fermée dans la boîte compacte $[0,m]$ cellule "
        "par cellule. L'énergie $\\Phi$ est un supremum dans les réels "
        "étendus de tests continus, donc est semi-continue inférieurement, "
        "même à $+\\infty$. Une suite de vrais minimiseurs sur "
        "$q_n=s+Pn$ fournit une paire de $\\mathcal S_{P,s,D}$, un "
        "couplage faisable et une énergie majorée par un réel. Ainsi "
        "$\\mathcal C_{P,s,D}$ est non négatif, fini et atteint par une "
        "paire effectivement ensemencée et un $B$ faisable.\n\n"
        "Le même $D$ précède tous les choix de $P,s$. Pour toute suite "
        "$q_n\\to\\infty$ finalement congrue à $s\\pmod P$, Lean "
        "établit, dans les réels étendus,\n"
        r'\[' + '\n'
        r'\mathcal C_{P,s,D}\le\liminf_{n\to\infty}' + '\n'
        r'q_n^3(M_{q_n}-\lambda_{q_n}).' + '\n'
        r'\]' + '\n'
        "Le passage du contrôle de tous les clusters réels à ce liminf "
        "emploie la borne éventuelle $0\\le q^3(M_q-\\lambda_q)\\le C$; "
        "il ne suppose aucun cluster dans l'énoncé final. Cette famille "
        "est limitée aux profils possédant une vraie graine dans la classe, "
        "et non à toute la grille finie. Aucune graine n'est transportée "
        "vers toutes les tailles, tous les profils ne sont pas récupérés, "
        "et ni limsup, ni limite complète par classe, ni période minimale, "
        "ni positivité stricte des cellules d'une limite singulière, ni nouveau "
        "résultat causal ne sont déduits.\n\n")
    source = replace_once(source,
        'La clé ALG001 renvoie à\n', new_explanation + 'La clé ALG001 renvoie à\n')
    source = replace_once(source,
        'Le lot G036, après validation, renvoie à \\path{validation_036} dans le même dossier; '
        'le texte 0.13-local n\'attribue pas cette clé aux résultats antérieurs.',
        ('Le lot G036 renvoie à \\path{validation_036} et le lot G037 '
         + ('en attente renverra, une fois accepté, à ' if report is None else
            'accepté renvoie à ')
         + '\\path{validation_037} dans le même dossier; les clés historiques '
           'conservent leur portée propre.'))
    source = replace_once(source,
        "Le jalon G036 ajoute précisément le liminf conditionnel de l'énergie IG étendue "
        "et le cas de divergence singulière sur une suite GH à orientation haute fixée "
        "le long du filtre, mais indépendante entre modes, et limites $B,\\delta$ données. "
        "Il ne ferme ni FCL-073 ni FCL-075 : extraction pour tous les minimiseurs, "
        "limsup, graines par classe, régularisation, atteinte et énoncé complet restent ouverts.",
        "Le jalon G036 ajoute le liminf conditionnel de l'énergie IG étendue et "
        "la divergence singulière sur une suite GH dont l'orientation et les "
        "limites $B,\\delta$ sont données. G037 construit ensuite "
        "l'extraction de vrais minimiseurs, des graines effectives dans "
        "chaque classe, l'atteinte du minimum variationnel de classe et son "
        "minorant du liminf. FCL-073 et FCL-075 intégral restent ouverts : "
        "le limsup, la récupération de tous les profils, la régularisation "
        "complète, la limite entière par classe et le raccord causal "
        "général ne sont pas établis.")
    assert protected_parts(source) == protected_parts(previous)
    return source


def audit_render(source, previous, report=None):
    assert source == render(previous, report)
    assert protected_parts(source) == protected_parts(previous)
    old_names = read(OLD_VERIFICATION)['audited_lean_identifiers']
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    assert names == old_names[:110] + list(NEW_NAMES) + old_names[110:]
    assert len(names) == len(set(names)) == 124
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
    else:
        for name, module in NAME_MODULES.items():
            path = REPO / f'formal/degree_six/DegreeSix/{module}.lean'
            assert re.search(r'^(?:theorem|def|abbrev) ' + re.escape(name.rsplit('.', 1)[-1]) +
                             r'(?:\s|\{)', path.read_text(), re.M), name
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert source.count('0.14-local') >= 2
    assert '\ufffd' not in source and '\t' not in source
    assert r'\\path{' not in source and r'\\Q' not in source
    return names


def next_folder(prefix):
    ids = [int(p.name[len(prefix):]) for p in SESSION.glob(prefix + '[0-9][0-9][0-9]')]
    folder = SESSION / f'{prefix}{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] in ([KEY], ['--draft']), 'Use --draft or the accepted G037 key'
    if sys.argv[1:] == ['--draft']:
        previous_report, _, _ = frozen_baseline()
        assert previous_report['status'] == 'PASS_LEAN_GENERAL_SINGULAR_IG_LIMINF'
        source = render(OLD.read_text(), None)
        names = audit_render(source, OLD.read_text(), None)
        DRAFT.write_text(source)
        print(json.dumps({'status': 'DRAFT_UNCERTIFIED_G037',
                          'source': str(DRAFT.relative_to(REPO)),
                          'sha256': sha(DRAFT), 'lean_names': len(names)},
                         ensure_ascii=False))
        return
    try:
        previous_report, prior, manuscripts = frozen_baseline()
        report = accepted_report(previous_report)
        source = render(OLD.read_text(), report)
        names = audit_render(source, OLD.read_text(), report)
        assert not (SESSION / 'verification.json').exists()
        if TARGET.exists():
            assert TARGET.read_text() == source, 'Existing target differs from deterministic render'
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
            'lean_names': len(names), 'old_lean_names': 114,
            'mathematical_statements': 14, 'proofs': 13,
            'bibliographic_entries': 15,
            'frozen_previous_manuscript_artifacts': len(manuscripts),
            'frozen_previous_verification_artifacts': len(prior['artifacts_sha256']),
            'frozen_v0_12_verification_artifacts':
                len(prior['frozen_previous_verification_artifacts_sha256']),
            'frozen_v0_11_verification_artifacts':
                len(prior['frozen_v0_11_verification_artifacts_sha256']),
            'frozen_v0_10_verification_artifacts':
                len(prior['frozen_v0_10_verification_artifacts_sha256']),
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
