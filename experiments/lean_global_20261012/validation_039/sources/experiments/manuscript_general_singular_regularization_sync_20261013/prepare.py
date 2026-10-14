#!/usr/bin/env python3
"""Prepare documentary manuscript 0.15 from immutable, certified 0.14.

``--draft`` writes only an uncertified source in this experiment directory.
The accepted mode requires the G038 global certificate and root's release
signal; it never renders a PDF or installs a certificate by itself.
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
OLD = REPO / 'manuscripts/degree_six/main_v0_14.tex'
OLD_SHA256 = 'd92c156166de6b8bc08d28f7a5285f9cec85c75922af14b09336e8ef76e50855'
OLD_PDF = OLD.with_suffix('.pdf')
OLD_PDF_SHA256 = '829e654eac5744652d7cb6c409ed45055d8cfcae84b48805e3266a5a82237cea'
TARGET = OLD.with_name('main_v0_15.tex')
DRAFT = SESSION / 'draft_main_v0_15.tex'
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_minimizer_extraction_sync_20261013/verification.json'
OLD_VERIFICATION_SHA256 = 'f12d84ae3274c15a846ab2f846db01795409460ed45f6ba4a6605fce39ec41ef'
G037 = REPO / 'experiments/lean_global_20261012/validation_037/verification.json'
G037_SHA256 = '700daebe2146c5973f22f79c24a1a485460bfa29acb5639a509b857487ee4882'
KEY = 'validation_038'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'

# Curated public signatures, all locally compiled. Global G038 audit follows.
NEW_NAMES = (
    'DegreeSix.GeneralTensor.amplitude_graph_mix',
    'DegreeSix.GeneralTensor.ig_energy_mix_bound',
    'DegreeSix.GeneralTensor.gh_ig_limit_feasible_mix',
    'DegreeSix.GeneralTensor.ig_energy_mix_tendsto',
    'DegreeSix.GeneralTensor.gh_ig_feasible_regularization',
    'DegreeSix.GeneralTensor.gh_ig_limit_feasible_permute_iff',
    'DegreeSix.GeneralTensor.ig_profile_energy_permute',
    'DegreeSix.GeneralTensor.exists_canonical_orientation',
    'DegreeSix.GeneralTensor.ig_oriented_canonical_increment_exists',
    'DegreeSix.GeneralTensor.ig_uniform_oriented_rational_recovery',
    'DegreeSix.GeneralTensor.ExceptionalKernel.exceptional_finiteness_counterexample',
    'DegreeSix.GeneralTensor.ExceptionalKernel.canonical_reference_cell',
    'DegreeSix.GeneralTensor.ExceptionalKernel.canonical_component_kernel_zero',
    'DegreeSix.GeneralTensor.ExceptionalKernel.canonical_uniform_contrast_energy',
    'DegreeSix.GeneralTensor.ExceptionalKernel.canonical_exceptional_kernel_witness',
)
NAME_MODULES = {
    NEW_NAMES[0]: 'GeneralTensorIGEnergyDomination',
    NEW_NAMES[1]: 'GeneralTensorIGEnergyDomination',
    NEW_NAMES[2]: 'GeneralTensorIGFeasibleMix',
    NEW_NAMES[3]: 'GeneralTensorIGSingularRegularization',
    NEW_NAMES[4]: 'GeneralTensorIGSingularRegularization',
    NEW_NAMES[5]: 'GeneralTensorIGOrientationTransport',
    NEW_NAMES[6]: 'GeneralTensorIGOrientationTransport',
    NEW_NAMES[7]: 'GeneralTensorIGCanonicalOrientation',
    NEW_NAMES[8]: 'GeneralTensorIGOrientedIncrement',
    NEW_NAMES[9]: 'GeneralTensorIGOrientedRecovery',
    NEW_NAMES[10]: 'GeneralTensorExceptionalKernelCounterexample',
    NEW_NAMES[11]: 'GeneralTensorExceptionalCanonicalKernel',
    NEW_NAMES[12]: 'GeneralTensorExceptionalCanonicalKernel',
    NEW_NAMES[13]: 'GeneralTensorExceptionalCanonicalKernel',
    NEW_NAMES[14]: 'GeneralTensorExceptionalCanonicalKernel',
}


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def replace_once(source, old, new):
    assert source.count(old) == 1, (old[:100], source.count(old))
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
    assert sha(OLD_PDF) == OLD_PDF_SHA256
    assert sha(OLD_VERIFICATION) == OLD_VERIFICATION_SHA256
    assert sha(G037) == G037_SHA256
    prior = read(OLD_VERIFICATION)
    assert prior['status'] == 'PASS_WSL_MANUSCRIPT_V0_14_GENERAL_MINIMIZER_LIMINF_SYNC'
    assert prior['version'] == '0.14-local'
    assert prior['lean_validation'] == str(G037.relative_to(REPO))
    assert prior['lean_validation_sha256'] == G037_SHA256
    assert len(prior['audited_lean_identifiers']) == 124
    assert len(set(prior['audited_lean_identifiers'])) == 124
    assert prior['all_14_mathematical_statements_and_13_proofs_preserved']
    assert prior['all_15_bibliographic_entries_preserved']
    assert len(prior['artifacts_sha256']) == 18
    assert len(prior['frozen_previous_manuscript_artifacts_sha256']) == 24
    for mapping in (prior['artifacts_sha256'],
                    prior['frozen_previous_manuscript_artifacts_sha256'],
                    prior['frozen_previous_verification_artifacts_sha256'],
                    prior['frozen_v0_12_verification_artifacts_sha256'],
                    prior['frozen_v0_11_verification_artifacts_sha256'],
                    prior['frozen_v0_10_verification_artifacts_sha256']):
        for relative, digest in mapping.items():
            assert sha(REPO / relative) == digest, relative
    manuscripts = dict(prior['frozen_previous_manuscript_artifacts_sha256'])
    for extension in ('tex', 'pdf'):
        relative = f'manuscripts/degree_six/main_v0_14.{extension}'
        manuscripts[relative] = prior['artifacts_sha256'][relative]
    assert len(manuscripts) == 26
    assert sum(len(prior[key]) for key in (
        'artifacts_sha256', 'frozen_previous_verification_artifacts_sha256',
        'frozen_v0_12_verification_artifacts_sha256',
        'frozen_v0_11_verification_artifacts_sha256',
        'frozen_v0_10_verification_artifacts_sha256')) == 128
    previous_report = read(G037)
    assert previous_report['status'].startswith('PASS_LEAN_')
    assert len(previous_report['builds']) == prior['lean_modules'] == 410
    assert len(previous_report['axiom_audit']) == prior['lean_audited_declarations'] == 2576
    assert set(prior['audited_lean_identifiers']) <= set(previous_report['axiom_audit'])
    return previous_report, prior, manuscripts


def accepted_report(previous_report):
    assert REPORT.is_file(), 'Root G038 acceptance certificate is required'
    report = read(REPORT)
    assert report['status'].startswith('PASS_LEAN_')
    assert report['prior_validation'] == str(G037.relative_to(REPO))
    assert report['prior_validation_sha256'] == G037_SHA256
    assert len(report['builds']) > len(previous_report['builds'])
    assert len(report['axiom_audit']) == report['audited_declarations']
    assert report['audited_declarations'] > len(previous_report['axiom_audit'])
    assert report['preserved_compiled_modules'] == len(previous_report['builds'])
    assert report['freshly_recompiled_modules'] == len(report['builds']) - len(previous_report['builds'])
    assert report['new_audited_declarations'] == len(report['axiom_audit']) - len(previous_report['axiom_audit'])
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
    assert len(NEW_NAMES) == len(set(NEW_NAMES)) == len(NAME_MODULES)
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for module in set(NAME_MODULES.values()):
        name = f'DegreeSix.{module}'
        path = f'formal/degree_six/DegreeSix/{module}.lean'
        assert report['builds'][name]['returncode'] == 0
        assert report['source_sha256'][path] == sha(REPO / path), path
    return report


def table_row(description, names, label):
    middle = r'\par' + '\n'
    return (description + '\n&\n' + middle.join(r'\path{' + n + '}' for n in names) +
            '\n&\n' + label + '.\n' + r'\\[1ex]' + '\n')


def render(previous, report=None):
    """Insert documentary coverage strictly outside old proof and theorem blocks."""
    assert previous == OLD.read_text() and sha(OLD) == OLD_SHA256
    version = '0.15-local'
    source = replace_once(previous, 'Version de travail locale 0.14-local',
                          f'Version de travail locale {version}')
    status = ('en préparation avant le certificat Lean G038 global' if report is None
              else 'synchronisée avec le certificat Lean G038 accepté')
    source = replace_once(source,
        "Cette version 0.14-local est synchronisée avec le certificat Lean G037 accepté. "
        "Les quatorze énoncés, treize preuves et quinze références antérieurs sont "
        "conservés littéralement. G037 extrait des sous-suites de vrais minimiseurs "
        "et démontre un minorant variationnel du liminf dans chaque classe de résidus, "
        "avec une famille finie de profils choisie une fois pour le format. La borne "
        "limsup, la limite entière complète par classe, le raccord causal général et "
        "l'antériorité restent ouverts. Aucun nouvel énoncé du corps historique ni "
        "revendication de nouveauté ou de publication n'est ajouté.",
        f"Cette version {version} est {status}. Les quatorze énoncés, treize preuves "
        "et quinze références antérieurs sont conservés littéralement. G038 "
        "formalise la régularisation énergétique étendue, le transport des "
        "orientations hautes et le noyau du témoin exceptionnel. Les seules "
        "récupérations entières retenues gardent leurs graines et périodes "
        "explicites. Le limsup général, la limite entière complète par classe, "
        "le raccord causal général et l'antériorité restent ouverts. Aucun "
        "nouvel énoncé historique ni revendication de nouveauté ou de "
        "publication n'est ajouté.")

    old_certificate = (
        'Le certificat accepté le plus récent est G037: il couvre $410$ modules et '
        '$2576$ déclarations auditées, dont $38$ nouvelles depuis G036. Les $395$ '
        'modules de G036 sont conservés avec leurs objets et journaux; $15$ nouveaux '
        'modules ont été recompilés. Les $44$ commandes de génération et $9$ '
        'dépendances sont contrôlées. Les anciens modules ne sont pas présentés '
        'comme intégralement recompilés. Le rapport contient les empreintes et '
        'les axiomes de chaque déclaration.')
    if report is None:
        certificate = ('Le certificat accepté le plus récent reste G037 ($410$ modules, '
            '$2576$ déclarations auditées). G038 attend son rejeu global et son '
            'certificat; les lignes G038 ci-dessous sont documentaires et '
            'provisoires. Aucun compteur G038 n\'est encore attribué. ')
    else:
        certificate = (f'Le certificat accepté le plus récent est G038: il couvre '
            f'${len(report["builds"])}$ modules et '
            f'${report["audited_declarations"]}$ déclarations auditées, dont '
            f'${report["new_audited_declarations"]}$ nouvelles depuis G037. '
            f'Les ${report["preserved_compiled_modules"]}$ modules de G037 '
            f'sont conservés avec leurs objets et journaux; '
            f'${report["freshly_recompiled_modules"]}$ nouveaux modules ont '
            f'été recompilés. Les ${len(report["generation"])}$ commandes de '
            f'génération et ${len(report["dependencies"])}$ dépendances sont '
            'contrôlées. Les anciens modules ne sont pas présentés comme '
            'intégralement recompilés. ')
    source = replace_once(source, old_certificate,
        certificate + 'Le rapport contient les empreintes et les axiomes de chaque déclaration.')
    audit = ("L'audit G038 reste en attente; cette version brouillon ne tient pas "
             "lieu de certificat. " if report is None else
             "L'audit G038 exclut les avertissements, \\texttt{sorry}, "
             "\\texttt{admit}, \\texttt{native\\_decide} et tout nouvel axiome "
             "mathématique; les empreintes et axiomes de chaque déclaration "
             "figurent dans le certificat. ")
    source = replace_once(source, "L'audit G037 exclut", audit + "L'audit G037 exclut")

    row1 = table_row(
        ('G038, régularisation sur une même fibre IG: pour $0\\le\\eta<1$, '
         'la faisabilité du mélange est préservée et son énergie étendue '
         'converge vers $\\Phi(B,\\delta)$ lorsque $\\eta\\to0$, y compris '
         'si cette valeur vaut $+\\infty$. Aucune connexité n\'est demandée.'),
        NEW_NAMES[:5], 'G038')
    row2 = table_row(
        ('G038, orientations et retour entier conditionnel: des permutations '
         'indépendantes alignent les groupes hauts par mode. Une période '
         'canonique suffisante précède toutes les graines naturelles GH et '
         'cibles IG rationnelles; un retour sur leur classe conserve le '
         'profil et borne les offsets cellule par cellule.'),
        NEW_NAMES[5:10], 'G038')
    row3 = table_row(
        ('G038, cas singulier $T=2,m=4,r=2$: une graine naturelle GH '
         'structurée possède un profil centré de test, sans minimalité '
         'affirmée. La référence canonique est uniforme sur huit cellules '
         'croisées; son noyau réel diffère du contraste uniforme. Un '
         'couplage singulier faisable a une énergie infinie.'),
        NEW_NAMES[10:15], 'G038')
    source = replace_once(source,
        'G037.\n' + r'\\[1ex]' + '\nFCL-083:',
        'G037.\n' + r'\\[1ex]' + '\n' + row1 + row2 + row3 + 'FCL-083:')

    new_explanation = (
        r'\paragraph{Régularisation singulière et orientations (G038).}' + '\n'
        "Soit $\\mathcal F_h$ une fibre IG fermée et $B,B_0\\in\\mathcal F_h$, "
        "avec $B_0\\ge0$. Pour $B_\\eta=(1-\\eta)B+\\eta B_0$ et "
        "$0\\le\\eta<1$, les contraintes de masse, marges, support et degrés "
        "restent exactes. La forme quadratique est linéaire en $B$; "
        "$\\operatorname{Graph}_{B_\\eta}(x)\\ge"
        "(1-\\eta)\\operatorname{Graph}_B(x)$ pour tout test centré. "
        "Si $\\Phi(B,\\delta)\\le L<+\\infty$, le contrôle énergétique "
        "donne $\\Phi(B_\\eta,\\delta)\\le L/(1-\\eta)$. En combinant "
        "cette borne à la semi-continuité inférieure G037, Lean établit, "
        "pour toute suite ou filtre $\\eta\\to0$ restant finalement dans "
        "$[0,1)$, $\\Phi(B_\\eta,\\delta)\\to\\Phi(B,\\delta)$ dans "
        "les réels étendus, y compris lorsque l'énergie vaut $+\\infty$. "
        "La preuve ne suppose ni inverse de la forme, ni positivité stricte "
        "des cellules, ni connexité du support.\n\n"
        "Les relabelages agissent séparément dans chaque mode. Une famille "
        "de permutations transporte le domaine entier, les contraintes IG, "
        "les profils et l'énergie sans changer la question variationnelle; "
        "des bijections des fibres haute et basse alignent ensuite tout "
        "choix de $r$ hauts par mode sur un même ensemble canonique. En "
        "transportant la référence et l'incrément canoniques, elle donne "
        "un incrément naturel de période $P>0$ dépendant du seul ensemble "
        "canonique, avec marges, support et degrés de couche exacts. Elle "
        "ne choisit aucun minimiseur ni aucune graine. "
        "Dans le témoin $T=2,m=4,r=2$, une vraie graine naturelle à $q=16$ "
        "satisfait marges, support et profil GH, sans assertion de minimalité. "
        "La référence canonique prend la valeur $1/2$ sur les huit cellules "
        "croisées et zéro ailleurs. La direction de composante $x_K$ y "
        "satisfait $\\operatorname{Graph}_{B_0}(x_K)=0$ et "
        "$\\delta\\cdot x_K=0$, tandis que le contraste haut uniforme a "
        "énergie quadratique $4$. Un autre couplage faisable, singulier, "
        "porte une direction $x$ de coût nul avec $\\delta\\cdot x=-2$; "
        "son énergie physique est donc $+\\infty$ à la vraie pente GH "
        "$c=1/2$. Cela réfute la finitude automatique de l'énergie sur "
        "toute fibre et ne prétend pas que $B_0$ soit connexe.\n\n"
        "Enfin, pour chaque format $m,T,r$ fixé, Lean construit une période "
        "canonique suffisante $P>0$ avant le choix de $q_0$, des groupes "
        "hauts indépendants par mode, d'une vraie graine naturelle $A_0$ "
        "de structure GH à $q_0\\ge2mT$ et d'une cible rationnelle $B$ "
        "IG-faisable sur la même fibre. Il construit alors un tenseur naturel "
        "à chaque $q\\ge q_0$ avec $q\\equiv q_0\\pmod P$, de même profil "
        "centré que $A_0$, dont les cellules normalisées convergent vers "
        "$B$ et dont les offsets $|A_e-qB_e|$ sont bornés par une même "
        "constante finie. La graine n'est pas créée par ce théorème et "
        "n'est pas requise minimale. Cette récupération de cible rationnelle "
        "ne prouve pas le limsup de la norme tensorielle pour tous les "
        "profils, ni la limite entière par classe.\n\n")
    source = replace_once(source,
        'La clé ALG001 renvoie à\n', new_explanation + 'La clé ALG001 renvoie à\n')
    source = replace_once(source,
        'Le lot G036 renvoie à \\path{validation_036} et le lot G037 accepté renvoie '
        'à \\path{validation_037} dans le même dossier; les clés historiques '
        'conservent leur portée propre.',
        ('Les lots G036 et G037 renvoient respectivement à \\path{validation_036} '
         'et \\path{validation_037}; ' +
         ('G038 est encore en attente de certificat.' if report is None else
          'G038 accepté renvoie à \\path{validation_038}.') +
         ' Les clés historiques conservent leur portée propre.'))
    source = replace_once(source,
        "L'audit d'antériorité est conservé sans élargissement:",
        "G038 ajoute la préservation des contraintes IG et la convergence de l'énergie "
        "étendue sous mélange, le transport indépendant des orientations, "
        "le retour entier conditionnel vers une cible rationnelle et le "
        "calcul exact du noyau canonique exceptionnel. Il ne conclut "
        "ni à la finitude de l'énergie sur toute fibre, ni au limsup général, "
        "ni à la limite entière par classe, ni au raccord causal général.\n\n"
        "L'audit d'antériorité est conservé sans élargissement:")
    assert protected_parts(source) == protected_parts(previous)
    return source


def audit_render(source, previous, report=None):
    assert source == render(previous, report)
    assert protected_parts(source) == protected_parts(previous)
    old_names = read(OLD_VERIFICATION)['audited_lean_identifiers']
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    split_index = old_names.index('DegreeSix.HistoricalVarianceCounterexample.integer_variance_lower')
    assert names == old_names[:split_index] + list(NEW_NAMES) + old_names[split_index:]
    assert len(names) == len(set(names)) == 124 + len(NEW_NAMES)
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
    else:
        for name, module in NAME_MODULES.items():
            path = REPO / f'formal/degree_six/DegreeSix/{module}.lean'
            identifier = name.rsplit('.', 1)[-1]
            assert re.search(r'^(?:theorem|def|abbrev) ' + re.escape(identifier) +
                             r'(?:\s|\{)', path.read_text(), re.M), name
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert source.count('0.15-local') >= 2
    assert '\ufffd' not in source and '\t' not in source
    assert r'\\path{' not in source and r'\\Q' not in source
    return names


def next_folder(prefix):
    ids = [int(p.name[len(prefix):]) for p in SESSION.glob(prefix + '[0-9][0-9][0-9]')]
    folder = SESSION / f'{prefix}{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] in ([KEY], ['--draft']), 'Use --draft or accepted G038 key'
    if sys.argv[1:] == ['--draft']:
        frozen_baseline()
        source = render(OLD.read_text(), None)
        names = audit_render(source, OLD.read_text(), None)
        DRAFT.write_text(source)
        print(json.dumps({'status': 'DRAFT_UNCERTIFIED_G038',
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
            'lean_names': len(names), 'old_lean_names': 124,
            'mathematical_statements': 14, 'proofs': 13,
            'bibliographic_entries': 15,
            'frozen_previous_manuscript_artifacts': len(manuscripts),
            'frozen_previous_verification_artifacts': len(prior['artifacts_sha256']),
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
