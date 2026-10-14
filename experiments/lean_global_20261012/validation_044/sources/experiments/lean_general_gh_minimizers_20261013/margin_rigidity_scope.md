# Rigidité des marges individuelles GH.1 — portée compilée

13 octobre 2026. Nouveau module
`formal/degree_six/DegreeSix/GeneralTensorGHMarginRigidity.lean`, SHA-256
`9b5934699ca139a0f3380c56fa7a6a8c00e55191d23518cc9de666e56902e867`.
Il dépend de `GeneralTensorGHBounds`, `GeneralTensorRowLayers` et
`GeneralTensorPositiveStationarity`, sans importer le module parallèle
`GeneralTensorGHMinimizers` ; ce dernier peut donc l'importer sans cycle.

Le théorème compilé
`DegreeSix.GeneralTensor.finite_gh_minimizer_margin_rigidity` suppose
`2≤m`, `2≤T`, `1≤q`, `0<r<m`, puis :

- `A ∈ relaxedDomain m T q r`, donc cellules réelles non négatives,
  masse `mq+r` et **marges individuelles naturelles** ;
- un groupe haut `high : Fin T → Fin m → Bool` de cardinal `r` dans
  **chaque** mode ;
- le vrai support de `A` dans les couches adjacentes
  `finiteGHK m T r q` et `finiteGHK m T r q + 1`, comptées avec
  `rowHighCount high` ;
- la somme des marges du groupe haut égale `finiteGHH r q=r(q+1)`
  dans chaque mode ;
- `z>1`, le test réel `rowScalarPotential high z` atteint la **vraie**
  norme multilinéaire de `A`, et `norm A=relaxedMinimum m T q r`.

Il conclut, pour chaque mode `t` et chaque état `i`,

```text
margin A t i = if high t i = true then (q : ℝ) + 1 else (q : ℝ).
```

Ni la stationnarité coordonnée ni l'équilibre des marges ne figurent parmi
les hypothèses. Le lemme compilé
`positive_maximizer_weighted_margins` fournit la stationnarité du
potentiel positif ; `row_weighted_margin_two_layers` la traduit en
équations sur les deux degrés de couche. Leur positivité et
`finiteGHK<T` donnent `margin bas≤norm A≤margin haut`. Les deux bornes
strictes de `GeneralTensorGHBounds` et l'intégralité des marges
entraînent `bas≤q` et `haut≥q+1`. Les sommes hautes exactement
`r(q+1)` et la masse totale exactement `mq+r` forcent chaque inégalité
individuelle à être une égalité. Les groupes hauts peuvent différer
entre modes ; aucun maximiseur diagonal ou tenseur symétrique n'est
supposé. Le raisonnement inclut les cas `b=0`, `k=0` et `k=T−1`.

Trois essais ont chacun un snapshot `.lean`, un journal `.log` et un
rapport `.json` dans ce dossier : `margin_rigidity_helpers` (succès),
`margin_rigidity` (échec local de simplification/branche),
`margin_rigidity_fix1` (succès final, retour 0, journal vide). Chaque
compilation a utilisé le verrou externe commun, `-j2` et un délai maximal
de 540 secondes. Les échecs restent conservés.

Cette étape ne donne pas encore les quatre degrés de couche ni une
classification aller-retour de tous les minimiseurs ; ces obligations
sont traitées séparément. Aucun module G030, manuscrit, registre, commit
ou artefact distant n'a été modifié.
