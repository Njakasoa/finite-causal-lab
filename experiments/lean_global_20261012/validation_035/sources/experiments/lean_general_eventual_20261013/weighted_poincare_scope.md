# Raccord pondéré des couches GH dominantes

Date : 13 octobre 2026. Travail local, sans commit ni publication.

## Interface et résultat compilé

Le module `GeneralTensorWeightedLayerPoincare.lean` prend `m,T≥2`, `0<r<m`, une partition commune `high : Fin m → Bool` de taille `r`, un tenseur réel `A≥0`, et une racine `1<z≤2`. Les modes du tenseur sont des observations ordonnées, avec un état par mode et sans mémoire de contrôleur additionnelle. Tous les tests `x` sont des profils indépendants non négatifs de norme `ℓ_T` unitaire, bord inclus. La référence est `y=scalarPotential high z`, strictement positive et unitaire.

On pose `B=m·2^T`, `K=16Tm`, `N=#(Fin T → Fin m)` et `G=32N B² T² K`. L'activité est requise explicitement sur chaque cellule de la couche inférieure `k=⌊Tr/m⌋` : `A_e≥q/(4N)` ; pour le reste `h=Tr mod m>0`, elle est aussi requise sur chaque cellule de la couche `k+1`. Le cas `T=2` porte l'hypothèse explicite `h>0`, ce qui laisse le cas exceptionnel à une construction exacte séparée. Aucune borne pondérée d'ordre `q` n'est attribuée à ce cas par le présent module.

Le théorème `finite_gh_weighted_hgraph` prouve `B>0`, `G>0`, `γ=q/G>0` et, **pour tout** test unitaire `x` :

```text
(x/y)^T_{t,i} ≤ B                 pour tous t,i ;
(8 B T²) γ · squaredDisplacement(x,y)
    ≤ weightedPowerPairEnergy(A,y,x).
```

Il n'a aucune prémisse de Poincaré, de connexité ou de `hgraph`. Le résultat de graphe utilisé est `dominant_layer_poincare`, démontré dans le module gelé précédent. L'activité lower/upper est consommée par `dominant_cells_active` et transférée à `weightedTensor A y e≥q/(4NB)` sur le support dominant.

Les lemmes intermédiaires démontrent `scalarDenominator≤B`, `(y_{t,i})^T≥1/B`, `∏_t y_{t,e_t}≥1/B`, puis `(x/y)^T≤B` à partir de `(x_{t,i})^T≤1`. Le transfert multiplie la borne de Poincaré `squaredDisplacement≤K·E_support` par `u/B`, où `u=q/(4N)`, et compare exactement `γ=u/(8B²T²K)=q/G`. Les paires d'énergie sont ordonnées ; aucune différence de facteur deux n'est implicite.

## Frontière de preuve

Ce module est une formalisation Lean compilée de l'implication **activité cellulaire + référence scalaire → hB et hgraph**. Il ne construit pas le tenseur entier actif, ne prouve pas seul la borne supérieure de norme et ne traite pas l'exception `T=2,m=2r`. Ces raccords relèvent de la construction et de l'arithmétique asymptotique distinctes. Aucun audit primaire d'antériorité n'a été réalisé ici ; toute revendication de nouveauté reste ouverte.

## Rejeu et empreintes

Commande locale (verrou partagé, deux threads Lean, timeout interne 540 s) :

```text
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_eventual_20261013/compile.py DegreeSix.GeneralTensorWeightedLayerPoincare --tag weighted_poincare
```

Dernier essai : `weighted_poincare_attempt_1791901840541398507_DegreeSix_GeneralTensorWeightedLayerPoincare.{lean,log,json}` ; code retour 0 ; journal de 0 octet, SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` ; source inchangée durant la compilation. SHA-256 de `GeneralTensorWeightedLayerPoincare.lean` : `41c480c7b60c2b9b9843badb58ce2663ca91fc0208e5de51c4f08730a8667c44`. Aucun `sorry`, `admit`, `axiom` ou `native_decide` dans ce module. Les tentatives échouées antérieures, avec sources et journaux, restent archivées.

Imports gelés et inchangés : `GeneralTensorLayerPoincare.lean` SHA-256 `b4459e30bc38d84307c4a946191d6d29376cfc0bae8d791a2d4f5a300a8fc3d7` ; `GeneralTensorEventualNearMinimizers.lean` SHA-256 `4385eda71509cfced1edf547ba1c2cc609fe03e1c34ca28b9d30aa6f3c8e5695`.
