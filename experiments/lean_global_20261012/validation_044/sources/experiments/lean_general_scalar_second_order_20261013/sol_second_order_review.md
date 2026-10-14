# Contre-revue scientifique Sol — lot G035

Date : 13 octobre 2026. Cette revue contrôle la portée mathématique des sept **nouveaux** modules Lean du lot scalaire/IG et leurs compilations locales. Elle est distincte de la contre-revue Luna et ne remplace ni l'audit de rejeu global G035, ni la revue d'antériorité des textes primaires. Aucune nouveauté historique n'est revendiquée.

## Résultat scalaire et transfert entier

Les quantificateurs sont `m,T≥2`, `0<r<m`, puis `q≥2mT` pour l'expansion scalaire. L'indice stable `k=floor(Tr/m)` et le reste `h=Tr mod m` sont **dérivés** de ce seuil. Le numérateur de variance `V=T²r(m−r)−h(m−h)` est positif et `V≥m`; il n'est pas supposé positif en hypothèse terminale. La pente `scalarRootSlope=Tr(m−r)/V` et la correction `scalarMeanCorrection=(Tr(m−r))²/(2m²V)` ont le signe positif de l'identité du carré complété. Le cas D6 est `2025/16384` par `scalar_parameters_d6`.

Le module de racine prouve la véritable identité stationnaire (A) et la borne `|q(z−1)−scalarRootSlope|≤3mT³2^T/q` pour toute racine GH `z>1` dont la stationnarité et la valeur relaxée sont explicites. Le wrapper construit cette racine via `finite_gh_quantitative_root`, donc ne postule pas son existence. Le quotient utilise le **numérateur centré** : sur `0≤y≤1`, son erreur est `≤14T⁴4^T/q²`. Remplacer ce numérateur par le numérateur brut invaliderait l'estimation `O(q⁻²)` ; aucune telle substitution n'apparaît dans le code retenu.

L'identité exacte `P(y)/m²−scalarMeanCorrection=−V(y−scalarRootSlope)²/(2m²)` et la borne de racine donnent une perte `≤(9/2)m²T⁸4^T/q³` après division par `q`. Le module terminal dérive `y=q(z−1)∈[0,1]` de `z<1+1/q`, lui-même prouvé pour la vraie racine. Il ajoute les erreurs et élargit `14+9/2=18.5` à la constante publique `19m²T⁸4^T/q²`. Cette estimation vaut pour le véritable `relaxedMinimum` sur tout le domaine réel admissible, sans profil ou stationnarité tensorielle ajoutés par le nouvel énoncé.

Le transfert entier emploie le résultat G033 `0≤integerMinimum−relaxedMinimum≤C/q³` à seuil `Q₀`, avec `C≥0`. Pour `q≥max(Q₀,2mT)`, il donne `|integerMinimum−(q+r/m+scalarMeanCorrection/q)|≤(19m²T⁸4^T+C)/q²`. Ce minimum porte sur **tous** les tenseurs naturels de masse `mq+r`, car la définition du domaine entier ne fixe ni support ni marges. L'exception `T=2,m=2r` est incluse : G033 établit une égalité exacte des deux valeurs dans cette branche. Les deux limites scalées, relaxée et entière, sont prouvées pour toute fonction entière `q` tendant vers l'infini le long d'un filtre arbitraire ; aucune convergence préalable n'est une prémisse.

## Portée IG

`igCanonicalPeriod=P=M_kM_{k+1}>0` est une période suffisante, sans revendication de minimalité. Le tenseur naturel canonique `H` satisfait exactement `H=P B₀`, masse `mP`, toutes marges `P`, support central et degrés bas IG. Quand `h=0`, `H` est nul sur la couche supérieure, même si la graine GH à `q` fini peut y garder une masse bornée non nulle ; sa contribution normalisée disparaît. Les bords `k=0`, `k=T−1` et la branche matricielle sont couverts.

La récupération rationnelle construit un multiplicateur positif des dénominateurs et un vrai incrément naturel à partir d'un couplage `B` rationnel cellule par cellule, non négatif, de marges unité, de support central et de degrés IG. Le wrapper exige encore explicitement une **graine** naturelle `A₀` centrale, équilibrée, à `q₀≥2mT`, avec un même ensemble haut dans tous les modes. Il construit tout le rayon `q₀+nP`, conserve le profil centré et prouve la convergence cellule par cellule vers `B`, sans seuil de positivité sur les cellules non nulles ni connexité. Le théorème G034 sous-jacent accepte des hauts différents selon les modes lorsque les incréments sont fournis ; les deux nouveaux wrappers ne construisent pas ces incréments modaux généraux.

Il manque encore, pour la cible IG complète, l'existence de graines pour chaque profil admissible, la densité/récupération de tous couplages réels pertinents, le contrôle énergétique aux faces singulières, la borne globale liminf/limsup et le calcul du coefficient de `q³(integerMinimum−relaxedMinimum)`. Le résultat de valeur d'ordre deux ne fournit pas ces affirmations. Les ponts causaux opérationnels et l'antériorité primaire restent distincts et ouverts. La suggestion Claude d'une limite déconnectée sur `B₂⊕B₂` ne réfute pas l'énoncé connecté IV.2 ; elle n'est pas utilisée ici.

## Contrôle des sources et de la compilation

Chaque source ci-dessous correspond à au moins un essai `compile.py` avec code 0, journal vide, source inchangée, instantané et JSON conservés (Lean 4.34.1/mathlib épinglé, `-j2`, timeout 540 secondes, verrou partagé). Les empreintes actuelles correspondent aux instantanés acceptés :

| Module | SHA-256 |
|---|---|
| `GeneralTensorScalarCubicRemainder` | `b9bcb1abbeb6c926b6b5a99a8a2d53841ca794318afd42381d621186b4419022` |
| `GeneralTensorGHRootSecondOrderBound` | `5a095ca82fbfdc107a260f9163a9682512451e1258a1bce2dd7181b4ed2e92f4` |
| `GeneralTensorGHScalarSecondOrderBound` | `a03f1f96c4adb5450e6e1ede5aeb7675d9a382b6ae543e0b68928728ece9c33d` |
| `GeneralTensorGHScalarCompletion` | `2e779eb6f8af40ca8d3ad33783afabb8c5e2679199866abb4e3cc96d3e950c86` |
| `GeneralTensorGHIntegerSecondOrderBound` | `296b903c25115c3a85690c90b1a241d57f4a5be93d86eecd9a523e3362030e62` |
| `GeneralTensorIGCanonicalIncrement` | `df738629c4782dc51818605e2e2336c84aa93f750e30d3763edd7e317c24d68b` |
| `GeneralTensorIGRationalRecovery` | `46b109f76cdb06b14b21d86fe4e28f6656caacac55a6b4c1beff33009b941bfd` |

Les nouveaux fichiers ne contiennent aucun `sorry`, `admit`, `axiom` ni `native_decide`. L'audit global des déclarations et des axiomes, la conservation stricte G034 et les empreintes du registre relèvent du rejeu G035 séparé. Aucun ancien module, registre, STATE ou goal n'a été édité pour cette contre-revue.
