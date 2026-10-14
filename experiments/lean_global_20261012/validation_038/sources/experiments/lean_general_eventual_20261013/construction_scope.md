# Construction éventuelle GH : portée du module Lean

13 octobre 2026. Module nouveau `DegreeSix.GeneralTensorEventualConstruction` : SHA-256 `a041c99adbfdf17aee081e825e7ad1b30c82d9e992702fffa7ba78a3272dd737`. Dernier essai `construction_attempt_1791898463065354610_DegreeSix_GeneralTensorEventualConstruction.{lean,log,json}` : compilation Lean retour 0, journal vide, `-j2`, 13,95 s, limite 540 s, verrou partagé externe. Les 44 essais du lot (27 retours 0, 17 échecs) conservent chacun source, journal et JSON ; les échecs ne sont pas effacés. Aucun `sorry`, `admit`, `axiom` ou `native_decide` dans ce module. Aucun ancien module, registre, manuscrit ou document de validation n'a été modifié par cette sous-tâche.

## Énoncés établis

`mixed_binary_schedule_exists` et `mixed_typed_schedule_exists` réalisent simultanément les deux longueurs de lignes `k` et `k+1`. Le mode auxiliaire enregistre la couche inférieure ; le compteur binaire est global, sans divisibilité propre à une couche. `mixed_two_layer_tensor_exists` en déduit un véritable tenseur naturel avec les marges prescrites. `round_two_layer_reference` prend le plancher cellule par cellule d'une référence réelle à deux couches de masses entières `a,b`, puis complète les déficits par cet unique calendrier. Il conserve les marges `q/q+1` et le support, et garantit `|A_e-C_e| ≤ card(Cell m T)+1` pour toute cellule, indépendamment de `q`. La conclusion n'impose pas GH.5.

`finite_gh_bounded_integer_reference` instancie cet arrondi avec une référence CP GH optimale pour chaque `m,T≥2`, `q≥1`, `0<r<m` ; la norme de `C` est le minimum réel relaxé, les marges de `A` sont exactement `q/q+1`, et son support est dans les couches `finiteGHK` et `finiteGHK+1`.

`layer_realizable_with_forced_cell`, `complete_layer_numerator_exists` et `complete_layer_real_reference` forcent chaque cellule d'une couche à recevoir une masse positive tout en gardant ses degrés exacts. Les spécialisations GH `complete_lower_gh_layer_reference` et `complete_upper_gh_layer_reference` utilisent les tables de degrés CP mises à l'échelle ; l'upper exige `b>0`. `complete_both_gh_two_layer_reference` produit **un seul** tenseur réel ayant les quatre degrés GH, de masse `a,b`, avec minoration `a/(M_k S)` sur chaque cellule de couche `k` et `b/(M_(k+1) S)` sur chaque cellule de couche `k+1`, où `S=T·lowSize·highSize` et `M_j` est le nombre de cellules de couche `j`. Les théorèmes `finite_gh_complete_lower_integer_reference` et `finite_gh_complete_both_integer_reference` certifient que cette référence est un vrai minimiseur relaxé et arrondissent le même tenseur par le calendrier mixte. Le cas `b=0` reste couvert par la version inférieure.

Le seuil explicite `eventualSupportThreshold m T` vaut

```text
max(2*m*T, 4*D*(card(Cell m T)+1)),
D = eventualSupportDenominator m T = card(Cell m T)*(T*m*m).
```

Sous `q≥eventualSupportThreshold m T`, `eventual_lower_layer_integer_support` donne une cellule entière `A_e ≥ q/(4D)` sur **toute** la couche `k`, avec les mêmes marges exactes, un vrai minimiseur réel `C` et l'erreur uniforme ci-dessus. Si `layerRemainder m T r>0`, `eventual_both_layer_integer_support` donne cette borne sur l'union des couches `k` et `k+1`. Ces bornes utilisent les lemmes compilés de `GeneralTensorGHStabilization` : `q≤2a` toujours au seuil de stabilisation et `q≤b` lorsque le reste est positif. Elles ne présupposent aucune divisibilité GH.5.

## Obligations non fermées

La référence réelle `C` de ces théorèmes est un profil GH optimal à degrés uniformes par couche, **mais elle n'est pas prouvée constante cellule par cellule sur chaque couche**. La proximité `|A_e-C_e|≤card(Cell)+1` n'est donc pas encore la proximité au tenseur symétrique constant `C_*` exigée dans la preuve analytique FCL-071. Une symétrisation exacte, ou un autre certificat de marges pour `C_*` suivi du même arrondi, reste nécessaire.

Le Poincaré explicite du support, la borne de courbure assemblée et l'écart spectral `O(q^{-3})` ne sont pas démontrés dans ce module ; ils relèvent de lots séparés. Le cas de reste nul ne fournit volontairement pas une borne linéaire sur la couche supérieure, dont la masse peut rester bornée. Aucun résultat général de causalité IG ou FCL-072 n'est revendiqué ici.
