"""Append reviewed76 statements while preserving all earlier claim bytes."""
from collections import Counter
from hashlib import sha256
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
GROUPS = ('g188', 'g190', 'g206')
EXCLUDED = [188, 189, 190, 191, 192, 193, 206, 207, 208, 209]


def read(name):
    return json.loads((ROOT / name).read_text())


def dump(path, document):
    path.write_text(json.dumps(document, indent=2, ensure_ascii=False) + '\n')


def main():
    certificates = []
    for group in GROUPS:
        certificates.append(read(f'experiments/round76_construct/certificate_{group}.json'))
        assert read(f'experiments/round76_construct/verification_{group}.json')['status'].startswith('PASS')
        assert read(f'experiments/round76_review/final_{group}/verification.json')['status'] == 'PASS_INDEPENDENT_RATIONAL_REVIEW'
    totals = {key: sum(document[key] for document in certificates) for key in
              ('cells', 'coefficient_slots', 'positive_coefficients', 'excluded_zero_faces')}
    sources = Counter(cell['source'] for document in certificates for case in document['cases'] for cell in case['cells'])
    maps = Counter(cell['angle_map'] for document in certificates for case in document['cases'] for cell in case['cells'])
    auxiliary = 'experiments/round76_review/final_auxiliary/'
    exposure = read(auxiliary + 'exposure_target/exposure_verification.json')
    mutations = read(auxiliary + 'mutation_verification.json')
    assert exposure['checked_domains'] == 44 and exposure['checked_missing_columns'] == 308
    assert exposure['strict_missing_columns'] == 300 and exposure['extra_diagonal_columns'] == 8
    assert mutations['status'].startswith('PASS') and mutations['certificate_groups'] == ['g190', 'g206']
    inventory = read('experiments/round76_independent/inventory_verification.json')
    reduction = read('experiments/round76_independent/reduction_verification.json')
    assert inventory['summary']['remaining_support_labels'] == 154
    assert reduction['status'] == 'PASS'
    local = read('experiments/round76_independent/local_obstruction_verification.json')
    assert local['status'] == 'PASS_LOCAL_COUNTEREXAMPLE_NOT_IG_SADDLE'
    search = read('experiments/round76_independent/cp_search.json')
    assert search['summary']['CP_profiles_enumerated'] == 832
    assert search['summary']['support_labels_with_marginal_profile'] == 113
    assert search['summary']['pencils_tested'] == len(search['records']) == 153
    assert read('experiments/round76/public_review_verification.json')['status'].startswith('PASS')
    prior = read('experiments/round75/remaining_after.json')
    rows = [row for row in prior['remaining'] if row['index'] not in EXCLUDED]
    removed = [row for row in prior['remaining'] if row['index'] in EXCLUDED]
    obligations = [list(pair) for row in removed for pair in ((row['index'], sign) for sign in row['open_signs'])]
    assert sorted(obligations) == sorted(pair for document in certificates for pair in document['obligations'])
    assert len(obligations) == 15
    remaining = dict(status='CATALOGUE_AFTER_REVIEWED_MM76_OBSTRUCTIONS_NOT_EXISTENCE',
        remaining_mixed_labels=len(rows),
        remaining_outside_alignment_labels=sum(not row['aligned_compatible'] for row in rows),
        remaining_signed_obligations=sum(len(row['open_signs']) for row in rows),
        remaining_outside_alignment_signed_obligations=sum(len(row['open_signs']) for row in rows if not row['aligned_compatible']),
        newly_excluded_labels=EXCLUDED, newly_excluded_signed_obligations=obligations,
        already_excluded_negative_signs=[189, 191, 193, 207, 209],
        remaining=rows, not_existence_or_optimality_claim=True)
    assert [remaining[key] for key in ('remaining_mixed_labels', 'remaining_outside_alignment_labels',
        'remaining_signed_obligations', 'remaining_outside_alignment_signed_obligations')] == [12, 8, 20, 13]
    dump(HERE / 'remaining_after.json', remaining)
    dump(HERE / 'aggregation_audit.json', dict(status='PASS_REVIEWED_LOCAL_AGGREGATION',
        **totals, sources=dict(sorted(sources.items())), angle_maps=dict(sorted(maps.items())),
        new_signed_obligations=15, fully_excluded_labels=EXCLUDED,
        rejected_mutations=mutations['count'], independent_inventory=inventory['summary'],
        not_global_closure=True))

    additions = [
      {'id': 'FCL-253',
       'statement': 'Les dix cartes mixtes 188–193 et 206–209 sont exclues pour les deux signes ; quinze obligations encore ouvertes sont certifiées et cinq signes négatifs utilisent MM74. Restent douze étiquettes mixtes, huit hors H0∪H1, et vingt obligations signées, treize hors H0∪H1.',
       'hypotheses': 'IG/CP/PB, T=3, huit populations entières strictement positives, c,h>0, hard1000 strict, exactement une paire dure utilisable et sept colonnes douces tendues pour un même dual. Couplage effectif conservé ; deux angles indépendants, masses nulles et matrices singulières admises. Les diagonales à colonne supplémentaire sont raccordées aux unions196/197 par DL65.',
       'dependencies': ['MX72 et MM74 pour masses, gradients et cinq exclusions marginales antérieures', 'DL65 pour les huit raccords diagonaux', 'FCL-250 pour le catalogue précédent'],
       'status': ['Preuve analytique par contradiction de masses, échelle ou gradients nécessaires',
                  f'{totals["cells"]} simplexes, {totals["coefficient_slots"]} positions Bernstein, {totals["positive_coefficients"]} coefficients positifs, {totals["excluded_zero_faces"]} faces nulles non physiques',
                  'Reconstruction catégorielle indépendante, listes rationnelles intégrales et inverses exacts',
                  f'44 domaines duaux, 308 colonnes manquantes et {mutations["count"]} corruptions rejetées',
                  'Trois agents Sol 6.1 Max ; aucune formalisation compilée'],
       'evidence': ['proofs/mixed_mass_obstructions_76.md', 'experiments/round76_review/audit.md',
                    'experiments/round76/aggregation_audit.json', 'experiments/round76/remaining_after.json',
                    'reports/round76_validation.json'],
       'novelty': 'Exclusions locales certifiées ; priorité externe et percée majeure non établies.'},
      {'id': 'FCL-254',
       'statement': 'Les 158 supports doux indépendants se reconstruisent en 55 de rang5 et 103 de rang6 ; quatre compatibilités imposent une population nulle. Pour un profil rationnel fixé et une branche de matrice énergétique définie positive, la stationnarité restante se réduit à au plus une racine admissible d’un polynôme de degré au plus6.',
       'hypotheses': 'Branche A2/S1 à T=3, hard1000 strict, une paire dure, même couplage et deux duals inférieurs complets. En rang5, compatibilité de profil et prix dual libre conservés. La conclusion de degré exige Mhat(theta) définie positive ; l’inventaire ne garantit pas cette propriété. Extrémités singulières, intervalles dégénérés et populations absentes restent séparés.',
       'dependencies': ['Catalogue SC51 reconstruit depuis les cellules', 'Variation dure admissible aux marges, de rang4', 'Projection physique par sommes catégorielles de différences', 'Identités élémentaires de Cramer et dérivées d’inverse'],
       'status': ['Preuve analytique contre-relue : intervalle scalaire du dual et inégalités linéaires, sans fixation arbitraire du prix rang5',
                  'Quatre incompatibilités de marges 0,14,15,29 ; 154 supports non fermés',
                  '2528 diagnostics rationnels du dual, 4740 contrôles de projection, six variations dures et huit identités polynomiales',
                  'Témoin local support19 : CP4mod45 avec graine49, masses douces rationnelles, stationnarité irrationnelle prouvée modulo19, rejet exact x−z<0 ; aucun optimum IG',
                  'Ces diagnostics finis ne sont pas une preuve par grille de faisabilité générale',
                  'Borne globale32 inchangée ; aucune rationalité forcée, fermeture singulière ou formalisation compilée'],
       'evidence': ['experiments/round76_independent/reduction.md', 'experiments/round76_independent/inventory_verification.json',
                    'experiments/round76_independent/reduction_verification.json',
                    'experiments/round76_independent/local_obstruction_verification.json', 'reports/round76_review.md'],
       'novelty': 'Réduction locale candidate d’application ; outils classiques, priorité historique non auditée et non revendiquée.'},
      {'id': 'FCL-255',
       'statement': 'Deux exemples SDP rationnels élémentaires montrent que Slater et l’unicité des deux optimiseurs ne forcent ni la rationalité des optimums, ni la complémentarité stricte, ni une variété KKT complexe de dimension zéro.',
       'hypotheses': 'SDP publics explicites de tailles2 et3 ; preuve analytique d’unicité et vérification exacte des identités, mineurs et droites KKT. Aucun transfert automatique à IG/CP/PB ou aux degrés génériques.',
       'dependencies': ['Exemples élémentaires reconstruits indépendamment de la réponse Claude', 'Audit ciblé du texte primaire Nie–Ranestad–Sturmfels, théorème7 avec preuve et corollaire8', 'Contre-revue Sol du témoin SDP3'],
       'status': ['Neuf groupes d’identités exactes en rationnels et Q(sqrt(2))',
                  'Claude Opus 5.5 High terminé normalement en389,519s, timeout3600s ; un seul prompt public, outils désactivés',
                  'Exemple3 supplémentaire de Claude audité ; facteur2 manquant dans une identité KKT corrigé et vérifié',
                  'Sources non lues par Claude et références de mémoire non importées ; aucune formalisation compilée'],
       'evidence': ['proofs/sdp_genericity_guards.md', 'experiments/round76_classical/verification.json',
                    'experiments/round76/public_source_audit.json', 'experiments/round76/public_review_verification.json',
                    'experiments/round76_claude/audit.md', 'experiments/round76_independent/classical_review.md'],
       'novelty': 'Garde-fous classiques ; aucune nouveauté, exclusion causale ou percée majeure déduite.'}
    ]
    path = ROOT / 'reports/claims.json'
    prior_text = path.read_text()
    registry = json.loads(prior_text)
    assert len(registry['claims']) == 252 and len(registry['external_source_audits']) == 3
    registry['claims'].extend(additions)
    audit = dict(source='https://arxiv.org/abs/math/0611562', date='2026-10-12',
        status='Lecture ciblée du primaire NRS : section2, théorèmes3 et7 avec preuve, corollaire8 et énoncé du théorème10 ; exemples locaux et revue publique Claude audités séparément.',
        report='experiments/round76/public_source_audit.json',
        effect_on_scientific_claims='FCL-255 explicite des garde-fous de généricité ; aucun degré générique importé pour les données structurées du labo.')
    registry['external_source_audits'].append(audit)
    marker = '\n  ],\n  "external_source_audits"'
    position = prior_text.index(marker)
    block = '\n'.join('  ' + line for line in json.dumps(additions, indent=2, ensure_ascii=False).splitlines()[1:-1])
    text = prior_text[:position] + ',\n' + block + prior_text[position:]
    position = text.rindex('\n  ]')
    block = '\n'.join('    ' + line for line in json.dumps(audit, indent=2, ensure_ascii=False).splitlines())
    text = text[:position] + ',\n' + block + text[position:]
    assert json.loads(text) == registry
    assert text.startswith(prior_text[:prior_text.index(marker)] + ',')
    path.write_text(text)

    section = f'''
## Jalon 76 — dix cartes mixtes exclues et réduction des supports indépendants

MM76/FCL-253 ferme 188–193 et 206–209 sous IG/CP/PB, T=3, huit populations
entières positives, c,h>0, hard1000 strict, une paire dure et sept colonnes
douces tendues pour le même dual. Quinze nouvelles obligations signées sont
vérifiées ; cinq signes négatifs utilisent MM74. Deux reconstructions exactes
concordent sur {totals["cells"]} simplexes et {totals["coefficient_slots"]} positions Bernstein,
dont {totals["positive_coefficients"]} positives ; {totals["excluded_zero_faces"]} faces nulles sont non physiques.
Les deux angles, masses nulles et singularités sont conservés. Les huit
colonnes diagonales supplémentaires sont raccordées par DL65 aux unions196/197.
Audit : 44 domaines, 308 coûts manquants, {mutations["count"]} corruptions rejetées.

FCL-254 reconstruit les 158 supports sans circuit : 55 de rang5, 103 de rang6.
Quatre incompatibilités de marges imposent une population nulle ; 154 supports
restent non fermés. À profil rationnel fixé, la branche définie positive se
réduit à une unique éventuelle racine de degré au plus6. Le prix dual libre
de rang5 est conservé ; l'inventaire ne garantit pas la positivité définie.
Les cas singuliers et intervalles dégénérés restent ouverts.

FCL-255 conserve des exemples SDP classiques exacts : irrationalité malgré
Slater et unicité ; défaut de complémentarité stricte et droite KKT complexe
malgré un unique optimum réel PSD. Le primaire NRS est lu de façon ciblée ;
aucun degré générique n'est transféré au labo. Claude Opus 5.5 High a terminé
normalement en389,519s avec timeout3600s ; un facteur2 erroné est corrigé et
vérifié. Trois agents Sol 6.1 Max pour la recherche locale. Le seul prompt
Claude76 est public ; aucune donnée interne74 transmise.

Restent 12 étiquettes mixtes, 8 hors H0∪H1 et 20 obligations signées, 13 hors
H0∪H1. Les quatre compatibles113,161,164,165 n'ont toujours pas de réalisation
ou optimalité démontrée. Populations absentes et raccord global restent ouverts.
Borne universelle32 et degré maximal certifié6 inchangés ; aucune formalisation
compilée, priorité historique ou percée majeure établie. Objectif majeur actif.
Voir reports/round76_review.md et le rejeu borné reports/round76_validation.json.

'''
    for name in ('README.md', 'STATE.md', 'RESEARCH_QUESTION.md'):
        path = ROOT / name
        content = path.read_text()
        position = content.index('\n') + 1
        assert '## Jalon 76' not in content
        path.write_text(content[:position] + section + content[position:])
    path = ROOT / 'reproduce.py'
    text = path.read_text()
    anchor = '    round_seventy_five_pb_second = json.loads(command(["-B", "-m", "experiments.round75.reproduce_aux", "--part", "second"], echo_output=False))\n'
    assert text.count(anchor) == 1
    extra = ''.join(f'    round_seventy_six_{group} = json.loads(command(["-B", "-m", "experiments.round76.reproduce_group", "--group", "{group}"], echo_output=False))\n' for group in GROUPS)
    extra += '    round_seventy_six_auxiliary = json.loads(command(["-B", "-m", "experiments.round76.reproduce_aux"], echo_output=False))\n'
    text = text.replace(anchor, anchor + extra)
    anchor = '                      "pb_swap_second_and_public_method": {k:v for k,v in round_seventy_five_pb_second.items() if k not in ("sha256", "elapsed_seconds", "records")},\n'
    assert text.count(anchor) == 1
    extra = ''.join(f'                      "mixed_mass_76_{group}": {{k:v for k,v in round_seventy_six_{group}.items() if k not in ("sha256", "elapsed_seconds")}},\n' for group in GROUPS)
    extra += '                      "independent_supports_and_public_method_76": {k:v for k,v in round_seventy_six_auxiliary.items() if k not in ("sha256", "elapsed_seconds")},\n'
    text = text.replace(anchor, anchor + extra)
    path.write_text(text)
    path = ROOT / 'experiments/round4/entropy_provenance.json'
    provenance = json.loads(path.read_text())
    provenance['sha256']['reproduce.py'] = sha256((ROOT / 'reproduce.py').read_bytes()).hexdigest()
    dump(path, provenance)
    (ROOT / 'proofs/mixed_mass_obstructions_76.md').write_bytes(
        (ROOT / 'experiments/round76_construct/mass_obstruction_76.md').read_bytes())
    table = '\n'.join('| ' + ' | '.join(str(document[key]) for key in
        ('group', 'cells', 'coefficient_slots', 'positive_coefficients', 'excluded_zero_faces')) + ' |'
        for document in certificates)
    report = f'''# Bilan scientifique76

Dix cartes mixtes sont maintenant exclues sous le contrat IG/CP/PB précis :
188,189,190,191,192,193,206,207,208,209. Quinze obligations signées sont
nouvellement certifiées ; cinq signes négatifs reposent sur les contradictions
marginales MM74. Aucune réalisation ou optimalité n'est déduite des cartes
qui subsistent.

## Certificats et frontières

| Groupe | Simplexes | Positions Bernstein | Coefficients positifs | Faces nulles exclues |
|---|---:|---:|---:|---:|
{table}

Total : {totals["cells"]} simplexes, {totals["coefficient_slots"]} positions,
{totals["positive_coefficients"]} coefficients positifs, {totals["excluded_zero_faces"]} faces
nulles non physiques. Les domaines complets sont reconstruits depuis leurs
demi-espaces, les listes rationnelles intégrales sont comparées et les
conversions inverses sont vérifiées par une reconstruction catégorielle
indépendante. Les masses nulles et matrices singulières sont admises.

Les cartes188/189 couvrent le carré angulaire entier. Les cartes190–193
imposent a<b et206–209 imposent b<a ; les deux angles restent indépendants.
Le gradient est combiné avant le changement de variables. Sur a=b, huit
colonnes supplémentaires sont conservées puis raccordées à DL65 sur les
unions196/197. L'audit vérifie44domaines et308coûts manquants, dont300stricts
et8zéros diagonaux. Les coûts sont invariants aux prix libres car le rang
des14incidences et celui des7tendues valent6 dans les deux couches.

Les audits initiaux utilisés par la découverte sont préservés ; leurs80lignes
scientifiques concordent exactement avec les audits finaux renforcés.
{mutations["count"]} corruptions ciblées sont rejetées, notamment sur les deux
orientations, les gradients après substitution et les masses diagonales.
La recherche de multiplicateurs est bornée ; l'échec initial190− sur le carré
est conservé. Le certificat final utilise le triangle physique audité.

## Supports sans circuit

L'inventaire indépendant retrouve55supports de rang5 et103de rang6. Les quatre
compatibilités0,14,15,29 imposent une population nulle ;154supports restent
non fermés sous huit populations positives. Le rang5 garde une compatibilité
de profil et un prix dual libre. Les quatorze inégalités douces se ramènent
à un intervalle scalaire et des inégalités linéaires dans les potentiels.

À profil rationnel fixé, la direction de transport dure admissible aux marges
a rang4. Sur une branche où Mhat(theta) est définie positive, le résidu est
strictement monotone et l'unique éventuelle racine stationnaire satisfait
un polynôme de degré au plus6. Les potentiels et masses dures sont alors
dans Q(theta). Cette réduction n'impose pas la rationalité ; elle ne supprime
ni les extrémités singulières, ni les intervalles dégénérés, ni les contraintes
de branche et les deux duals complets. L'inventaire ne garantit pas lui-même
l'utilisabilité des sept colonnes dures ou la positivité définie.

Les2528diagnostics rationnels du dual et4740contrôles de projection primaire
sont des comparaisons exactes finies. Les six variations dures et huit identités
polynomiales soutiennent la preuve analytique ; ils ne certifient pas par grille
tous les profils ou toutes les directions.

Le diagnostic borné énumère832profils CP de taille au plus18 et retient le
premier profil marginalement admissible de chacun de113supports. Il teste
153pinceaux :99sans racine intérieure,54racines rejetées exactement, dont
48par x−z≤0 et6par w≤0. Cela n'épuise pas les832profils pour chaque support,
ni les tailles supérieures. Le premier compteur158 erroné est conservé ;
les153records scientifiques sont identiques après correction du compteur113.

Le support19, profil(5,6,2,3,+), possède un témoin CP4mod45 avec graine49.
Ses masses douces positives sont rationnelles et son point stationnaire local
possède une masse dure theta irrationnelle : un sextique sans racine rationnelle
modulo19, isolé par Sturm dans un intervalle rationnel. Deux matrices PD aux
extrémités couvrent cet intervalle par convexité. Les huit résidus catégoriels
primaires sont identiquement nuls. Cependant x−z<0 est certifié : ce point
n'est pas une selle causale admissible. L'irréductibilité du sextique n'est
pas établie. Ce témoin réfute seulement l'inférence locale de rationalité
depuis les masses douces rationnelles, pas une nouvelle conjecture IG globale.

## Revue publique Claude et garde-fous classiques

Claude Opus5.5High a terminé un unique appel public en389,519s, avec timeout
3600s et outils désactivés. Aucun contenu interne74 n'est transmis. La racine
avait reconstruit indépendamment deux exemples SDP élémentaires : optimum
irrationnel malgré Slater et unicité ; défaut de complémentarité stricte et
droite KKT complexe malgré un unique optimum PSD. Neuf groupes d'identités
exactes et une contre-revue analytique Sol soutiennent ces exemples.

La proposition3×3 de Claude est auditée séparément. Sa table d'idéal KKT
omet un facteur2 : g22+2b*g13 vaut2b². La correction et les générateurs
réciproques sont vérifiés exactement. Claude n'a pas lu NRS ; ses attributions
de mémoire et ses assertions de minimalité ne sont pas importées. La racine
a lu le primaire NRS de façon ciblée ; aucun degré générique n'est transféré
aux données structurées du laboratoire.

## Portée et reproduction

Restent12étiquettes mixtes,8horsH0∪H1 et20obligations signées,13horsH0∪H1.
Les quatre compatibles113,161,164,165 n'ont pas de réalisation ou optimalité
démontrée. Les154supports indépendants non fermés, populations absentes et
raccord global restent ouverts. Borne universelle32 et degré maximal certifié6
inchangés. Aucune formalisation compilée, priorité historique ou percée majeure
établie. L'objectif majeur reste actif.

Le raccord global fournit trois parties de certificats et une partie auxiliaire,
chacune bornée à540s, avec un seul enfant de calcul à la fois. Le résultat du
rejeu réel et les contrôles de conservation figurent dans
`reports/round76_validation.json`. Les415tests historiques inchangés ne sont
pas relancés. L'audit openai/math demandé, réalisé par deux agents LunaMax,
reste consigné dans `reports/openai_math_audit.md` et son complément73.

## Cibles ouvertes après ce jalon

Les huit mixtes48,49,51,109,110,111,112,162 partagent w<x. Une cible de
recherche, non établie, serait un lemme d'exposition commun qui force
H0∪H1 dans ce régime sous stationnarité, masses et deux duals complets.
Il faut d'abord éprouver cette proposition, puis chercher une identité
uniforme sur les quatre formes de circuit, avec les frontières diagonales.
Une fermeture des huit cartes ne fermerait pas les autres branches.

Pour les154supports indépendants, IC76 prépare une exclusion uniforme des
racines exposées en theta sur le domaine admissible des profils. Les tests
finis ne la remplacent pas. Le raccord singulier demande une classification
des noyaux, le test B perpendiculaire à kerM et le maintien de la quadrique
et des inégalités sur l'espace affine des solutions. Les masses forcées
nulles, le prix libre de rang5 et les populations absentes restent explicites.
'''
    (ROOT / 'reports/round76_review.md').write_text(report)
    print(json.dumps(dict(status='INTEGRATED_FOR_GLOBAL_VALIDATION', claims=255,
                         remaining_labels=12, **totals)))


if __name__ == '__main__':
    main()
