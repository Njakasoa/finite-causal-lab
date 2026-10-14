# Borne scalaire générale GH — 13 octobre 2026

`GeneralTensorScalarLower.lean` compile sans diagnostic au SHA
951166d2bec158c22c7ca11b7ad97a85338f491cdc6870f57f85fb824e6f1869.
Chaque essai conserve la source exacte, le journal et la commande sous
`scalar_lower_attempt_*` ; les échecs de développement sont conservés.

Le théorème `power_chord_lower` prouve la sécante entière
z^j≥z^k+(j−k)(z^(k+1)−z^k) pour tous j,k naturels et z≥1, y compris
les couches situées avant k. `exists_high_subset` montre qu’une ligne
de m degrés naturels de somme mq+r possède r indices de somme au moins
r(q+1), sous r≤m. Si au moins r degrés dépassent q, on les sélectionne ;
sinon on inclut tous ceux qui dépassent q et complète à r, puis on borne
les degrés restants par q. Aucun équilibre initial n’est supposé.

Les groupes hauts peuvent varier indépendamment d’un mode à l’autre.
`row_scalar_mem` construit leurs vrais profils admissibles et
`row_scalar_product` prouve leur normalisation commune exacte ; les modes
ne sont pas diagonalement identifiés. `row_high_moment` est une identité
de Fubini finie sur les vraies marges du tenseur.

`integral_margins_scalar_lower` vaut pour tout m,T>0, r≤m, q naturel,
tout tenseur REEL A≥0 de masse mq+r et de marges naturelles, tout k naturel,
deux réels a,b satisfaisant a+b=mq+r et
ka+(k+1)b=Tr(q+1), et z≥1. Il conclut

    (a*z^k+b*z^(k+1))/((m-r)+r*z^T) ≤ GeneralTensor.norm A.

Les marges équilibrées, le support à deux couches, la symétrie, la
connexité et la stationnarité ne sont pas des hypothèses. Les hauts sont
choisis indépendamment par mode à partir des marges. L’énoncé concerne
le vrai supremum sur tous les profils indépendants non négatifs de norme
lT unitaire, bords inclus. Ce n’est pas un calcul numérique du maximum.

Le quotient devient la vraie valeur du minimum lorsque l’existence du
candidat CP à norme égale est assemblée dans `GeneralTensorGHMinimum`.
Ce module seul ne fournit ni ce témoin, ni existence/unicité d’une racine,
ni caractérisation de TOUS les minimiseurs. La sélection et la sécante
sont des outils classiques ; aucune priorité historique nouvelle n’est
revendiquée. Le raccord opérationnel des machines générales et les
contraintes de mémoire restent hors de cette seule borne tensorielle.

Commande locale :

```bash
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_gh_20261013/compile.py DegreeSix.GeneralTensorScalarLower --tag scalar_lower
```

Le dernier snapshot est
`scalar_lower_attempt_1791887294278524546_DegreeSix_GeneralTensorScalarLower.lean`.
Code retour0, journal vide, aucune source G029 modifiée, aucun commit.
