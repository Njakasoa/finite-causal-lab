# Reprise du produit et terminal robuste — Sol

Reprise après deux déconnexions du service. Les sources partielles, les notes
antérieures et les deux essais `product_sol` sont conservés. Vérification
initiale `pgrep -af 'lean|compile.py|product_sol|product_recovery'` : aucun
processus vivant avant la première relance de cette reprise.

Le nouveau module `GeneralCausalTableProduct.lean` appartient exclusivement
à cette tâche. `GeneralCausalRobustTerminal.lean` porte ensuite le vrai
infimum sur les machines rationnelles exactement normalisées, dans l’union
de tous les budgets `k≤m`. Le supremum intérieur est celui des cas de graines
mesurables de `GeneralCausalMeasurableMinimax`, écrit par l’autre agent.

La minoration du terminal emploie une seule machine paddée à `m` états,
avec conservation des vraies lois et de l’erreur. Elle ne nécessite pas de
prouver que cette machine paddée soit rationnelle. La majoration emploie
les approximants rationnels communs à exactement `m` états, inclus dans
l’union. Aucune atteinte rationnelle générale n’est visée.

Les essais de reprise sont archivés séparément sous le tag
`product_recovery`, via le lanceur prescrit, `flock` et timeout 540 s.
Les écarts rencontrés portent sur les instances finies de décidabilité,
notamment `Sigma`, `Pi` et `Fin`, et sont conservés intégralement.

## Produit compilé

`GeneralCausalTableProduct.lean` compile sans avertissement et sans sortie
de diagnostic : reçu
`product_recovery_attempt_1791942500526114149_DegreeSix_GeneralCausalTableProduct.json`,
durée 3.170905496 s, timeout 540 s, deux threads Lean, source inchangée.
SHA-256 : `6d91d28eb43c6973b8899ac265b1a705fdde02494264ff14e83d474e227d47b9`.

Le module comporte dix théorèmes, quatre définitions et une abréviation.
La normalisation est vérifiée dans la structure `Distribution`. Les
cylindres portent sur toute application injective de coordonnées. Le
raccord de compatibilité utilise l’injectivité des temps des décisions
visitées ; les préfixes vides et probabilités nulles sont admis. Aucune
hypothèse de non-vacuité des actions, observations ou états n’est ajoutée
aux égalités algébriques et aux lois. Les égalités de préfixes, transcripts
et préparations quantifient tous les vrais simulateurs.

Quatre essais `product_recovery` échoués et l’essai réussi sont archivés,
en plus des deux échecs `product_sol` préexistants. Les échecs portent sur
la cohérence des instances de sommes finies et des `if`, pas sur une
restriction de la propriété recherchée. La preuve finale les traite par
une paramétrisation explicite de `DecidableEq` et par congruence des
sommes. Aucun warning n’est supprimé ou désactivé.

## Terminal robuste compilé

`GeneralCausalRobustTerminal.lean` compile sans avertissement et sans sortie
de diagnostic : reçu
`product_recovery_attempt_1791942891520089056_DegreeSix_GeneralCausalRobustTerminal.json`,
durée 2.868823010 s, timeout 540 s, deux threads Lean, source inchangée.
SHA-256 : `a837f4a9a820dfea0387eb1e272f1f576bc3043e68441b3c8e685b9d7e9511d5`.
Deux essais de terminal échoués sont conservés : réduction explicite de la
projection d’un sous-type, puis fixation des univers dans deux utilisations
du théorème d’approximant. Aucun processus expiré ou encore vivant n’est
relancé.

Le module comporte cinq théorèmes, une définition et une abréviation.
`RationalStateBudgetMachine` est le sous-type rationnel de la vraie union
`StateBudgetMachine`, et `robustRationalBudgetMinimaxError` est son vrai
`sInf`. Le `sSup` intérieur est `measurableSeedWorstCaseError`, défini sur
tous les cas mesurables dans l’univers déclaré, avec leurs mesures de
probabilité, décisions contingentes et préparations.

Dans le domaine spectral `m>0`, `T≥2`, labels non vides de cardinal `mq+r`,
et réponse avec action neutre, ce minimax vaut exactement
`1 - 1/integerMinimum(m,T,q,r)^T`. Il égale aussi le minimax réel de budget
au plus `m` et le minimax rationnel de budget exactement `m`.

`exists_rational_machine_near_robust_optimum` construit d’abord une seule
machine rationnelle à `m` états, puis borne toutes les graines mesurables
de tout univers de graine fixé `w`, tous leurs testeurs et toutes les
préparations, avec la même erreur additive `ε`. Le succès du mot constant
reste simultanément `ε`-optimal. Aucune atteinte rationnelle générale
n’est affirmée. Les frontières `T=0/1`, les variantes d’interface et
l’audit primaire ne sont pas traités par ces modules. La représentation
des mémoires privées mises à jour appartient au bridge séparé du root.

Sources Product et Terminal gelées après leurs compilations propres ; le
root effectuera le rejeu global et la validation indépendante. Aucun
test répété ni nouvelle mutation de source n’est nécessaire à cette étape.

Les arguments Claude restent des indications analytiques. Ces modules
visent une validation Lean indépendante ; aucun audit primaire nouveau
n’est effectué, et aucune nouveauté externe n’est annoncée. Aucun registre,
état, manuscrit, ancien lot, goal, commit ou dépôt distant n’est modifié.
