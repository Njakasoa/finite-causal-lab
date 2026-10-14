# Contre-exemples historiques FCL-083 et FCL-135 — formalisation locale

13 octobre 2026. Cette note accompagne uniquement les deux nouveaux modules
`HistoricalVarianceCounterexample.lean` et `HistoricalOrbitalCounterexample.lean`.
Elle ne modifie ni les registres ni les énoncés historiques. Les sources locales
comparées sont `proofs/binary_odd_gap.md` (§ 8),
`experiments/round17/archive/counterexample.json`,
`experiments/round17/counterexample.py` et
`proofs/global_minimal_profile_question.md` (§ 5). Aucun audit nouveau des
textes primaires proches n'a été effectué ; l'antériorité reste non établie.

## FCL-083 : variance minimale, stationnarité perdue

Le module `DegreeSix.HistoricalVarianceCounterexample` inscrit les neuf paires
de modes hauts de la couche inférieure avec les poids rationnels exacts du
certificat historique ; la couche supérieure est constituée des neuf cellules
complémentaires, avec les mêmes poids. Il prouve leur positivité, la masse 1
de chaque couche, le support respectif à deux et trois hauts, les marges
individuelles 2/5 et 3/5, et la faisabilité dans
`GeneralPopulation.Feasible`. Une version à catégories étiquetées par mode
raccorde ces mêmes cellules et marges à la fonction variationnelle générale
`GeneralPopulation.objective` puis à `GeneralPopulation.energy`.

Pour I={0,1,2}, J est le nombre de hauts de I dans une paire. Le module
établit E[J]=6/5, E[J²]=8/5, Var(J)=4/25 et J∈{1,2} pour chaque cellule.
Le lemme `integer_variance_lower` quantifie en outre sur **toute loi finie
non négative** de masse 1 dont la variable naturelle J a moyenne 6/5 : sa
variance est au moins 4/25. Il utilise `(J−1)(J−2)≥0`; la variance du témoin
atteint donc réellement le minimum universel lié à cette moyenne.

Pour e=(2/5,2/5,2/5,−3/5,−3/5), l'opérateur rationnel des cellules vérifie
`L e − (67/15)e = (−2/15,0,2/15,0,0)`. Le quotient de Rayleigh vaut
néanmoins 67/15. Le vecteur rationnel `inverse` satisfait `L inverse=e`.
Avec la normalisation historique c=5/24, la charge variationnelle étiquetée
est `(c/2)e` dans les catégories hautes, son opposé dans les basses. Le
potentiel sur la direction de Rayleigh donne 25/4288 ; un potentiel issu de
`inverse` donne 3844575/658224704, strictement supérieur. La preuve
`objective_completion` majore l'objectif de **tout potentiel** étiqueté,
y compris ses composantes non antisymétriques ; ainsi `energy_exact` démontre
que le supremum variationnel de ce couplage vaut exactement
3844575/658224704. Il s'agit d'un contre-exemple à la suffisance de la
seule variance minimale pour l'optimalité de ce couplage. Il ne contredit
pas BO.1 et ne classe pas les noyaux ou calendriers optimaux à q fini.

## FCL-135 : orbitope équilibré sans profil CP minimal

Le module `DegreeSix.HistoricalOrbitalCounterexample` fixe m=11, T=3, r=4,
q=29 modulo 42 ; quatre labels sont hauts et sept bas. Les fractions des
degrés relaxés à q=29 sont respectivement 5/6 et 5/21. Le compte marqué du
témoin est `(2,1,1,1;0,…,0)` au premier mode,
`(1,0,0,0;1,1,1,1,0,0,0)` au deuxième et
`(1,1,1,1;1,0,0,0,0,0,0)` au troisième. Les trois sommes par mode valent 5,
la somme haute vaut 10, et `block_balanced` certifie que les comptes dans
chaque mode et type diffèrent d'au plus un. Sa norme carrée est 157/21,
soit N0=115/21 plus 2.

`cp_feasible_at_29` est un énoncé de véritable faisabilité
`GeneralCP.IGProfileFeasible` : il fournit, via l'équivalence CP déjà
formalisée, des tenseurs **naturels** aux deux couches et toutes leurs marges
séparées. Les pentes des degrés sont 5/6 et 20/21 ; `slope_period_42` établit
leur intégralité après 42 pas. Le théorème
`profile_eventually_feasible_mod_42` conclut donc `∃ Q, ∀ q≥Q` tel que
`q % 42 = 29`, le même profil est CP faisable. L'hypothèse de cette
conclusion est une graine CP exacte, et non un ajustement flottant ou une
simple condition nécessaire.

Le groupe de symétrie utilisé comprend toute permutation des trois modes et,
indépendamment à chaque mode cible, toute permutation des onze états qui
préserve les deux types. `InProfileOrbitalConvexHull` autorise toute
combinaison convexe finie de ces images, sans borne sur son nombre de termes.
`integer_norm_identity` et `integer_minimum_has_minimal_shape` établissent,
pour **tous** les tableaux de comptes entiers aux moments prescrits, que
N=N0 exige des comptes 0 ou 1. Le mode témoin qui a exactement un haut
marqué et cinq comptes égaux à 1 force alors, dans toute cible binaire de
l'orbitope, un mode à un seul haut marqué. Les deux autres modes ont chacun
au plus quatre hauts marqués : leur total ne peut atteindre 10.

`integer_data_of_cp_mod_42` transforme **tout** profil CP faisable à un q
quelconque de la classe en un tel tableau entier, en transférant
l'intégralité des degrés le long de la période 42. Enfin
`no_cp_minimal_profile_in_orbitope_mod_42` prouve que, pour chaque
`q % 42 = 29`, aucun profil CP faisable de norme N0 n'appartient à
l'orbitope du témoin. Cela réfute la stratégie générale de domination par
orbitope, même pour un témoin équilibré et éventuellement CP faisable.
Cette obstruction ne prétend pas que le témoin optimise l'énergie globale ;
le texte historique l'exclut au contraire par une autre borne.

## Reproductibilité et limites

Chaque invocation a pris le verrou global `/tmp/finite_causal_lab_lean.lock`
avec `flock -w 45`, puis le helper local `compile.py`, qui impose
`lake env lean -j2 -T4000000` et un délai de 540 secondes. Chaque tentative,
réussie ou non, est conservée sous le préfixe
`experiments/lean_general_followthrough_20261013/counterexample_attempt_*`
avec trois fichiers distincts : source `.lean`, sortie `.log` et métadonnées
`.json` (commande, temps, code retour et empreintes). Les deux versions finales
compilent sans diagnostic et sans `sorry`, `axiom`, `admit` ou `native_decide` :

| Module | SHA-256 de la source | Archive finale |
|---|---|---|
| `DegreeSix.HistoricalVarianceCounterexample` | `1e838d283cd80123204e76196b56d09a1a4ac99fc3f5d650378315cdf3073948` | `counterexample_attempt_1791882005445853100_DegreeSix_HistoricalVarianceCounterexample` |
| `DegreeSix.HistoricalOrbitalCounterexample` | `27ec1f6fbe3f41a24ea7c92b9adc387ddfd080f873cead9a84878848a95bda2e` | `counterexample_attempt_1791884118967625519_DegreeSix_HistoricalOrbitalCounterexample` |

Commandes reproductibles depuis la racine du dépôt :

```bash
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_followthrough_20261013/compile.py DegreeSix.HistoricalVarianceCounterexample --tag counterexample
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 experiments/lean_general_followthrough_20261013/compile.py DegreeSix.HistoricalOrbitalCounterexample --tag counterexample
```

Ces deux formalismes ciblent respectivement un couplage spectral de la limite
quadratique et un profil CP du polytope de couches centrales. Ils n'ajoutent
aucun théorème reliant ces contre-exemples à une nouvelle limite opérationnelle
de machine causale ; les obligations générales de raccord asymptotique et de
PB global restent celles des modules et registres séparés.
