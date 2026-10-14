# Coercivité des couches GH : portée du module Lean

Date : 13 octobre 2026. Travail local, sans commit ni publication.

## Interface mathématique et quantificateurs

Les cellules sont des fonctions `Fin T → Fin m`, avec un état par mode. Le profil `x` contient `T` vecteurs indépendants, chacun non négatif et de norme `ℓ_T` unitaire ; le bord est inclus. La référence `y` a les mêmes normalisations et toutes ses coordonnées sont strictement positives. `high : Fin m → Bool` est une partition commune aux modes, de cardinal haut `r`, avec `0<r<m`. Les modes et les états sont arbitraires. Aucune mémoire temporelle ou de contrôleur n'entre dans cet énoncé de graphe : les indices de mode correspondent à l'ordre des observations du tenseur GH, sans action supplémentaire.

Pour un ensemble fini de cellules `E`, `supportPowerPairEnergy E (dividePotential x y)` est la somme, sur les cellules puis sur **toutes les paires ordonnées** de modes, des carrés de différences de `(x/y)^T`. `squaredDisplacement x y` est la somme des carrés de `x^T−y^T` sur toutes les coordonnées. Les cellules du support sont définies par leur nombre exact d'états hauts : `exactLayerCells high k` et `adjacentLayerCells high k`.

## Résultats compilés

- Pour `T≥3` et `1≤k<T`, `interior_exact_layer_poincare` démontre
  `squaredDisplacement x y ≤ 9·T·m·E_k`. La couche `k` seule suffit. La preuve construit, pour toute paire bas–haut située dans deux modes distincts, une cellule de la couche prescrite ; les autres paires sont reliées par au plus trois arêtes.
- Pour `T≥3` et `k=0`, `zero_adjacent_layer_poincare` démontre la même borne sur l'union des couches `0` et `1`. La couche `1` porte les arêtes bas–haut nécessaires.
- Pour `T=2`, `two_mode_adjacent_layer_poincare` démontre `squaredDisplacement x y ≤ 16·2m·E` pour l'union `0/1` ou `1/2`. La couche médiane fournit les arêtes bas–haut ; la couche externe relie les deux composantes. Le diamètre utilisé est au plus quatre, sans hypothèse de connexité.
- `support_poincare_to_weighted` convertit une telle borne en `c·squaredDisplacement ≤ K·weightedPowerPairEnergy A y x` lorsque `A` est non négatif, `y` non négatif et `weightedTensor A y e≥c≥0` pour chaque cellule retenue. Cette positivité est une **hypothèse explicite** du transfert, distincte du résultat de graphe.
- `dominant_layer_poincare` regroupe les cas avec `k=⌊Tr/m⌋` et `h=Tr mod m`. `dominantLayerCells` est la couche `k` si `h=0`, l'union `k/k+1` si `h>0`. Pour `m,T≥2`, `0<r<m`, tous les tests ci-dessus et `T=2 → h>0`, il démontre `squaredDisplacement ≤ C·Tm·E_support`, avec `C=9` pour `T≥3` et `C=16` pour `T=2`. L'hypothèse spéciale à deux modes est écrite dans la signature ; aucun cas singulier n'est masqué.

La normalisation d'un seul mode centre exactement le rapport `(x/y)^T−1`. Une identité de variance pondérée contrôle chaque sommet ; `y^T≤1` convertit ensuite le rapport en déplacement des probabilités. Aucun argument ne suppose que `x` est strictement positif.

## Raccord restant

Le module ne prouve pas à lui seul qu'une famille de cellules porte un poids d'ordre `q`. Le théorème gelé `eventual_lower_layer_integer_support` donne déjà une borne cellule par cellule sur la couche inférieure ; `eventual_both_layer_integer_support` donne celle des deux couches sous l'hypothèse explicite d'un reste de couche asymptotique positif. Le raccord doit choisir ces théorèmes selon `k=⌊Tr/m⌋`, établir les bornes scalaires de `y` et déduire la constante de courbure utilisée par FCL-071. Si `T=2` et `m=2r`, la couche supérieure a masse bornée et la coercivité pondérée uniforme d'ordre `q` n'est pas revendiquée ; la construction exacte est une obligation séparée. Le présent module établit seulement la coercivité **non pondérée** des supports spécifiés et son transfert conditionnel.

Il s'agit d'une formalisation compilée des assertions internes, pas d'un audit d'antériorité. Aucune nouveauté scientifique n'est déclarée établie sans examen précis des textes primaires proches. Aucune source externe n'a été consultée pour ce jalon.

## Vérification et empreintes

Commande (verrou partagé, deux threads Lean, timeout interne 540 s) :

```text
flock -w 45 /tmp/finite_causal_lab_lean.lock python3 -B experiments/lean_general_eventual_20261013/compile.py DegreeSix.GeneralTensorLayerPoincare --tag layer_poincare
```

Dernier essai : `layer_poincare_attempt_1791901011663706416_DegreeSix_GeneralTensorLayerPoincare.{lean,log,json}` ; code retour 0, journal vide (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`), source inchangée durant la compilation. SHA-256 de `GeneralTensorLayerPoincare.lean` : `b4459e30bc38d84307c4a946191d6d29376cfc0bae8d791a2d4f5a300a8fc3d7`. Aucun `sorry`, `admit`, `axiom` ou `native_decide` dans ce module. Les essais échoués et leurs sources/journaux sont conservés par `compile.py`.

Imports gelés, non modifiés par ce travail : `GeneralTensorGlobalCurvature.lean` SHA-256 `74c8846d6766c62dbc15e3ae64ade09bb262004d53a555cfbb3a3134ab755b09` ; `GeneralTensorEventualConstruction.lean` SHA-256 `a041c99adbfdf17aee081e825e7ad1b30c82d9e992702fffa7ba78a3272dd737`.
