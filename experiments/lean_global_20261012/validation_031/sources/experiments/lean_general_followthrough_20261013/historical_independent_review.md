# Contre-revue indépendante des modules historiques gelés

13 octobre 2026. Revue en lecture seule de
`formal/degree_six/DegreeSix/HistoricalVarianceCounterexample.lean` et
`formal/degree_six/DegreeSix/HistoricalOrbitalCounterexample.lean`, comparés
aux libellés FCL-083 et FCL-135 de `reports/claims.json`, aux preuves
`proofs/binary_odd_gap.md` (§ 8) et
`proofs/global_minimal_profile_question.md` (§ 5), et aux définitions
`GeneralPopulation.Feasible`, `GeneralPopulation.objective/energy` et
`GeneralCP.IGProfileFeasible`. Aucun de ces fichiers ni les sources gelées
n'a été modifié. Avis favorable sur les énoncés **effectivement compilés**,
avec les limites de portée précisées ci-dessous. Cette revue ne constitue
pas un audit d'antériorité primaire.

## FCL-083 : 18 cellules et vraie énergie variationnelle

Les neuf masques bas du module sont
`3,5,6,9,10,12,17,18,20`, avec poids
`1/10,1/15,1/30,1/10,2/15,1/6,2/15,2/15,2/15`.
Leurs neuf compléments bit à bit sur cinq positions sont distincts et
forment exactement, avec les premiers, les **18** couples masque/poids
de `experiments/round17/archive/counterexample.json`. Les neuf poids sont
strictement positifs et totalisent 1 dans chacune des deux couches ; les
masques bas ont deux indices hauts et leurs compléments en ont trois.
Le contrôle indépendant en `fractions.Fraction` retrouve, pour chaque mode,
une marge haute bas de `2/5` et une marge haute haut de `3/5`.
`coupling_feasible` et `tagged_coupling_feasible` prouvent la faisabilité
avec les **marges par couche, mode et catégorie** de
`GeneralPopulation.Feasible`, y compris les catégories étiquetées par mode
dont les populations hors diagonale sont nulles.

La loi bas `J` du nombre de hauts dans les trois premiers modes est portée
sur `{1,2}` ; ses moments sont `E[J]=6/5`, `E[J²]=8/5` et
`Var(J)=4/25`. L'argument compilé `integer_variance_lower` vaut pour
**toute** loi finie non négative de masse 1 et de moyenne `6/5`, sans
supposer les neuf cellules du témoin :
`E[(J−6/5)²]=4/25+E[(J−1)(J−2)]≥4/25`. Les marges par couche imposent
précisément cette moyenne à la loi des cellules bas ; la variance du
témoin atteint donc le minimum sous ces contraintes. Les quatre
modifications de poids `−1/30` sur masques `9,6` et `+1/30` sur `3,12`
retrouvent le couplage canonique avant échange (poids `2/15` pour `J=1`,
`1/15` pour `J=2`). Cette dernière **comparaison au couplage avant
échange** a été contrôlée rationnellement pendant la revue, mais n'est
pas un théorème spécifique du module ; celui-ci formalise le témoin
final et les invariants nécessaires. Il n'y a pas non plus un théorème
wrapper qui déduit `E[J]=6/5` de toute instance abstraite de
`GeneralPopulation.Feasible` : le lemme universel de variance a cette
moyenne comme hypothèse explicite.

L'opérateur `laplace` reconstitué des incidences satisfait exactement
`L e−(67/15)e=(−2/15,0,2/15,0,0)` pour
`e=(2/5,2/5,2/5,−3/5,−3/5)` ; son quotient de Rayleigh est
`67/15`, mais `e` n'est pas propre. Les cinq coordonnées rationnelles de
`inverse` satisfont `L inverse=e`. Le facteur historique `c=5/24`
apparaît correctement sous la forme `c/2=5/48` dans les charges et
potentiels hauts/bas du modèle étiqueté. Le calcul indépendant donne

`(c²/2) e·inverse = 3844575/658224704 > 25/4288`, 

où `25/4288` est la valeur du potentiel dans la seule direction de
Rayleigh. Surtout, `objective_completion` est une identité pour **tout**
potentiel de la population étiquetée : les deux restes sont non positifs
par Cauchy–Schwarz. `objective_upper`, `objective_witness` et
`energy_exact` identifient ainsi le **vrai supremum `EReal`**, pas seulement
une valeur de sous-espace ou de matrice. L'égalité est atteinte au potentiel
fourni. Le module ne compare pas ce couplage aux autres couplages pour
l'optimum global IG ni aux machines causales à `q` fini ; FCL-083 ne le
demande pas.

## FCL-135 : faisabilité CP, période et orbitope complet

Le témoin fixe `m=11,T=3,r=4`. Les quatre états hauts précèdent les sept
bas. Ses trois lignes de comptes marqués ont chacune somme 5 ; la somme
haute des trois lignes est 10, et les comptes de chaque type au sein d'une
ligne diffèrent d'au plus 1. Les fractions relaxées à `q=29` valent
`5/6` pour les hauts et `5/21` pour les bas. Les degrés bas de la
couche inférieure sont exactement `27+count`, les hauts `23+count` ;
ils sont naturels et dans leurs marges totales `29` ou `30`. Les degrés
inférieurs somment à `286` dans chaque mode et ont moment haut total
`286=1·286`; les degrés complémentaires de couche supérieure somment à
`37` et ont moment haut `74=2·37`. J'ai recalculé ces égalités en
arithmétique entière. `cp_feasible_at_29` les passe à l'équivalence CP
compilée : la graine est un **vrai couple de tenseurs naturels**, pas une
simple table de degrés candidats. La norme carrée du profil vaut
`157/21=115/21+2`, donc `N0+2`.

Les pentes de degré sont `5/6` et `20/21`; multiplication par 42 donne
les entiers `35` et `40`. Le théorème CP importé de persistance d'une
graine prouve bien `∃ Q, ∀ q≥Q, q % 42=29 → IGProfileFeasible ... profile`.
Il ne prétend pas la faisabilité pour tous les petits `q` de la classe.
L'obstruction orbitale finale, elle, est quantifiée sur **chaque** `q`
de cette classe et **chaque** profil CP faisable de norme `115/21`.

`Move` comprend toute permutation des trois modes et une permutation
indépendante des onze états à chaque mode cible, à condition de préserver
haut/bas. Dans cette instance, le type haut/bas est identique dans les
trois modes, donc `respectsSide` exprime bien le groupe historique entier.
`InProfileOrbitalConvexHull` permet un nombre fini arbitraire de termes,
des poids non négatifs et une somme 1 : c'est la totalité de l'enveloppe
convexe de cette orbite finie, sans borne cachée de support.

`integer_norm_identity` prouve pour **tous** les tableaux entiers aux
sommes de lignes 5 et à la somme haute 10 que
`N=115/21+Σ n(n−1)`. Comme `n(n−1)≥0` pour tout entier, l'égalité
`N=N0` force `n∈{0,1}` partout. `integer_data_of_cp_mod_42` traduit
tout profil CP de la classe en un tel tableau, avec les mêmes moments ;
l'intégralité se transfère de `q` à 29 grâce aux pentes de période 42.
Dans toute combinaison convexe prétendue égale à une cible binaire, choisir
un terme de poids positif. Son mode provenant de la deuxième ligne du
témoin a cinq `1`, dont **un seul** haut. Les zéros de la cible forcent
ses cinq `1` à coïncider avec ceux de cette ligne cible. Celle-ci a donc
un haut ; les deux autres lignes binaires ont chacune au plus quatre
hauts. Le total est au plus 9, contre 10. Cette contradiction couvre
tous les profils CP de norme `N0` dans toute la classe, sans les énumérer.

La non-vacuité des profils minimaux n'est **pas énoncée** dans ce module.
Elle est documentée dans `proofs/balanced_profile_obstruction.md` par une
graine CP à `q=71` pour la liste `(3,3,4)`. À `q=29`, un contrôle
indépendant donne aussi un tableau binaire de lignes 5 et de comptes
hauts `(3,3,4)` : prendre, dans les deux premières lignes, trois hauts
et deux bas marqués, puis quatre hauts et un bas marqué dans la troisième.
Ses degrés `23+n`/`27+n` et leurs compléments satisfont les mêmes
contraintes CP finies ; l'équivalence CP existante donne sa faisabilité.
Ce dernier témoin n'a pas été ajouté aux sources gelées : la non-vacuité
est donc une vérification exacte de revue et une conséquence disponible
des théorèmes CP importés, **pas** une nouvelle déclaration Lean du module.
L'énoncé n'établit aucune optimalité énergétique du témoin `N0+2` et ne
réfute pas la suffisance globale des profils `N0`.

## Reproductibilité et verdict

Les sources vérifiées correspondent exactement aux SHA-256 annoncés par
l'auteur : `HistoricalVarianceCounterexample.lean`
`1e838d283cd80123204e76196b56d09a1a4ac99fc3f5d650378315cdf3073948`
et `HistoricalOrbitalCounterexample.lean`
`27ec1f6fbe3f41a24ea7c92b9adc387ddfd080f873cead9a84878848a95bda2e`.
Leurs derniers JSON de compilation sont respectivement
`counterexample_attempt_1791882005445853100_DegreeSix_HistoricalVarianceCounterexample.json`
et `counterexample_attempt_1791884118967625519_DegreeSix_HistoricalOrbitalCounterexample.json`.
Les deux codes retour sont 0 (33,47 s et 21,92 s), `lean_threads=2`, délai
540 s ; snapshots et journaux correspondent à leurs empreintes, les deux
journaux sont vides. Aucun `sorry`, `admit`, `axiom`, `native_decide` ou
`trace_state` n'apparaît dans les deux sources. Je n'ai pas relancé Lean.

Commande de revue arithmétique utilisée : `python3 - <<'PY'` depuis la
racine du dépôt, avec uniquement `fractions.Fraction`, `json`, `pathlib`
et `hashlib`. Le script en lecture seule a reconstruit les 18 masques et
poids, leurs deux masses et marges, les moments de `J`, la matrice `L`,
son résidu propre, sa solution inverse et ses deux énergies ; puis les
comptes, degrés des deux couches, moments et normes de FCL-135. Toutes
les assertions exactes ont passé. Les paramètres essentiels et les
valeurs contrôlées figurent ci-dessus ; aucune optimisation flottante
n'entre dans le verdict.

**Verdict : favorable, sous portée ciblée.** Les deux énoncés historiques
sont représentés par de vrais objets `GeneralPopulation` et `GeneralCP`,
avec les quantificateurs utiles et sans hypothèse cachée de symétrie.
Les raccords non emballés dans un théorème final (comparaison explicite
au couplage avant échange, marge-vers-moyenne pour tout couplage, et
existence d'un profil minimal CP dans la même classe) sont distingués
ci-dessus de ce qui compile effectivement. Les affirmations générales
IG, asymptotiques et opérationnelles restent ouvertes dans ce sous-travail.
