# Contre-revue indépendante du noyau spectral général

13 octobre 2026. Revue en lecture seule des modules
`DegreeSix.GeneralTensorNorm`, `DegreeSix.GeneralTensorScalarReference` et
`DegreeSix.ArithmeticPolynomialSeparation`, ainsi que de
`general_ig_norm_scope.md`. Aucune preuve existante n'a été modifiée et
aucune recherche d'antériorité ni publication n'a été entreprise.

| Source relue | SHA-256 gelé | Dernière compilation archivée |
|---|---|---|
| `GeneralTensorNorm.lean` | `1ac3cd3f93225474a56d1bf3986ae525194ee999e0eb7079adafa4ca8ef8fb28` | `norm_attempt_1791882066213632242_DegreeSix_GeneralTensorNorm.json` |
| `GeneralTensorScalarReference.lean` | `e6a2a57280026a209dd1a246a407e66b2cd04be3e286ee94b402824223f1e94d` | `scalar_attempt_1791883592179168614_DegreeSix_GeneralTensorScalarReference.json` |
| `ArithmeticPolynomialSeparation.lean` | `fddb502f086cfff657b5716c8df4a94492503456e96607163fd7aad3f60737f0` | `separation_attempt_1791881219762729166_DegreeSix_ArithmeticPolynomialSeparation.json` |
| `general_ig_norm_scope.md` | `8776099cc977b62fa3dee1ab00c976e2f1c6f0eab0f2a68eb277b3a291cd0422` | note, sans compilation |

Les trois JSON indiquent un code retour 0, des sources inchangées pendant la
compilation, `lean -j2` et des journaux vides. L'examen textuel des trois
sources n'a trouvé ni `sorry`, ni `admit`, ni `axiom`, ni `native_decide`.
Les conclusions ci-dessous concernent les énoncés à ces empreintes, pas une
recompilation après cette revue.

## Norme et bords

`Cell m T = Fin T → Fin m` conserve un indice d'état pour chaque tour.
`Potential m T = Fin T → Fin m → ℝ` donne un vecteur **indépendant par
tour**. `unitDomain` exige séparément, pour tout tour, des coordonnées
non négatives et la somme des puissances T-ièmes égale à 1. `evaluate`
somme sur **toutes** les cellules le produit des T coordonnées du profil ;
aucune diagonalisation ou symétrie des profils n'entre dans `norm`.

Les contraintes sont fermées et incluent les coordonnées nulles.
`norm_maximizer` emploie leur compacité pour `m>0,T>0` ; le simplexe vide
`m=0` ne reçoit pas de théorème d'atteinte. Les transformations
`powerCoordinates` et `rootCoordinates` sont inverses sur les domaines
non négatifs, zéro compris. `probability_sup_eq_norm` établit donc l'égalité
des deux suprema véritables, et `probability_norm_attained` leur atteinte.
Ces assertions valent même pour des coefficients tensoriels signés.

Précision terminologique : pour un tenseur signé, `norm A` est le maximum
multilinéaire défini ici, mais peut être négatif (par exemple `m=T=1`,
unique coefficient `−1`). Il ne s'agit donc d'une norme non négative au
sens usuel que dans le cadre pertinent des tenseurs d'incidence non
négatifs. Ce point ne touche pas l'égalité des suprema prouvée par Lean.

## Certificat spectral et construction CP

`weighted_norm_le` suppose `A≥0` et un potentiel `v` strictement positif.
Son AM–GM est appliquée, cellule par cellule, à un maximiseur **arbitraire**
du domaine ; ce concurrent peut avoir des coordonnées nulles, puisque la
preuve ne divise que par `v`. La borne utilise les marges pondérées à chaque
mode et état, puis la normalisation `∑_i x(t,i)^T=1` pour chaque tour. Elle
contrôle ainsi le supremum entier, et pas seulement le rayon scalaire.

Pour deux types non vides et `k<T`, `exists_scaled_two_layers` applique
`GeneralCP.exists_two_layers` à deux **tenseurs naturels** distincts. Avec
`l=lowSize high`, `r=highSize high`, l'échelle est `S=T*l*r`. Les degrés
entiers bas/hauts de la couche k sont respectivement
`a*r*(T−k)` et `a*l*k` ; ceux de la couche k+1 sont
`b*r*(T−k−1)` et `b*l*(k+1)`. Leur somme par mode est `S*a` ou `S*b`, et
leur moment haut vaut `k*S*a` ou `(k+1)*S*b` : ce sont exactement les
hypothèses de la construction CP. `exists_real_two_layer_gh` exige
`T,l,r>0`, donc `S>0`, puis divise les incidences naturelles par S. Les
masses résultantes sont `a,b`, les supports restent séparés, et les quatre
degrés deviennent `(T−k)a/(Tl)`, `ka/(Tr)`,
`(T−k−1)b/(Tl)` et `(k+1)b/(Tr)`. Les deux masses `a,b` sont ici
**naturelles**, zéro admis ; aucune rationalité arbitraire des masses n'est
affirmée dans cet énoncé.

`two_layer_norm_eq_scalar` suppose explicitement `z>0` et l'équation
stationnaire GH.4. Pour les quatre degrés exacts, cette équation donne les
identités de marge pondérée au potentiel `scalarPotential high z`.
`weighted_norm_le` fournit la borne supérieure globale ; l'évaluation du
potentiel admissible fournit la borne inférieure. Ainsi l'égalité de norme
vaut pour **tout** tenseur non négatif avec ces données, même asymétrique.
Le théorème lui-même n'exige pas textuellement `k<T` ; cette condition est
imposée par la construction CP et les énoncés d'existence qui l'emploient.
`exists_gh_reference_norm` prouve que le témoin CP atteint le quotient
GH.3 et que le `z` supposé stationnaire le maximise parmi tous les `w>0`.

## Séparation arithmétique et obligations ouvertes

`ArithmeticPolynomialSeparation` utilise le polynôme entier de degré 6
déjà certifié et l'irrationalité de `pencilEnergy θ`, sous l'hypothèse
`thetaPoly.aeval θ=0`. Le lemme de Liouville fournit une constante
existentielle `κ>0`, uniforme en `x:ℚ`, pour une séparation en
`x.den⁻⁶`. Le théorème à l'exposant 270 conserve **dans son antécédent**
la borne `x.den ≤ 2025*(4*N)^45`, ainsi que `N≥1` et
`pencilEnergy θ≤x`. Il ne prouve ni cette borne de hauteur pour des
énergies de couplage, ni que ces énergies rationnelles sont des concurrents
effectifs. Aucun tel résultat n'est caché par le nom du théorème.

La note de portée correspond sur l'essentiel aux énoncés compilés.
Restent effectivement ouverts ici : existence et unicité de la racine
positive de GH.4 et `z>1` dans le régime IG ; réduction globale du minimum
relaxé aux deux couches, identification de `lambda_q` et spécialisation
`n=mq+r` avec marges `q/q+1` ; récupération entière et limites de l'écart ;
preuve de hauteur nécessaire à l'application de l'exposant 270 ; raccord
de la norme à la machine causale générale. Aucun défaut bloquant n'a été
trouvé dans les énoncés précis relus ; la portée de chacun reste
conditionnelle aux hypothèses énumérées ci-dessus.
