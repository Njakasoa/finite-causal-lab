# Revue contradictoire de la douzième boucle

10 octobre 2026. Objectif : résoudre le minimum entier 2×2×2 de norme
multilineaire l3, puis transférer la valeur au contrat robuste m2,T3.
Aucune revue externe, aucune formalisation compilée, aucune priorité établie.

## Résultat et répartition de la revue

La preuve globale donne un calendrier optimal pour chaque n impair, par
exclusion préalable des marges non équilibrées et des coins. Le cas pair
est déjà exact. La réduction scalaire fournit une valeur réelle exacte,
sans faire passer les témoins rationnels pour des probabilités optimales.

- Construction : convexité/permutations, unicité du Perron positif, réduction
  scalaire et deux petits témoins analytiques. Root et contre-exemples ont
  relu BT.4–8 ; les fractions des petits cas sont recalculées dans les tests.
- Littérature : relaxation globale à marges entières et cas d’égalité.
  Construction puis root ont relu l’argument de contraction, la preuve
  diagonale concave et la rigidité stationnaire.
- Root : exclusion de toutes marges déséquilibrées par les constantes31/64
  et36/64. Construction et littérature ont redérivé les identités. La
  notation de Collatz a été rendue uniforme avec produit excluant v et
  dénominateur X_v² ; pas de changement du principe ni des constantes.
- Root : défaut de tangente >=5h/27||Delta||² et exclusion des coins pour
  q>=4. Construction, contre-exemples et littérature ont recalculé les
  facteurs1/6,1/72,1/216, les valeurs propres64/40, le gradient d’arrondi,
  le gain1/(10h), l’évaluation−6774/4096 et la comparaison512/1241>2/5.
  Les bords du cube probabiliste sont inclus et aucune division par zéro
  n’est utilisée. Les q2,3 ont ensuite reçu une preuve par six fractions
  explicites ; les anciens certificats ne sont plus une hypothèse du théorème.

## Calculs et contrôles

La découverte flottante est archivée séparément pour n9,n11,n13. Le
vérificateur rationnel recalcule toute la couverture par étoiles et barres,
indépendamment des compositions récursives du chercheur. Il impose les
seuils, l’intégralité stricte, les champs et la couverture complète, puis
vérifie chaque puissance rationnelle. Root a relu le code et sa dépendance
exacte de la boucle onze. Le constructeur lit les archives flottantes
seulement pour proposer des poids ; le vérificateur ne les utilise pas.

La reproduction contrôle les empreintes, reconstruit dans un répertoire
temporaire, compare les octets et relance la vérification. Les tests
altèrent les types, champs, poids, probabilités et couvertures. Ils
recalculent aussi les petits témoins analytiques. Les commandes et mesures
définitives seront consignées dans round12_validation.log et RESULTS.md.

## Antériorité et limites

Trois textes primaires sont audités dans literature/round12.md : Nikiforov,
Friedland–Gaubert–Han, Liu–Kang–Shan. Le maximum diagonal et Perron sont
connus ; un théorème de rééquilibrage des degrés n’implique pas une baisse
spectrale. Root a aussi consulté le théorème2 et sa preuve de Nikiforov
(version3 du16avril2017) et le théorème1.1 de Friedland–Gaubert–Han.
La source Liu a été lue par littérature ; une nouvelle requête root a
renvoyé une erreur interne, sans extrapolation de contenu depuis cet échec.

Le nouveau minimum entier est distinct des outils connus dans les passages
lus. Cela ne suffit pas à établir une priorité ni une importance majeure.
Le théorème concerne trois tours, et n’est pas extrapolé à tous horizons.
Le noyau src et les certificats antérieurs sont conservés.


## Rigidité finale et classification

Construction a proposé un lemme de stricte diminution des transferts
entiers ; littérature a redérivé les gradients et la division polynomiale,
puis rédigé binary_three_round_rigidity.md. Construction et root ont relu
le texte intégralement. L’irrationalité de sqrt(C²+C+1) pour C>=1 et le
cas C=0 excluent l’égalité. Les calendriers impairs ont donc une unique
orbite optimale. Pour n pair, la borne de marge et Collatz caractérisent
exactement tous les tenseurs à six marges égales. Aucun résultat sur
l’unicité des représentations probabilistes n’en est déduit.


## Validation finale exécutée

`python3 -B reproduce.py` : PASS. 169 tests en43,765s, puis toutes les
reproductions, total102,312s ; journal round12_validation.log. Nouveau
module seul :48,985s ;120784 tenseurs,3185 types,3182 exclusions. Le
contrôle des60affirmations retrouve132 chemins de preuves distincts,
aucun chemin manquant. Aucun élargissement de grille n’est présenté comme
une preuve universelle. Les seules modifications d’anciennes sources sont
le lanceur global et son empreinte dans entropy_provenance.json.
