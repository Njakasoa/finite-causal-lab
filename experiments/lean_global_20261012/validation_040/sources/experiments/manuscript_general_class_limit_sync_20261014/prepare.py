#!/usr/bin/env python3
"""Prepare manuscript 0.16 from immutable 0.15; final mode needs root release."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import re
import sys
import traceback

SESSION = Path(__file__).resolve().parent
REPO = SESSION.parents[1]
OLD = REPO / 'manuscripts/degree_six/main_v0_15.tex'
OLD_SHA256 = '29b2b9d48cebef88c9d1781f36fbc3762666bc5c026c51298cc2a7eedf929b9b'
OLD_PDF = OLD.with_suffix('.pdf')
OLD_PDF_SHA256 = '7a6dc67d26512384ecf625f24ac657f5ac4fc510efac13a077bb3b15a1cc4556'
TARGET = OLD.with_name('main_v0_16.tex')
DRAFT = SESSION / 'draft_main_v0_16.tex'
OLD_VERIFICATION = REPO / 'experiments/manuscript_general_singular_regularization_sync_20261013/verification.json'
OLD_VERIFICATION_SHA256 = '9c980a255e8a9c90f43db214e093cf28a50dcbfaded76f6abe076e0aefa039d5'
G038 = REPO / 'experiments/lean_global_20261012/validation_038/verification.json'
G038_SHA256 = '9fcb601bd4b8bc1e5aed52b297c2e6ca810fa922935d76eee9ba5d0480a20c6a'
KEY = 'validation_039'
REPORT = REPO / 'experiments/lean_global_20261012' / KEY / 'verification.json'
RELEASE = SESSION / 'root_release.json'
EXPECTED_STATUS = 'PASS_LEAN_GENERAL_RATIONAL_DENSITY_AND_CLASS_LIMIT'
NEW_NAMES = (
    'DegreeSix.RationalAffine.nonnegative_affine_fiber_sequence',
    'DegreeSix.GeneralTensor.gh_ig_rational_density_sequence',
    'DegreeSix.GeneralTensor.gh_ig_rational_density_relative_approx',
    'DegreeSix.GeneralTensor.gh_ig_rational_energy_density_sequence',
    'DegreeSix.GeneralTensor.gh_ig_positive_rational_energy_approx',
    'DegreeSix.GeneralTensor.gh_row_maximizer_q4_of_positive_limit',
    'DegreeSix.GeneralTensor.admissible_normalized_amplitude_representation',
    'DegreeSix.GeneralTensor.inverse_amplitude_bound_of_scaled_ratio',
    'DegreeSix.GeneralTensor.singular_ig_true_norm_eventual_upper',
    'DegreeSix.GeneralTensor.gh_norm_eventual_upper_from_positive_limit',
    'DegreeSix.GeneralTensor.gh_uniform_class_seed_rational_recovery',
    'DegreeSix.GeneralTensor.gh_uniform_class_integer_upper_of_positive_rational_targets',
    'DegreeSix.GeneralTensor.gh_exceptional_class_variational_zero',
    'DegreeSix.GeneralTensor.gh_global_class_variational_limit_regular',
    'DegreeSix.GeneralTensor.gh_global_class_variational_limit',
)
NAME_MODULES = dict(zip(NEW_NAMES, (
    'GeneralRationalAffineDensity', 'GeneralTensorIGRationalDensity',
    'GeneralTensorIGRationalDensity', 'GeneralTensorIGRationalEnergy',
    'GeneralTensorIGPositiveApproximation', 'GeneralTensorGHAmplitudeLocalization',
    'GeneralTensorMaximizerAmplitudeRepresentation', 'GeneralTensorMaximizerAmplitudeBounds',
    'GeneralTensorMaximizerIGUpper', 'GeneralTensorGHNormLimsup',
    'GeneralTensorGHClassUpper', 'GeneralTensorGHClassUpper',
    'GeneralTensorGHClassLimit', 'GeneralTensorGHClassLimit', 'GeneralTensorGHClassLimit',
)))


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read(path):
    return json.loads(path.read_text())


def replace_once(source, old, new):
    assert source.count(old) == 1, (old[:100], source.count(old))
    return source.replace(old, new, 1)


def protected_parts(source):
    pieces = re.findall(r'\\begin\{(theorem|proposition|lemma|corollary|proof)\}(.*?)\\end\{\1\}', source, re.S)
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
    assert sha(G038) == G038_SHA256
    prior = read(OLD_VERIFICATION)
    assert prior['status'] == 'PASS_WSL_MANUSCRIPT_V0_15_GENERAL_SINGULAR_REGULARIZATION_SYNC'
    assert prior['version'] == '0.15-local'
    assert prior['lean_validation'] == str(G038.relative_to(REPO))
    assert prior['lean_validation_sha256'] == G038_SHA256
    assert len(prior['audited_lean_identifiers']) == len(set(prior['audited_lean_identifiers'])) == 139
    assert prior['all_14_mathematical_statements_and_13_proofs_preserved']
    assert prior['all_15_bibliographic_entries_preserved']
    artifact_keys = ('artifacts_sha256', 'frozen_previous_verification_artifacts_sha256',
                     'frozen_v0_13_verification_artifacts_sha256',
                     'frozen_v0_12_verification_artifacts_sha256',
                     'frozen_v0_11_verification_artifacts_sha256',
                     'frozen_v0_10_verification_artifacts_sha256')
    assert [len(prior[k]) for k in artifact_keys] == [27, 18, 17, 35, 25, 33]
    assert sum(len(prior[k]) for k in artifact_keys) == 155
    for key in artifact_keys + ('frozen_previous_manuscript_artifacts_sha256',):
        for relative, digest in prior[key].items():
            assert sha(REPO / relative) == digest, relative
    manuscripts = dict(prior['frozen_previous_manuscript_artifacts_sha256'])
    assert len(manuscripts) == 26
    for extension in ('tex', 'pdf'):
        relative = f'manuscripts/degree_six/main_v0_15.{extension}'
        manuscripts[relative] = prior['artifacts_sha256'][relative]
    assert len(manuscripts) == 28
    previous = read(G038)
    assert previous['status'].startswith('PASS_LEAN_')
    assert len(previous['builds']) == prior['lean_modules'] == 421
    assert len(previous['axiom_audit']) == prior['lean_audited_declarations'] == 2681
    assert set(prior['audited_lean_identifiers']) <= set(previous['axiom_audit'])
    return previous, prior, manuscripts


def accepted_report(previous):
    assert RELEASE.is_file(), 'Explicit root PASS release is required before final preparation or rendering'
    release = read(RELEASE)
    assert release['status'] == 'ROOT_RELEASE_G039'
    assert REPORT.is_file(), 'Accepted G039 global verification is required'
    assert release['lean_validation_sha256'] == sha(REPORT)
    report = read(REPORT)
    assert report['status'] == EXPECTED_STATUS
    assert report['prior_validation'] == str(G038.relative_to(REPO))
    assert report['prior_validation_sha256'] == G038_SHA256
    assert len(report['builds']) == 434
    assert len(report['axiom_audit']) == report['audited_declarations'] == 2761
    assert report['preserved_compiled_modules'] == len(previous['builds']) == 421
    assert report['freshly_recompiled_modules'] == 13
    assert report['new_audited_declarations'] == 80
    assert report['allowed_logical_axioms'] == previous['allowed_logical_axioms']
    assert report['dependencies'] == previous['dependencies']
    assert report['source_preservation']
    assert report['novelty_established'] is False and report['external_publication'] is False
    for module, old in previous['builds'].items():
        new = report['builds'][module]
        assert old['returncode'] == new['returncode'] == 0, module
        assert old['olean_sha256'] == new['olean_sha256'], module
        assert old['log_sha256'] == new['log_sha256'], module
    for name, axioms in previous['axiom_audit'].items():
        assert report['axiom_audit'].get(name) == axioms, name
    for relative, digest in previous['source_sha256'].items():
        assert report['source_sha256'].get(relative) == digest, relative
    assert set(NEW_NAMES) <= set(report['axiom_audit'])
    for module in set(NAME_MODULES.values()):
        path = f'formal/degree_six/DegreeSix/{module}.lean'
        assert report['builds'][f'DegreeSix.{module}']['returncode'] == 0
        assert report['source_sha256'][path] == sha(REPO / path), path
    return report


def table_row(description, names):
    return (description + '\n&\n' + ('\\par\n').join(r'\path{' + n + '}' for n in names) +
            '\n&\nG039.\n' + r'\\[1ex]' + '\n')


def render(previous, report=None):
    assert previous == OLD.read_text() and sha(OLD) == OLD_SHA256
    source = replace_once(previous, 'Version de travail locale 0.15-local', 'Version de travail locale 0.16-local')
    source = replace_once(source, r'\date{13 octobre 2026}', r'\date{14 octobre 2026}')
    old_intro = next(line for line in source.splitlines() if line.startswith('Cette version 0.15-local'))
    status = ('en préparation avant le certificat Lean G039 global' if report is None else
              'synchronisée avec le certificat Lean G039 accepté')
    intro = (f'Cette version 0.16-local est {status}. Les quatorze énoncés, treize preuves '
             'et quinze références antérieurs sont conservés littéralement. G039 ajoute la '
             'densité affine rationnelle exacte avec conservation du support et convergence '
             "de l'énergie étendue, puis la régularisation positive et le contrôle de la vraie "
             'norme, bords inclus. Une famille uniforme de profils et une période positive '
             'précèdent toutes les classes de résidus; leur minimum variationnel effectivement '
             "ensemencé est fini, atteint et égal à la limite du vrai écart entier scalé. "
             'Le critère complet du noyau, la positivité des classes obstructives, les '
             'conséquences générales et le raccord causal restent ouverts. Aucun nouvel '
             'énoncé historique ni revendication de nouveauté ou de publication n\'est ajouté.')
    source = replace_once(source, old_intro, intro)
    old_certificate = next(line for line in source.splitlines() if line.startswith('Le certificat accepté le plus récent est G038:'))
    if report is None:
        certificate = ('Le certificat accepté le plus récent reste G038 ($421$ modules, '
                       '$2681$ déclarations auditées). G039 attend son rejeu global et son '
                       'certificat; les lignes G039 de ce brouillon sont documentaires '
                       'et provisoires. Aucun compteur G039 n\'est encore certifié.')
        audit = "L'audit G039 reste en attente; cette version brouillon ne tient pas lieu de certificat. "
    else:
        certificate = (f'Le certificat accepté le plus récent est G039: il couvre '
                       f'${len(report["builds"])}$ modules et ${report["audited_declarations"]}$ '
                       f'déclarations auditées, dont ${report["new_audited_declarations"]}$ nouvelles '
                       f'depuis G038. Les ${report["preserved_compiled_modules"]}$ modules de G038 '
                       'sont conservés avec leurs objets et journaux; '
                       f'${report["freshly_recompiled_modules"]}$ nouveaux modules ont été recompilés. '
                       f'Les ${len(report["generation"])}$ commandes de génération et '
                       f'${len(report["dependencies"])}$ dépendances sont contrôlées. '
                       'Les anciens modules ne sont pas présentés comme intégralement recompilés. '
                       'Le rapport contient les empreintes et les axiomes de chaque déclaration.')
        audit = ("L'audit G039 exclut les avertissements, \\texttt{sorry}, \\texttt{admit}, "
                 "\\texttt{native\\_decide} et tout nouvel axiome mathématique; les empreintes "
                 "et axiomes de chaque déclaration figurent dans le certificat. ")
    source = replace_once(source, old_certificate, certificate)
    source = replace_once(source, "L'audit G038 exclut", audit + "L'audit G038 exclut")
    rows = table_row(
        "G039, densité affine IG exacte: toutes cibles faisables réelles admettent des "
        "approximants rationnels conservant chaque équation et chaque zéro, avec convergence "
        "de l'énergie EReal, $+\\infty$ inclus. Une cible d'énergie finie admet aussi des "
        "cibles rationnelles positives sur le support dominant d'énergie arbitrairement proche.", NEW_NAMES[:5])
    rows += table_row(
        "G039, formats réguliers, vraie norme bords inclus: les vrais maximiseurs sont localisés avec un "
        "contrôle en $q^4$ du déplacement quadratique probabiliste; leur représentation normalisée "
        "exacte et ses coordonnées inverses bornées donnent le majorant IG de la norme. "
        "Aucun cluster de maximiseur n'est fourni comme prémisse.", NEW_NAMES[5:10])
    rows += table_row(
        "G039, limite entière par classe: une famille uniforme de profils et une période "
        "positive sont choisies avant le résidu. Le minimum énergétique effectivement "
        "ensemencé est fini et atteint, et le vrai $q^3(M_q-\\lambda_q)$ converge vers lui "
        "le long de toute suite divergente de la classe. Le cas $T=2$ à reste nul a "
        "exactement la valeur zéro.", NEW_NAMES[10:15])
    source = replace_once(source, 'G038.\n' + r'\\[1ex]' + '\nFCL-083:',
                          'G038.\n' + r'\\[1ex]' + '\n' + rows + 'FCL-083:')
    updates = (
        ('la limite IG générale reste ouverte.', 'au seul stade G034, la limite IG générale restait ouverte.'),
        ('Les limites énergétiques IG générales, les faces singulières et le pont causal restent ouverts.',
         'Au seul stade G035, les limites énergétiques IG générales, les faces singulières et le pont causal restaient ouverts.'),
        ("La limite de l'énergie IG pour les vrais minima par classe, les supports singuliers, la régularisation et le pont causal général restent ouverts.",
         "Au seul stade G035, la limite de l'énergie IG pour les vrais minima par classe, les supports singuliers, la régularisation et le pont causal général restaient ouverts."),
        ('Le majorant limsup, la régularisation complète, la limite intégrale FCL-075 et le pont causal général FCL-073 restent ouverts.',
         'Au seul stade G036, le majorant limsup, la régularisation complète, la limite intégrale FCL-075 et le pont causal général FCL-073 restaient ouverts.'),
        ("Aucune graine n'est transportée vers toutes les tailles, tous les profils ne sont pas récupérés, et ni limsup, ni limite complète par classe, ni période minimale, ni positivité stricte des cellules d'une limite singulière, ni nouveau résultat causal ne sont déduits.",
         "La portée propre de G037 ne transportait aucune graine vers toutes les tailles et ne déduisait ni limsup, ni limite complète par classe, ni période minimale, ni positivité stricte des cellules d'une limite singulière, ni nouveau résultat causal. Le raccord G039 ci-dessous utilise seulement les paires effectivement ensemencées de cette famille."),
        ('Cette récupération de cible rationnelle ne prouve pas le limsup de la norme tensorielle pour tous les profils, ni la limite entière par classe.',
         'Cette seule récupération G038 de cible rationnelle ne prouvait pas le limsup de la norme tensorielle pour tous les profils, ni la limite entière par classe; ces bornes sont raccordées dans G039 ci-dessous.'),
        ("Les constantes historiques EC.1 et le seuil original de FCL-071, la limite exacte de l'écart entier, le causal IG, NP53.3--6, le degré minimal du témoin, la hauteur, le rayon, Presburger et l'antériorité restent ouverts.",
         "Les constantes historiques EC.1 et le seuil original de FCL-071, le causal IG, NP53.3--6, le degré minimal du témoin, la hauteur, le rayon, Presburger et l'antériorité restent ouverts. La limite de l'écart entier, encore ouverte au stade G033, est obtenue par G039 dans la portée de classe précisée ci-dessus."),
        ('FCL-075 reste partiel : la limite énergétique des vrais minima par classe, les supports singuliers, la régularisation et les autres obligations générales restent ouverts.',
         'FCL-075 reste partiel malgré la limite énergétique des vrais minima par classe désormais compilée : le critère complet du noyau et sa pseudo-inverse, la positivité des classes obstructives, les inverse-puissances et les correspondances D6 et opérationnelles complètes restent à raccorder.'),
        ('FCL-073 et FCL-075 intégral restent ouverts : le limsup, la récupération de tous les profils, la régularisation complète, la limite entière par classe et le raccord causal général ne sont pas établis.',
         'G038 ajoute la régularisation singulière et le retour rationnel orienté; G039 ferme ensuite le limsup et la limite entière par classe en construisant des cibles rationnelles positives à énergie presque minimale. FCL-073 et FCL-075 intégraux restent ouverts dans leurs autres obligations, notamment le raccord causal général.'),
        ("La classification des optima PB généraux à petit $q$, les limites de l'écart entier et les résultats opérationnels généraux hors D6 restent ouverts.",
         "La classification des optima PB généraux à petit $q$ et les résultats opérationnels généraux hors D6 restent ouverts. Les limites de l'écart entier n'étaient pas fournies par G028 seul; elles sont maintenant données par le théorème de classe G039."),
        ("Il ne conclut ni à la finitude de l'énergie sur toute fibre, ni au limsup général, ni à la limite entière par classe, ni au raccord causal général.",
         "La portée propre de G038 ne concluait ni à la finitude de l'énergie sur toute fibre, ni au limsup général, ni à la limite entière par classe, ni au raccord causal général. G039 établit les deux bornes et la limite de classe; aucune finitude universelle des énergies ou conclusion causale générale n'en découle."),
    )
    for old, new in updates:
        source = replace_once(source, old, new)
    new_prose = r'''\paragraph{Densité exacte et approximation positive (G039).}
Pour toute cible $B\in\mathcal F_h$, Lean construit une suite rationnelle dans
la même fibre affine, conservant exactement les cellules nulles de $B$ et
la positivité de ses autres cellules. Les coefficients du système rationnel
sont construits depuis les vraies contraintes IG; aucune base rationnelle
du noyau n'est une prémisse. Les cellules et les énergies convergent vers
celles de $B$, l'énergie étant prise dans les réels étendus, $+\infty$ inclus.
Une version relative donne $|B'_e-B_e|\le\varepsilon B_e$ et donc
$\operatorname{Graph}_{B'}\ge(1-\varepsilon)\operatorname{Graph}_B$.
Si $\Phi(B,\delta)\le L<+\infty$, le même contrôle donne
$\Phi(B',\delta)\le L/(1-\varepsilon)$ pour $0<\varepsilon<1$.

La référence canonique et les permutations construites fournissent une cible
faisable $B_0$ uniformément positive sur le support dominant: la couche $k$
seule lorsque le reste est nul, et les deux couches $k,k+1$ sinon. Mélanger
$B$ avec $B_0$, puis rationaliser dans la fibre exacte, donne pour chaque
$\tau>0$ un couplage rationnel positif sur ce support d'énergie au plus
$L+\tau$. Aucune énergie finie de $B_0$, connexité de son support ou minimalité
d'une graine n'est supposée.

\paragraph{Majorant de la vraie norme et limite de classe (G039).}
Le domaine de la norme garde $T$ vecteurs indépendants non négatifs de norme
$\ell_T$ unitaire, bords inclus. Dans les formats réguliers, les cellules
limites dominantes strictement positives et les offsets entiers bornés
localisent tous les vrais maximiseurs: $q^4$ fois leur déplacement quadratique
en coordonnées probabilistes à la référence scalaire est borné. Tout concurrent admissible possède une
représentation normalisée exacte, et les coordonnées inverses des maximiseurs
sont alors bornées. La compacité de ces coordonnées et l'expansion d'amplitude
raccordent le majorant au supremum IG. Les maximiseurs et leurs clusters sont
construits dans la preuve; aucune convergence de maximiseur ni majoration de
la norme cherchée n'est postulée.

Fixons $m,T\ge2$ et $0<r<m$. Ici $M_q$ minimise la vraie norme sur tous
les tenseurs naturels de masse $mq+r$, tandis que $\lambda_q$ autorise les
cellules réelles non négatives et conserve des marges naturelles.
Lean choisit un seul $D\ge0$, une famille finie
de profils centrés et une période suffisante $P>0$ avant tout résidu $s<P$.
Sur les paires possédant une vraie graine naturelle GH de cette classe,
le minimum $\mathcal C_{P,s,D}$ défini plus haut est fini, atteint par un vrai
couplage faisable et un profil effectivement ensemencé, et vérifie
\[
 \forall(q_n)\subset\N,\quad q_n\longrightarrow\infty,\quad
 q_n\equiv s\pmod P\ \text{finalement}
 \quad\Longrightarrow\quad
 q_n^3(M_{q_n}-\lambda_{q_n})\longrightarrow\mathcal C_{P,s,D}.
\]
Le minimiseur variationnel lui-même peut être singulier et irrationnel; la
positivité et la rationalité sont construites pour les cibles approchantes du
majorant. La période précède également les graines et les cibles rationnelles
utilisées pour ce majorant. Les récupérations conservent marges, support et profil
centré avec offsets bornés; leurs tenseurs et leurs graines ne sont pas
supposés minimiseurs. Le liminf G037 et ce majorant donnent l'égalité de
limite pour toute suite divergente de la classe, sans sélectionner un cluster
dans l'énoncé terminal. Au cas $T=2$ à reste nul, le vrai minimum entier est
exactement le minimum relaxé à toute taille positive, et
$\mathcal C_{P,s,D}=0$; cette branche n'utilise pas de coercivité de support.
La période n'est pas annoncée minimale et le théorème ne classe pas les
minimiseurs à taille finie ni les optima PB à petit $q$.

'''
    source = replace_once(source, 'La clé ALG001 renvoie à\n', new_prose + 'La clé ALG001 renvoie à\n')
    source = replace_once(source, 'G038 accepté renvoie à \\path{validation_038}.',
                          'G038 accepté renvoie à \\path{validation_038}; ' +
                          ('G039 attend encore son certificat.' if report is None else
                           'G039 accepté renvoie à \\path{validation_039}.'))
    assert protected_parts(source) == protected_parts(previous)
    return source


def audit_render(source, previous, report=None):
    assert source == render(previous, report)
    assert protected_parts(source) == protected_parts(previous)
    old_names = read(OLD_VERIFICATION)['audited_lean_identifiers']
    names = re.findall(r'\\path\{(DegreeSix\.[^}]+)\}', source)
    split_index = old_names.index('DegreeSix.HistoricalVarianceCounterexample.integer_variance_lower')
    assert names == old_names[:split_index] + list(NEW_NAMES) + old_names[split_index:]
    assert len(names) == len(set(names)) == 154
    if report is not None:
        assert set(names) <= set(report['axiom_audit'])
    else:
        for name, module in NAME_MODULES.items():
            path = REPO / f'formal/degree_six/DegreeSix/{module}.lean'
            identifier = name.rsplit('.', 1)[-1]
            assert re.search(r'^(?:theorem|def|abbrev) ' + re.escape(identifier) + r'(?:\s|\{)', path.read_text(), re.M), name
    labels = re.findall(r'\\label\{([^}]+)\}', source)
    assert len(labels) == len(set(labels))
    assert set(re.findall(r'\\(?:eqref|ref)\{([^}]+)\}', source)) <= set(labels)
    assert source.count('0.16-local') >= 2
    assert '\ufffd' not in source and '\t' not in source
    assert r'\\path{' not in source and r'\\Q' not in source
    return names


def next_folder(prefix):
    ids = [int(p.name[len(prefix):]) for p in SESSION.glob(prefix + '[0-9][0-9][0-9]')]
    folder = SESSION / f'{prefix}{max(ids, default=0) + 1:03d}'
    folder.mkdir()
    return folder


def main():
    assert sys.argv[1:] in ([KEY], ['--draft'])
    try:
        previous_report, prior, manuscripts = frozen_baseline()
        if sys.argv[1:] == ['--draft']:
            source = render(OLD.read_text(), None)
            names = audit_render(source, OLD.read_text(), None)
            DRAFT.write_text(source)
            folder = next_folder('draft_attempt')
            (folder / DRAFT.name).write_text(source)
            result = {'status': 'DRAFT_UNCERTIFIED_G039', 'source': str(DRAFT.relative_to(REPO)),
                      'sha256': sha(DRAFT), 'lean_names': len(names),
                      'frozen_manuscripts': len(manuscripts), 'frozen_verification_artifacts': 155}
            (folder / 'draft.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
            print(json.dumps(result, ensure_ascii=False))
            return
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
        result = {'status': 'CERTIFICATE_SYNCHRONIZED', 'source': str(TARGET.relative_to(REPO)),
                  'source_sha256': sha(TARGET), 'source_snapshot': str(snapshot.relative_to(REPO)),
                  'baseline_sha256': sha(OLD), 'lean_validation': str(REPORT.relative_to(REPO)),
                  'lean_validation_sha256': sha(REPORT), 'lean_names': len(names), 'old_lean_names': 139,
                  'mathematical_statements': 14, 'proofs': 13, 'bibliographic_entries': 15,
                  'frozen_previous_manuscript_artifacts': len(manuscripts),
                  'frozen_previous_verification_artifacts': 155}
        (folder / 'preparation.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
        (folder / 'console.log').write_text(json.dumps(result, ensure_ascii=False)+'\n')
        print(json.dumps(result, ensure_ascii=False))
    except Exception as exc:
        folder = next_folder('prepare_failure')
        result = {'status': 'PREPARATION_FAILED', 'error': repr(exc), 'command': sys.argv,
                  'baseline': str(OLD.relative_to(REPO)), 'baseline_sha256': sha(OLD),
                  'lean_validation': str(REPORT.relative_to(REPO)),
                  'lean_validation_sha256': sha(REPORT) if REPORT.exists() else None}
        (folder / 'failure.json').write_text(json.dumps(result, ensure_ascii=False, indent=2)+'\n')
        (folder / 'console.log').write_text(traceback.format_exc())
        raise


if __name__ == '__main__':
    main()
