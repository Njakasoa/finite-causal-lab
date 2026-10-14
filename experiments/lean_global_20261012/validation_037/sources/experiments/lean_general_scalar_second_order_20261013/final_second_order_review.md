# Contre-revue indépendante finale — G035

Date : 13 octobre 2026. J’ai vérifié les sept modules de preuve, leur audit Lean, les notes de portée et les scripts de génération/gel/finalisation en lecture seule, puis corrigé la description du domaine dans `prepare_scope.py`, ajouté `sol_second_order_review.md` à la liste des notes gelées et actualisé la phrase devenue passée dans `plan.md`.

## Conclusion et quantificateurs

Je ne trouve pas d’erreur matérielle dans les identités ou les constantes des énoncés annoncés. Les résultats ferment l’expansion scalaire de second ordre à format fixé et sa comparaison au minimum entier, ainsi qu’une récupération IG conditionnelle construite. Ils ne ferment ni FCL-073 ni FCL-075 dans leur ensemble. Le rejeu global et le gel G035 restent ceux de la responsabilité du root ; cette contre-revue n’a lancé ni `prepare_scope.py`, ni `verify.py`, ni compilation.

Fixer `m,T≥2` et `0<r<m`. Le domaine entier est l’ensemble de **tous** les tenseurs `A : (Fin T → Fin m) → ℕ` de masse `∑ₑ A(e)=mq+r`. Le domaine relaxé est l’ensemble de **tous** les tenseurs réels `A` tels que `A(e)≥0`, `∑ₑ A(e)=mq+r`, et que chaque marge à un indice `margin(A,t,i)` soit entière entre `0` et `mq+r`. La norme est le vrai supremum de la forme multilinéaire sur `T` vecteurs indépendants non négatifs satisfaisant `∑ᵢ x_t(i)^T=1` pour chaque mode ; les vecteurs de bord sont inclus. Aucun des domaines de minimisation n’impose aux concurrents des marges équilibrées, un support central, la connexité, la symétrie ou la stationnarité.

Pour chaque `q≥2mT`, `finite_gh_positive_root` construit une vraie racine `z_q>1` qui satisfait la stationnarité GH et atteint `relaxedMinimum`. Pour toute racine vérifiant explicitement ces deux dernières propriétés, le module racine prouve

```text
|q(z_q−1) − C₀/V| ≤ 3mT³2^T/q,
C₀ = Tr(m−r),   V = T²r(m−r) − h(m−h),   h = Tr mod m.
```

Le théorème de valeur relaxée construit cette racine plutôt que de supposer son existence et établit, pour tout `q≥2mT`,

```text
|relaxedMinimum(m,T,q,r) − q − r/m − C₀²/(2m²Vq)|
  ≤ 19m²T⁸4^T/q².
```

Pour le vrai minimum entier, G033 donne `0≤integerMinimum−relaxedMinimum≤C/q³` à partir d’un seuil `Q₀` dépendant du format. Le nouveau transfert donne donc, pour `q≥max(Q₀,2mT)`, l’erreur `≤(19m²T⁸4^T+C)/q²`, avec `C≥0` issu de G033. Les deux limites scalées sont ensuite prouvées le long de toute fonction `q : ι→ℕ` qui tend vers `atTop`, pour un filtre arbitraire ; aucune hypothèse de convergence préalable n’est ajoutée.

Pour IG, les théorèmes nouveaux choisissent un seul ensemble haut commun aux modes. Ils construisent une période suffisante positive `P=|L_k||L_{k+1}|` et un incrément naturel `H=P B₀` dont masse, marges, support et degrés bas sont exacts. Le wrapper de récupération suppose encore une vraie graine naturelle équilibrée et centrale `A₀` à `q₀≥2mT`, ainsi qu’un tenseur faisable `B` rationnel cellule par cellule, non négatif, de marges unitaires, support à deux couches et degrés requis. Il construit les multiplicateurs et prouve les obligations pour tout `n∈ℕ` sur `q₀+Pn`, avec convergence cellule par cellule vers `B`. Le rayon canonique `A₀+nH` est aussi prouvé pour la référence rationnelle `B₀`. Aucune existence universelle de graine ou transport entre groupes hauts modaux indépendants n’est obtenue.

## Contrôle mathématique

Le seuil `q≥2mT` est utilisé pour stabiliser exactement l’indice `k=floor(Tr/m)` et la masse supérieure `b=hq+r(T−k)`. La variance entière `V` est strictement positive et `V≥m`; la pente et la correction normalisées sont bien `C₀/V` et `C₀²/(2m²V)`. Le cas D6 vérifié dans `scalar_parameters_d6` est `(m,T,r)=(16,3,10)`, avec variance `2`, pente `45/128` et correction `2025/16384`.

La borne de racine part de l’identité stationnaire exacte après élimination géométrique et réécriture en termes de `V`. Les trois restes sont non négatifs après passage en valeurs absolues ; leurs majorants s’additionnent à `3m²T³2^T/q` avant division par `V≥m`. Cela justifie le coefficient public `3mT³2^T/q` sans hypothèse de racine asymptotique.

Le module du quotient développe un **numérateur centré** qui s’annule à `d=0`. Il garde les deux couches, le terme de variance `−Vqd²/2`, le terme de transport des masses et les trois restes cubiques. Pour `d=y/q`, `0≤y≤1`, l’erreur du numérateur est `≤6m²T³2^T/q²`. La perturbation du dénominateur est ensuite contrôlée séparément, donnant `≤14T⁴4^T/q²` pour le quotient centré. L’estimation ne s’applique pas au numérateur brut ; le code utilise bien le numérateur centré défini dans le module.

La complétion du carré a le signe requis :

```text
P(y)/m² − scalarMeanCorrection
  = −V(y−C₀/V)²/(2m²).
```

Avec `y=q(z_q−1)∈[0,1]`, la perte après division par `q` est au plus `(9/2)m²T⁸4^T/q³`. L’erreur du quotient est majorée par `14m²T⁸4^T/q²`, donc la somme est `18.5m²T⁸4^T/q²≤19m²T⁸4^T/q²` puisque `q≥1`. Le transfert entier utilise exactement le signe `integerMinimum−relaxedMinimum≥0`; le seuil final distingue correctement `Q₀` de `2mT` via leur maximum.

Dans le cas IG `h=0`, l’incrément canonique est nul sur la couche haute parce que sa masse proportionnelle à `q` y est nulle ; la masse haute finie de la graine éventuelle reste explicitement dans `A₀`. La période est suffisante, non minimale. Le clear-denominator n’exige aucun plancher sur les cellules non nulles et accepte les supports singuliers, mais seulement sous l’hypothèse rationnelle cellule par cellule et les contraintes de faisabilité affichées.

## Sources, compilations et outillage

Les empreintes actives ci-dessous correspondent à des tentatives archivées dont le JSON, l’instantané et la source active s’alignent. Pour chacune des sept preuves, le dernier essai correspondant est code 0, `source_unchanged_during_compilation=true` et journal vide. L’audit compilé a également le code 0 ; son journal contient les résultats `#check`/`#print axioms`, sans avertissement ni erreur.

| Module | SHA-256 |
|---|---|
| `GeneralTensorScalarCubicRemainder` | `b9bcb1abbeb6c926b6b5a99a8a2d53841ca794318afd42381d621186b4419022` |
| `GeneralTensorGHRootSecondOrderBound` | `5a095ca82fbfdc107a260f9163a9682512451e1258a1bce2dd7181b4ed2e92f4` |
| `GeneralTensorGHScalarSecondOrderBound` | `a03f1f96c4adb5450e6e1ede5aeb7675d9a382b6ae543e0b68928728ece9c33d` |
| `GeneralTensorGHScalarCompletion` | `2e779eb6f8af40ca8d3ad33783afabb8c5e2679199866abb4e3cc96d3e950c86` |
| `GeneralTensorGHIntegerSecondOrderBound` | `296b903c25115c3a85690c90b1a241d57f4a5be93d86eecd9a523e3362030e62` |
| `GeneralTensorIGCanonicalIncrement` | `df738629c4782dc51818605e2e2336c84aa93f750e30d3763edd7e317c24d68b` |
| `GeneralTensorIGRationalRecovery` | `46b109f76cdb06b14b21d86fe4e28f6656caacac55a6b4c1beff33009b941bfd` |
| `GeneralScalarSecondOrderAudit` | `831d32e0524ef199346c824296640c51ef1311b65f7811e289ea7cbcd410821b` |

L’audit couvre 42 déclarations uniques ; les seules dépendances d’axiomes relevées sont `propext`, `Classical.choice` et `Quot.sound`. La liste `PROOFS` contient les sept modules finaux ; le générateur ordonne leurs imports et produit l’audit public. `prepare_scope.py` vérifie les tentatives, les déclarations principales, les notes et les empreintes de sources. J’ai ajouté `sol_second_order_review.md` à ses entrées et précisé son champ `domain` avec les vrais domaines ci-dessus. Le script de rejeu vérifie séparément la conservation G034 et garde FCL-073/075 ouverts. Ces scripts n’ont pas été exécutés dans cette revue.

La mise à jour de registre préparée référence maintenant le module `GeneralTensorGHScalarCompletion` dans l’évidence FCL-073. Le script d’état définit explicitement `p=r/m`, `β=Tr/m−floor(Tr/m)`, `g=Tp(1−p)` et `V=T²p(1−p)−β(1−β)`, indique que la consultation abstraite est terminée, et la garde hors dépendances G035. Les scripts restent non exécutés ici. J’ai corrigé dans `plan.md` la phrase qui présentait encore cette consultation terminée comme en cours.

## Obligations encore ouvertes

Le résultat d’ordre deux à format fixé ne détermine pas le coefficient ni la limite de `q³(integerMinimum−relaxedMinimum)`. Les graines pour chaque profil réalisable, la densité rationnelle dans les classes IG générales, le transport de hauts indépendants par mode, la limite d’énergie sur supports singuliers, les deux bornes et la vraie limite complète du minimum par classe restent ouverts. La minoration IG abstraite archivée n’est ni compilée ni utilisée par G035. Le pont causal opérationnel FCL-073, les conséquences opérationnelles FCL-075, l’antériorité primaire et la nouveauté restent également non établis.
