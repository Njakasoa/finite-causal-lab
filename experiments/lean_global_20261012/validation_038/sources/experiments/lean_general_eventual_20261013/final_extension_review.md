# Revue indépendante — extension éventuelle et garde FCL-071/072

Date : 13 octobre 2026. Relecture des trois modules formels gelés et de leurs journaux finaux. Les empreintes des fichiers actifs, des snapshots de compilation et des JSON concordent. Aucun fichier Lean, registre ou goal n’a été modifié.

## Provenance et compilation

| Module | SHA-256 source = snapshot | Essai final | Trace |
|---|---|---|---|
| `GeneralTensorWeightedLayerPoincare` | `41c480c7b60c2b9b9843badb58ce2663ca91fc0208e5de51c4f08730a8667c44` | `weighted_poincare_attempt_1791901840541398507` | retour 0, 4.575 s, limite 540 s, `-j2`, source inchangée, log vide |
| `GeneralTensorEventualUpper` | `77b23707f309bb04f1f2afae5fe0bdf372fe4bd8f7fbe04cd9a55d2e45bc9bee` | `eventual_upper_attempt_1791901937897336015` | retour 0, 4.124 s, limite 540 s, `-j2`, source inchangée, log vide |
| `GeneralTensorEventualMinimizers` | `f05e132db01ba39919b761ad48075a2f0b56ced40050805bfdae5ba628e17e9f` | `eventual_minimizers_attempt_1791901995768082492` | retour 0, 3.473 s, limite 540 s, `-j2`, source inchangée, log vide |

Les trois SHA de journal valent `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`. J’ai contrôlé les portées et les signatures du code gelé ; aucun `sorry` ni `admit` n’apparaît dans ces trois modules. Ce constat de compilation concerne ces sources et ces snapshots précis.

## Coercivité pondérée

`GeneralTensorWeightedLayerPoincare` fixe `B=m·2^T`, `K=16·T·m` et `N=|Cell(m,T)|`. La référence scalaire a un poids par cellule au moins `1/B`; ainsi une activité brute `A_e≥u` sur le support dominant donne une activité pondérée `weightedTensor A y e≥u/B`. C’est le facteur nécessaire au transfert Poincaré, et il est explicite dans `scalar_weighted_cell_floor`.

Le théorème `finite_gh_weighted_hgraph` suppose `q>0`, un groupe haut de cardinal `r`, `A≥0`, et l’activité brute `q/(4N)` sur la couche basse et, si le reste est positif, sur la couche haute. Il en déduit le coefficient `γ=q/G`, où `G=32·N·B²·T²·K`, ainsi que la borne de rapport scalaire pour tout test du domaine unitaire. Les bords `k=0` et `k=T−1` restent dans la portée du Poincaré compilé. L’unique format exclu par l’hypothèse de régularité est `T=2` avec reste nul ; le module supérieur le traite séparément par égalité exacte des minima.

## Borne supérieure entière

`finite_gh_eventual_integer_upper` fixe `m,T≥2` et `0<r<m`, puis donne des constantes `C_{m,T}≥0` et `Q_{m,T}≥1`. Avec `N=|Cell(m,T)|`, son choix explicite est

```text
Q = max(2*m*T, 4*N*(N+1)),
C = (T*m) * (2^T * N * (N+1))^2 * layerGraphDenominator(m,T) / 4.
```

Pour tout `q≥Q`, il prouve `integerMinimum−relaxedMinimum≤C/q³`. Dans la branche régulière, la preuve construit un groupe haut et une référence GH constante qui atteint le minimum relaxé, ainsi qu’un tenseur naturel de même masse, aux marges `q/q+1`, porté sur les couches GH adjacentes et à distance cellule par cellule au plus `N+1` de cette référence. Les seuils donnent la stabilisation des masses et l’activité requise ; le module en déduit lui-même la coercivité pondérée et les contrôles du résidu. `hupper` et `hgraph` ne sont pas des hypothèses du théorème final. Pour `T=2` et reste nul, `two_mode_zero_remainder_integer_minimum_eq` établit l’égalité des minima, sous `q≥1`, par l’exception matricielle.

## Portée du théorème terminal sur tous les minimiseurs

`finite_gh_eventual_integer_minimizers` fixe `m,T,r` avant `q`. Il fournit `C≥0` et `Q≥1` tels que, pour chaque `q≥Q`,

```text
0 ≤ integerMinimum−relaxedMinimum ≤ C/q³,
```

et pour **tout** tenseur naturel `A` du domaine entier qui atteint le vrai minimum, il construit dans chaque mode un groupe haut de cardinal `r`, établit les marges `q/q+1`, annule les cellules hors des couches `k,k+1` avec `k=floor(Tr/m)`, et fixe leurs masses à `n−b,b`, où `b=Tr(q+1)−kn`. Aucun équilibre, support, symétrie, stationnarité ou maximiseur n’est imposé aux concurrents initiaux. La preuve combine le majorant supérieur ci-dessus avec le théorème sur les quasi-minimiseurs et ajoute le seuil de stabilisation ; les prémisses `hupper`/`hgraph` ne figurent pas dans son interface.

## Garde de portée pour les jalons

Dans le domaine tensoriel annoncé et avec l’ordre de quantificateurs « format fixé, puis `∃C,Q`, puis tout `q≥Q` », le théorème terminal formalise les conclusions de FCL-072 sur l’écart inverse-cubique et la structure de tous les minimiseurs entiers. « Tous » porte sur tous les minimiseurs du domaine pour ces formats et horizons stabilisés ; cela n’annonce ni seuil minimal, ni uniformité quand `m,T` varient, ni classification des valeurs à l’intérieur des deux couches.

Le raccord fournit aussi un majorant inverse-cubique formel de type FCL-071, avec ses propres constantes grossières et seuil. Il **ne** démontre pas l’identité avec les constantes historiques EC.1 consignées dans `reports/claims.json` : `eventualUpperConstant` et `eventualUpperThreshold` sont les paramètres effectifs de cette formalisation et doivent rester étiquetés distinctement. Le cas exact `T=2`, `m=2r` est prouvé par le module matriciel, mais cela ne transforme pas les nouvelles constantes en constantes EC.1.

Ces trois compilations ne certifient pas à elles seules les nouveaux wrappers end-to-end annoncés pour G033. Tant que leur raccord et leur compilation ne sont pas contrôlés, je ne conclus pas à la fermeture de G033 ni à celle d’obligations plus larges que le théorème tensoriel ci-dessus. Cette revue n’apporte pas non plus de nouvelle vérification de sources primaires ou de conclusion de nouveauté.
