# Revue indépendante — structure éventuelle des quasi-minimiseurs

Date : 13 octobre 2026. Revue locale du module gelé `DegreeSix.GeneralTensorEventualNearMinimizers` et de son archive de compilation. Aucun fichier Lean ni goal n’a été modifié.

## Source et compilation

- Source : `formal/degree_six/DegreeSix/GeneralTensorEventualNearMinimizers.lean`.
- SHA-256 vérifié sur la source et son snapshot d’essai : `4385eda71509cfced1edf547ba1c2cc609fe03e1c34ca28b9d30aa6f3c8e5695`.
- JSON d’audit : `eventual_structure_attempt_1791900181083416740_DegreeSix_GeneralTensorEventualNearMinimizers.json` ; code retour `0`, délai maximal `540 s`, durée `8.838 s`, `-j2`, source inchangée pendant la compilation.
- Le journal correspondant est vide ; son SHA-256 est `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`.

## Portée des énoncés

`finite_gh_eventual_near_minimizers` a bien la forme suivante : pour `m,T ≥ 2`, `0 < r < m` et un réel `C ≥ 0` fixés, il existe `Q ≥ 1` tel que, pour tout `q ≥ Q` et tout `A` du domaine entier naturel `integerDomain m T q r`, si

```text
norm (integerToReal A) - relaxedMinimum m T q r ≤ C / q³,
```

alors il existe des groupes hauts de cardinal `r` dans chaque mode, les marges valent exactement `q` ou `q+1` selon ces groupes, le support est dans les deux couches de comptage `finiteGHK` et `finiteGHK+1`, et les masses de ces couches sont `finiteGHA` et `finiteGHB`.

Le seuil dépend du format et de `C` fixé avant `q`. La preuve choisit ses seuils, ses marges de tolérance et son pas variationnel à partir de ces paramètres. Les groupes hauts sont obtenus pendant la preuve à partir des marges et de la masse ; équilibre, support, stationnarité et intériorité ne sont pas des hypothèses sur `A`. Le lemme au seuil explicite porte déjà l’hypothèse de quasi-minimalité ; le théorème éventuel en fournit un seuil commun.

L’énoncé ne contient **aucun quantificateur d’existence pour un quasi-minimiseur** : il dit « pour tout `A` du domaine, si son écart est au plus `C/q³`, alors sa structure est celle-ci ». Il ne garantit pas qu’un tel `A` existe, ni que tous les minimiseurs entiers satisfont cette hypothèse d’écart.

`finite_gh_eventual_integer_minimizers_of_upper_bound` ajoute explicitement la prémisse indépendante `hupper`, qui borne `integerMinimum - relaxedMinimum` par `C/q³` pour tout `q` assez grand. Sous cette prémisse, le résultat s’applique à tout vrai minimiseur entier. Le corollaire ne démontre pas `hupper` et ne ferme donc pas FCL-072 à lui seul.

## Raccord avec courbure et stationnarité

J’ai relu les deux modules connexes gelés et leurs archives : les SHA de la source et du snapshot concordent, et les JSON indiquent un retour `0` avec journal vide.

- `GeneralTensorGlobalCurvature` (`74c8846d6766c62dbc15e3ae64ade09bb262004d53a555cfbb3a3134ab755b09`) prouve le contrôle du défaut AM–GM quantitatif, y compris aux bords. Le majorant de norme exige toutefois `hgraph` explicitement pour tous les concurrents du domaine unitaire, ainsi qu’une borne sur les rapports. Connexité, gap de graphe, activité du support et bornes de résidu restent à établir pour une application ; ce module seul ne fournit pas le majorant FCL-071 complet.
- `GeneralTensorNearStationarity` (`ceea133c2823709b6e563c6b6fc3afc05b19850ebd1ff6399be532f6df84f9e2`) prouve un gain réel d’ordre `1/q` à partir d’un défaut tangent uniforme, d’une borne `F ≤ Bq`, d’un point test intérieur et des inégalités explicites sur le pas. Il n’exige pas que le tenseur soit maximiseur ou stationnaire. Les bornes intérieures et le défaut uniforme doivent encore être dérivés dans l’application FCL-072.

Ces lemmes fournissent des outils conditionnels distincts ; ils ne fournissent pas la prémisse `hupper` du corollaire précédent. Aucun résultat ici ne justifie d’annoncer FCL-071/072 comme entièrement clos. Cette revue vérifie la portée Lean et l’archive locale ; elle ne constitue pas un audit de priorité ou d’antériorité.
