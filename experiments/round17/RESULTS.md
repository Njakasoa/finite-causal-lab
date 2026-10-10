# Coefficient binaire à tous horizons fixés

10 octobre 2026, seizième jalon local, boucle dix-sept.

[BO](../../proofs/binary_odd_gap.md) calcule le coefficient asymptotique
pour tout horizon impair fixé T=2k+1. Avec theta={k(q−k)/T},
v=Ttheta(1−theta), tau={ktheta} et c=T/(T²−1),

    q³(M_q−lambda_q) → c²v/[2(T−4tau(1−tau)/v)]

sur chaque classe modulo T avec theta>0 ; la classe theta0 atteint GH
exactement dès q>=k+1. Les degrés de couche des optima sont éventuellement
arrondis au plancher ou plafond. La récupération utilise de vraies graines
et une régularisation ; elle ne suppose pas de connexité des concurrents.
Avec CG, le coefficient binaire est maintenant explicite pour tous T fixés.

| Horizon | Constantes dans l'ordre des classes de q |
|---|---|
| 3 | 9/320, 0, 9/320 |
| 5 | 25/5472, 25/4288, 0, 25/4288, 25/5472 |
| 7 | 1225/536832, 49/31488, 49/17536, 0, 49/17536, 49/31488, 1225/536832 |

Les coefficients du déficit relatif de succès à l'échelle q⁴ et absolu
à l'échelle q^(T+4) valent TC. La garantie conserve un encodeur commun,
toutes préparations et politiques adaptatives, action avant observation,
deux états persistants, horloge externe et aucune graine persistante
extérieure. Les optima finis généraux restent ouverts ; pas d'horizon
croissant avec q ni de noyaux optimisés contenus dans les certificats.

## Certificats et contre-exemple

24 cas : toutes les classes T3/5/7/9,2560 cellules dominantes,
328 cellules de graines. Le vérificateur utilise directement les
incidences de paires pour L_B delta et recalcule séparément les degrés
des deux couches, la faisabilité des graines et les incréments de période T.
21 tests ciblés passent en0,495s, notamment deux échanges conservant
les marges mais violant respectivement l'équation propre et les couches.

Le contre-exemple à T5 conserve aussi la variance minimale4/25, mais
son énergie3844575/658224704 dépasse25/4288. L'inverse rationnel est
certifié. Ce résultat interdit de conclure à partir du seul quotient de
Rayleigh. L'échec initial du checker (20 cellules attendues au lieu de18)
est documenté dans `reports/round17_review.md` ; il a été corrigé sans
changer le certificat.

## Reproduction

```bash
python3 -B -m experiments.round17.reproduce
python3 -B reproduce.py
```

Génération initiale :0,015080760s, aucun échec. Reproduction initiale :
0,341800147s, octets identiques, manifestes identiques hors durées.
Python3.12.3 standard, fractions exactes, un seul calcul à la fois,
limite590s. Les anciennes archives ne sont pas écrasées. Sept sources
et quatre archives sont protégées par SHA256 dans `reproduction.json`.

Certificat principal SHA256 :
`d2ff01478ed6becc7d4389890bdc68a7f1d235a7bf6f3663b1821c5c97a240ed`.

Validation globale : **330 tests en 51,752 secondes**, puis toutes les
reproductions exactes, total **122,098 secondes**. Journal :
`reports/round17_validation.log`.
La preuve et sa relecture sont du même agent, sans expertise externe.
L'[audit primaire](../../literature/round17.md) attribue variance minimale,
classes de Bernoulli et énergie inverse aux travaux connus. Aucune
nouveauté établie, percée majeure certifiée ou formalisation compilée.
