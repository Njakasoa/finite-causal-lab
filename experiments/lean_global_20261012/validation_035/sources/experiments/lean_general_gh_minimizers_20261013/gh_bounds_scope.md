# Bornes strictes du minimum relaxé GH.1 — portée compilée

13 octobre 2026. Nouveau module seulement :
`formal/degree_six/DegreeSix/GeneralTensorGHBounds.lean`, SHA-256
`3e21ca9295eb2bd18cf14fec7aef34ff0d85c82e2502827ca4e452077076c91c`.
Il importe le certificat G030 gelé sans en modifier aucune source.

Sous les hypothèses naturelles `2≤m`, `2≤T`, `1≤q`, `0<r<m`, les théorèmes
compilés `DegreeSix.GeneralTensor.finite_gh_relaxed_minimum_gt_q` et
`finite_gh_relaxed_minimum_lt_q_succ` établissent respectivement

```text
(q : ℝ) < relaxedMinimum m T q r
relaxedMinimum m T q r < (q : ℝ) + 1.
```

`finite_gh_relaxed_minimum_between_margins` joint les deux conclusions.
Les paramètres utilisent les masses finies `finiteGHA`, `finiteGHB` et
`finiteGHK` de G030. La preuve ne demande pas `q≥2mT` et couvre `b=0`,
`k=0` et `k=T−1` sans hypothèse de symétrie des concurrents.

La borne basse évalue le quotient scalaire compilé en `z=1` :
`(mq+r)/m>q`. La borne haute prend le **vrai témoin CP** de
`finite_gh_cp_reference` avec marges exactement `q/q+1`. Sa vraie norme
multilinéaire est égale à l'évaluation au potentiel scalaire strictement
positif du témoin. Le nouveau lemme
`evaluate_le_average_margin_powers` applique AM–GM à chaque cellule
avec des potentiels indépendants pour les `T` modes, puis
`margin_power_test` regroupe les termes par marges. Le lemme
`norm_lt_q_succ_of_balanced_positive_maximizer` montre que l'une des
coordonnées basses, de marge `q` et de potentiel positif, rend
l'inégalité stricte devant `q+1`. Enfin `relaxed_minimum_le` compare le
minimum au témoin faisable.

Six essais ont chacun un snapshot `.lean`, un `.log` et un `.json` dans
ce dossier : `gh_bounds_lower` (succès), `gh_bounds_average` (échec de
simplification d'un `if`), `gh_bounds_average_fix` (succès),
`gh_bounds_upper` (type implicite `T` non inféré),
`gh_bounds_upper_fix1` (orientation d'une égalité), puis
`gh_bounds_upper_fix2` (succès final, retour 0, log vide). Le dernier
fichier JSON conserve la commande `lake env lean -j2 -T4000000`, le
timeout 540 s, les empreintes et le contrôle que la source n'a pas changé
pendant compilation. Verrou externe partagé utilisé à chaque essai.

Ces bornes sont des ingrédients de la future classification des
minimiseurs ; elles n'établissent ni cette classification, ni GH.5 sur
les tenseurs entiers, ni les limites de l'écart entier. Aucun registre,
manuscrit, module G030, commit ou artefact distant n'a été modifié.
